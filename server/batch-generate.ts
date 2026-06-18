#!/usr/bin/env tsx
/**
 * Batch Animation Generator with Intelligent Feedback Loop
 *
 * Generates Manim animations, validates quality, feeds deductions from
 * failed attempts back into the next generation for targeted fixes,
 * and saves the best video + Python script as artifacts.
 *
 * Usage:
 *   npx tsx server/batch-generate.ts                  # all 50 prompts
 *   npx tsx server/batch-generate.ts --first-per-topic # first prompt per topic (7 prompts)
 *   npx tsx server/batch-generate.ts --below 90       # only library entries scoring < 90
 *
 * Options:
 *   --workers N         Run N prompts concurrently (default: 1)
 *   --first-per-topic   Only the first prompt per topic category
 *   --ids 1,6,11        Specific prompt IDs
 *   --tts               Enable TTS (disabled by default for speed)
 *   --reuse-feedback    Warm-start retries with feedback saved from prior best attempts
 *
 * Environment:
 *   BATCH_API_BASE      Server URL (default: http://localhost:4444)
 *   BATCH_WORKERS       Same as --workers
 *
 * Requirements:
 *   - Server(s) must be running: PROLOGUE_VALIDATE=1 npm run dev:with-system-ca
 *   - For parallel workers, start multiple servers on consecutive ports
 */

import fs from "fs";
import path from "path";

const API_BASE = process.env.BATCH_API_BASE || "http://localhost:4445";
const SCORE_TARGET = 85;
const MAX_RETRIES = 8;
const REQUEST_TIMEOUT_MS = 10 * 60 * 1000;

interface Prompt {
  id: number;
  topic: string;
  prompt: string;
}

interface QualityCheck {
  name: string;
  score: number;
  maxPoints: number;
  status: string;
  deductions: string[];
  note: string;
}

interface QualityReport {
  overall: string;
  score: number;
  checks: QualityCheck[];
}

interface GenerateResponse {
  className: string;
  key: string;
  hasVoiceover: boolean;
  durationSecs: number;
  manimCode: string;
  videoData: string;
  qualityReport?: QualityReport;
}

interface BatchResult {
  id: number;
  topic: string;
  prompt: string;
  bestScore: number;
  bestOverall: string;
  attempts: number;
  passed: boolean;
  scores: number[];
  details: Array<{
    attempt: number;
    score: number;
    overall: string;
    checks: string;
    historyId: string;
    feedbackSent: string;
  }>;
  bestHistoryId: string;
  durationSecs: number;
  artifactDir: string;
  timestamp: string;
}

// ── CLI Parsing ──────────────────────────────────────────────────────

function getArgs() {
  const args = process.argv.slice(2);
  const workersArg = args.find((_, i) => args[i - 1] === "--workers");
  const workers = parseInt(workersArg || process.env.BATCH_WORKERS || "1", 10);
  const portArg = args.find((_, i) => args[i - 1] === "--port");
  const port = portArg ? parseInt(portArg, 10) : null;
  const enableTts = args.includes("--tts");
  const firstPerTopic = args.includes("--first-per-topic");
  const idsFlag = args.find((a) => a.startsWith("--ids"));
  let ids: number[] | null = null;
  if (idsFlag) {
    const idsArg = args[args.indexOf(idsFlag) + 1] || idsFlag.split("=")[1];
    ids = idsArg.split(",").map(Number);
  }
  const reuseFeedback = args.includes("--reuse-feedback");
  const belowArg = args.find((_, i) => args[i - 1] === "--below");
  const below = belowArg ? parseFloat(belowArg) : null;
  const providerArg = args.find((_, i) => args[i - 1] === "--provider");
  const modelArg = args.find((_, i) => args[i - 1] === "--model");
  return { workers: Math.max(1, workers), port, enableTts, firstPerTopic, ids, below, reuseFeedback, llmProvider: providerArg || undefined, llmModel: modelArg || undefined };
}

// ── Helpers ──────────────────────────────────────────────────────────

function loadPrompts(): Prompt[] {
  const file = path.resolve(import.meta.dirname, "batch-prompts.json");
  return JSON.parse(fs.readFileSync(file, "utf-8"));
}

function selectPrompts(all: Prompt[], opts: { firstPerTopic: boolean; ids: number[] | null }): Prompt[] {
  if (opts.firstPerTopic) {
    const seen = new Set<string>();
    return all.filter((p) => {
      if (seen.has(p.topic)) return false;
      seen.add(p.topic);
      return true;
    });
  }
  if (opts.ids) {
    const idSet = new Set(opts.ids);
    return all.filter((p) => idSet.has(p.id));
  }
  return all;
}

const RESULTS_FILE = path.resolve(process.cwd(), "media/batch-results.json");
const LIBRARY_DIR = path.resolve(process.cwd(), "media/batch-library");

const resultsMutex = { locked: false };
function loadExistingResults(): BatchResult[] {
  try {
    if (fs.existsSync(RESULTS_FILE)) {
      return JSON.parse(fs.readFileSync(RESULTS_FILE, "utf-8"));
    }
  } catch { /* start fresh */ }
  return [];
}

function saveResultAtomic(result: BatchResult) {
  while (resultsMutex.locked) { /* spin — fine for single-threaded Node */ }
  resultsMutex.locked = true;
  try {
    const results = loadExistingResults();
    const idx = results.findIndex((r) => r.id === result.id);
    if (idx >= 0) results[idx] = result;
    else results.push(result);
    fs.mkdirSync(path.dirname(RESULTS_FILE), { recursive: true });
    fs.writeFileSync(RESULTS_FILE, JSON.stringify(results, null, 2));
  } finally {
    resultsMutex.locked = false;
  }
}

async function checkServer(base: string): Promise<boolean> {
  try {
    const res = await fetch(`${base}/api/scenes`, { signal: AbortSignal.timeout(5000) });
    return res.ok;
  } catch {
    return false;
  }
}

async function discoverServers(base: string, count: number): Promise<string[]> {
  const url = new URL(base);
  const basePort = parseInt(url.port || "4444", 10);
  const servers: string[] = [];

  for (let i = 0; i < count + 5; i++) {
    const candidate = `${url.protocol}//${url.hostname}:${basePort + i}`;
    if (await checkServer(candidate)) {
      servers.push(candidate);
      if (servers.length >= count) break;
    }
  }
  return servers;
}

async function generate(serverUrl: string, prompt: string, skipTts: boolean, feedback?: string, llmProvider?: string, llmModel?: string): Promise<GenerateResponse> {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), REQUEST_TIMEOUT_MS);

  try {
    const body: Record<string, unknown> = { prompt, pacing: "instructor", skipTts };
    if (feedback) body.feedback = feedback;
    if (llmProvider) body.llmProvider = llmProvider;
    if (llmModel) body.llmModel = llmModel;

    const res = await fetch(`${serverUrl}/api/generate`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
      signal: controller.signal,
    });

    if (!res.ok) {
      const errBody = await res.json().catch(() => ({})) as Record<string, unknown>;
      throw new Error((errBody.error as string) || `HTTP ${res.status}`);
    }

    const data = await res.json() as Record<string, unknown>;
    return {
      className: data.className as string,
      key: data.key as string,
      hasVoiceover: data.hasVoiceover as boolean,
      durationSecs: (data.durationSecs as number) || 0,
      manimCode: (data.manimCode as string) || "",
      videoData: (data.videoData as string) || "",
      qualityReport: data.qualityReport as QualityReport | undefined,
    };
  } finally {
    clearTimeout(timeout);
  }
}

function buildFeedback(report: QualityReport): string {
  const lines: string[] = [];
  for (const check of report.checks) {
    if (check.deductions.length > 0) {
      lines.push(`[${check.name} — scored ${check.score}/${check.maxPoints}]`);
      for (const d of check.deductions) {
        lines.push(`  - ${d}`);
      }
    }
  }
  return lines.length > 0 ? lines.join("\n") : "";
}

function slugify(s: string): string {
  return s.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, "");
}

function buildFullPrompt(originalPrompt: string, feedback: string): string {
  if (!feedback) return `Create a detailed Manim animation for: ${originalPrompt}`;
  return `Create a detailed Manim animation for: ${originalPrompt}\n\n` +
    `═══════════════════════════════════════════\n` +
    `CRITICAL FIXES REQUIRED\n` +
    `═══════════════════════════════════════════\n` +
    `A previous attempt at this animation was reviewed and scored poorly. You MUST fix ALL of the following problems:\n` +
    `${feedback}\n` +
    `Do NOT repeat these mistakes. Address every issue listed above.`;
}

function saveArtifacts(
  promptEntry: Prompt,
  resp: GenerateResponse,
  report: QualityReport,
  feedbackUsed: string,
): string {
  const dirName = `${String(promptEntry.id).padStart(2, "0")}-${slugify(promptEntry.topic)}`;
  const dir = path.join(LIBRARY_DIR, dirName);
  fs.mkdirSync(dir, { recursive: true });

  if (resp.manimCode) {
    const pyContent = `from manim import *\nimport numpy as np\n\n${resp.manimCode}`;
    fs.writeFileSync(path.join(dir, "scene.py"), pyContent);
  }

  if (resp.videoData) {
    const b64 = resp.videoData.replace(/^data:video\/mp4;base64,/, "");
    fs.writeFileSync(path.join(dir, "animation.mp4"), Buffer.from(b64, "base64"));
  }

  const metadata = {
    promptId: promptEntry.id,
    topic: promptEntry.topic,
    prompt: promptEntry.prompt,
    feedbackUsed,
    fullPromptSent: buildFullPrompt(promptEntry.prompt, feedbackUsed),
    className: resp.className,
    historyId: resp.key,
    score: report.score,
    overall: report.overall,
    agentVisualScore: report.score,
    agentVisualOverall: report.overall,
    agentVisualReviewedAt: new Date().toISOString(),
    agentVisualIssues: report.checks.flatMap(c => c.deductions ?? []),
    durationSecs: resp.durationSecs,
    checks: report.checks.map((c) => ({
      name: c.name, score: c.score, maxPoints: c.maxPoints,
      status: c.status, deductions: c.deductions, note: c.note,
    })),
    savedAt: new Date().toISOString(),
  };
  fs.writeFileSync(path.join(dir, "metadata.json"), JSON.stringify(metadata, null, 2));
  return dir;
}

function loadSavedFeedback(promptId: number, topic: string): string {
  const dirName = `${String(promptId).padStart(2, "0")}-${slugify(topic)}`;
  const metaPath = path.join(LIBRARY_DIR, dirName, "metadata.json");
  try {
    if (!fs.existsSync(metaPath)) return "";
    const meta = JSON.parse(fs.readFileSync(metaPath, "utf-8"));
    return (meta.feedbackUsed as string) || "";
  } catch {
    return "";
  }
}

function getExistingScore(promptId: number, topic: string): number {
  return getDisplayScore(promptId, topic);
}

/** Score shown in the library UI: agentVisualScore if set, else rubric score. */
function getDisplayScore(promptId: number, topic: string): number {
  const dirName = `${String(promptId).padStart(2, "0")}-${slugify(topic)}`;
  const metaPath = path.join(LIBRARY_DIR, dirName, "metadata.json");
  try {
    if (!fs.existsSync(metaPath)) return 0;
    const meta = JSON.parse(fs.readFileSync(metaPath, "utf-8"));
    const avs = meta.agentVisualScore;
    if (typeof avs === "number") return avs;
    return (meta.score as number) || 0;
  } catch {
    return 0;
  }
}

function formatChecks(checks: QualityCheck[]): string {
  return checks.map((c) => `${c.name}: ${c.score}/${c.maxPoints}`).join(", ");
}

function pad(s: string, n: number): string {
  return s.length >= n ? s.slice(0, n) : s + " ".repeat(n - s.length);
}

function log(workerId: number | null, ...args: unknown[]) {
  const prefix = workerId !== null ? `[W${workerId}] ` : "";
  console.log(prefix + args.map(String).join(" "));
}

// ── Single prompt processing ────────────────────────────────────────

async function processPrompt(
  p: Prompt,
  serverUrl: string,
  skipTts: boolean,
  workerId: number | null,
  promptIndex: number,
  totalPrompts: number,
  initialFeedback = "",
  llmProvider?: string,
  llmModel?: string,
): Promise<BatchResult> {
  log(workerId, "━".repeat(60));
  log(workerId, `[${promptIndex + 1}/${totalPrompts}] Topic: ${p.topic} | Prompt #${p.id}`);
  log(workerId, `  "${p.prompt}"`);
  log(workerId, `  Server: ${serverUrl}`);
  if (initialFeedback) log(workerId, `  Warm-starting with saved feedback from prior run`);

  let bestScore = 0;
  let bestOverall = "fail";
  let bestHistoryId = "";
  let bestDuration = 0;
  let bestResponse: GenerateResponse | null = null;
  let bestReport: QualityReport | null = null;
  let bestFeedback = "";
  const scores: number[] = [];
  const details: BatchResult["details"] = [];
  let feedbackForNext = initialFeedback;
  let artifactDir = "";

  for (let attempt = 0; attempt < MAX_RETRIES; attempt++) {
    const attemptNum = attempt + 1;
    const hasFeedback = feedbackForNext.length > 0;
    log(workerId, `  Attempt ${attemptNum}/${MAX_RETRIES}${hasFeedback ? " (with feedback)" : ""}…`);
    const t0 = Date.now();

    try {
      const resp = await generate(serverUrl, p.prompt, skipTts, feedbackForNext || undefined, llmProvider, llmModel);
      const elapsed = ((Date.now() - t0) / 1000).toFixed(1);
      const score = resp.qualityReport?.score ?? 0;
      const overall = resp.qualityReport?.overall ?? "unknown";
      const checksStr = resp.qualityReport ? formatChecks(resp.qualityReport.checks) : "no validation";

      scores.push(score);
      details.push({
        attempt: attemptNum, score, overall, checks: checksStr,
        historyId: resp.key,
        feedbackSent: hasFeedback ? feedbackForNext.slice(0, 500) : "",
      });

      if (score > bestScore) {
        bestScore = score;
        bestOverall = overall;
        bestHistoryId = resp.key;
        bestDuration = resp.durationSecs;
        bestResponse = resp;
        bestReport = resp.qualityReport ?? null;
        bestFeedback = hasFeedback ? feedbackForNext : "";
      }

      const icon = score >= SCORE_TARGET ? "PASS" : "LOW ";
      log(workerId, `    ${icon} Score: ${score}/100 (${overall}) | ${elapsed}s | ${checksStr}`);

      if (score >= SCORE_TARGET) {
        log(workerId, `    Target reached on attempt ${attemptNum}!`);
        break;
      }

      if (resp.qualityReport && attemptNum < MAX_RETRIES) {
        feedbackForNext = buildFeedback(resp.qualityReport);
        if (feedbackForNext) {
          const deductionCount = resp.qualityReport.checks.reduce((n, c) => n + c.deductions.length, 0);
          log(workerId, `    Extracted ${deductionCount} deduction(s) for feedback`);
        }
      }
    } catch (err) {
      const elapsed = ((Date.now() - t0) / 1000).toFixed(1);
      const msg = err instanceof Error ? err.message : String(err);
      log(workerId, `    FAIL ${elapsed}s — ${msg.slice(0, 200)}`);
      scores.push(0);
      details.push({
        attempt: attemptNum, score: 0, overall: "error",
        checks: msg.slice(0, 200), historyId: "",
        feedbackSent: hasFeedback ? feedbackForNext.slice(0, 500) : "",
      });
      feedbackForNext = "";
    }
  }

  if (bestResponse && bestReport) {
    const existingScore = getExistingScore(p.id, p.topic);
    // Save when the new attempt passes the target (so a fresh >=90 video always
    // replaces an old visually-flawed one, even if the old metadata carried an
    // inflated rubric score), or when it strictly beats the existing score.
    if (bestScore >= SCORE_TARGET || bestScore > existingScore) {
      artifactDir = saveArtifacts(p, bestResponse, bestReport, bestFeedback);
      if (existingScore > 0) {
        log(workerId, `    Artifacts UPGRADED: ${existingScore} → ${bestScore} — saved to ${path.relative(process.cwd(), artifactDir)}/`);
      } else {
        log(workerId, `    Artifacts saved to: ${path.relative(process.cwd(), artifactDir)}/`);
      }
    } else {
      const dirName = `${String(p.id).padStart(2, "0")}-${slugify(p.topic)}`;
      artifactDir = path.join(LIBRARY_DIR, dirName);
      log(workerId, `    Kept existing artifacts (score ${existingScore} >= new best ${bestScore})`);
    }
  }

  const result: BatchResult = {
    id: p.id, topic: p.topic, prompt: p.prompt,
    bestScore, bestOverall, attempts: scores.length,
    passed: bestScore >= SCORE_TARGET, scores, details,
    bestHistoryId, durationSecs: bestDuration,
    artifactDir: artifactDir ? path.relative(process.cwd(), artifactDir) : "",
    timestamp: new Date().toISOString(),
  };

  saveResultAtomic(result);
  log(workerId, `  Best: ${bestScore}/100 (${bestOverall}) after ${scores.length} attempt(s) — ${result.passed ? "PASSED" : "DID NOT REACH TARGET"}`);
  return result;
}

// ── Main ──────────────────────────────────────────────────────────────

async function main() {
  const opts = getArgs();
  const skipTts = !opts.enableTts;

  console.log("╔══════════════════════════════════════════════════════════════╗");
  console.log("║     Prologue Batch Generator — Feedback Loop Edition        ║");
  console.log("╚══════════════════════════════════════════════════════════════╝");
  console.log();

  const baseUrl = opts.port ? `http://localhost:${opts.port}` : API_BASE;
  const servers = await discoverServers(baseUrl, opts.workers);
  if (servers.length === 0) {
    console.error("ERROR: No servers reachable starting from", baseUrl);
    console.error("Start server(s): PROLOGUE_VALIDATE=1 npm run dev:with-system-ca");
    process.exit(1);
  }
  console.log(`Discovered ${servers.length} server(s): ${servers.join(", ")}`);

  const allPrompts = loadPrompts();
  let prompts = selectPrompts(allPrompts, opts);
  if (opts.below !== null) {
    prompts = prompts.filter(p => getDisplayScore(p.id, p.topic) < opts.below!);
    console.log(`Filtered to ${prompts.length} prompt(s) with display score < ${opts.below}`);
  }
  const workerCount = Math.min(opts.workers, servers.length, prompts.length);

  console.log(`Selected ${prompts.length} prompt(s) out of ${allPrompts.length} total`);
  console.log(`Target score: ${SCORE_TARGET}/100 | Max retries: ${MAX_RETRIES} | Feedback: ON`);
  console.log(`Workers: ${workerCount} | TTS: ${skipTts ? "OFF" : "ON"} | Reuse feedback: ${opts.reuseFeedback ? "ON" : "OFF"}`);
  console.log();

  const remaining = prompts.filter((p) => getDisplayScore(p.id, p.topic) < SCORE_TARGET);

  if (remaining.length < prompts.length) {
    console.log(`Skipping ${prompts.length - remaining.length} already >= ${SCORE_TARGET} in library`);
  }

  if (remaining.length === 0) {
    console.log("All prompts already passed!");
    return;
  }

  const allResults: BatchResult[] = [];

  const getFeedback = (p: Prompt) =>
    opts.reuseFeedback ? loadSavedFeedback(p.id, p.topic) : "";

  if (workerCount <= 1) {
    for (let i = 0; i < remaining.length; i++) {
      const result = await processPrompt(remaining[i], servers[0], skipTts, null, i, remaining.length, getFeedback(remaining[i]), opts.llmProvider, opts.llmModel);
      allResults.push(result);
    }
  } else {
    let nextIndex = 0;
    const workerPromises: Promise<void>[] = [];

    for (let w = 0; w < workerCount; w++) {
      const serverUrl = servers[w % servers.length];
      workerPromises.push((async () => {
        while (true) {
          const idx = nextIndex++;
          if (idx >= remaining.length) break;
          const result = await processPrompt(remaining[idx], serverUrl, skipTts, w, idx, remaining.length, getFeedback(remaining[idx]), opts.llmProvider, opts.llmModel);
          allResults.push(result);
        }
      })());
    }

    await Promise.all(workerPromises);
  }

  // ── Summary ──────────────────────────────────────────────────────
  console.log();
  console.log("╔══════════════════════════════════════════════════════════════╗");
  console.log("║                        SUMMARY                              ║");
  console.log("╚══════════════════════════════════════════════════════════════╝");
  console.log();
  console.log(`${pad("ID", 4)} ${pad("Topic", 16)} ${pad("Score", 8)} ${pad("Tries", 6)} ${pad("Status", 8)} Prompt`);
  console.log("─".repeat(90));

  const finalResults = loadExistingResults();
  const relevant = finalResults.filter((r) => prompts.some((p) => p.id === r.id)).sort((a, b) => a.id - b.id);
  for (const r of relevant) {
    const status = r.passed ? "PASS" : "RETRY";
    const promptShort = r.prompt.length > 40 ? r.prompt.slice(0, 37) + "…" : r.prompt;
    console.log(`${pad(String(r.id), 4)} ${pad(r.topic, 16)} ${pad(`${r.bestScore}/100`, 8)} ${pad(String(r.attempts), 6)} ${pad(status, 8)} ${promptShort}`);
  }

  const passCount = relevant.filter((r) => r.passed).length;
  console.log();
  console.log(`${passCount}/${relevant.length} passed (score >= ${SCORE_TARGET})`);
  console.log(`Results saved to: ${RESULTS_FILE}`);
  console.log(`Artifacts saved to: ${LIBRARY_DIR}`);
}

main().catch((err) => {
  console.error("Fatal error:", err);
  process.exit(1);
});
