import type { Express } from "express";
import { createServer, type Server } from "http";
import { exec, spawn } from "child_process";
import { promisify } from "util";
import path from "path";
import fs from "fs";

const execAsync = promisify(exec);

/**
 * Resolve the Python interpreter to use for Manim / TTS rendering.
 * Prefers the project virtualenv (created with a Manim-capable Python),
 * then an explicit override, then the system python3.
 */
function resolvePythonBin(): string {
  const override = process.env.PROLOGUE_PYTHON?.trim();
  if (override && fs.existsSync(override)) return override;
  const venvPython = path.resolve(process.cwd(), ".venv/bin/python");
  if (fs.existsSync(venvPython)) return venvPython;
  return "python3";
}

const PYTHON_BIN = resolvePythonBin();

/** Large stderr from ffmpeg can exceed Node's default exec maxBuffer (~1 MiB) and fail the mux. */
const FFMPEG_EXEC_MAX_BUFFER = 50 * 1024 * 1024;
import {
  type LlmConfig,
  resolveConfig,
  resolveVisionConfig,
  llmChat,
  llmVision,
  availableModels,
  describeLlmFailure,
} from "./llm-provider";

const MEDIA_DIR = path.resolve(process.cwd(), "media");

// Ensure media dir exists
if (!fs.existsSync(MEDIA_DIR)) fs.mkdirSync(MEDIA_DIR, { recursive: true });

/**
 * Make LaTeX rendering work for Manim's MathTex/Tex.
 *
 * On this machine `latex` comes from MacTeX/TeX Live but `dvisvgm` is the
 * Homebrew build, which resolves TeX paths relative to its own Cellar dir and
 * therefore can't find texmf.cnf or the dvips PostScript headers (tex.pro …).
 * That surfaces as "Your installation does not support converting .dvi files
 * to SVG". Pointing the kpathsea root env vars at the TeX Live tree fixes it.
 * Set once at startup so every spawned Manim render inherits the vars.
 */
function configureTexEnv(): void {
  if (process.env.TEXMFROOT && fs.existsSync(process.env.TEXMFROOT)) return;
  const candidates: string[] = [];
  const tlBase = "/usr/local/texlive";
  try {
    if (fs.existsSync(tlBase)) {
      for (const d of fs.readdirSync(tlBase)) {
        const root = path.join(tlBase, d);
        if (fs.existsSync(path.join(root, "texmf-dist"))) candidates.push(root);
      }
    }
  } catch { /* ignore */ }
  // Prefer a year-named full/basic tree (e.g. 2025basic); fall back to any.
  candidates.sort().reverse();
  const root = candidates.find(c => fs.existsSync(path.join(c, "texmf-dist", "web2c")));
  if (!root) {
    console.warn("TeX: no TeX Live tree found under", tlBase, "— MathTex renders may fail");
    return;
  }
  const dist = path.join(root, "texmf-dist");
  process.env.TEXMFROOT = root;
  process.env.TEXMFDIST = dist;
  process.env.TEXMFMAIN = dist;
  process.env.TEXMFCNF = path.join(dist, "web2c");
  if (!process.env.TEXMFVAR) process.env.TEXMFVAR = path.join(root, "texmf-var");
  console.log("TeX: configured kpathsea root ->", root);
}
configureTexEnv();

// ─────────────────────────────────────────────────
// Scene registry (mirrors Python registry)
// ─────────────────────────────────────────────────
const SCENE_REGISTRY: Record<string, { className: string; title: string; description: string; category: string; level: string }> = {
  pythagorean_theorem: { className: "PythagoreanTheoremScene", title: "Pythagorean Theorem", description: "Visualize a² + b² = c² with squares on each side of a right triangle.", category: "Geometry", level: "Middle School" },
  trig_unit_circle: { className: "TrigUnitCircleScene", title: "Unit Circle & Trigonometry", description: "Animate the unit circle with sin and cos as the angle rotates.", category: "Trigonometry", level: "High School" },
  derivative: { className: "DerivativeScene", title: "Derivative as Tangent Slope", description: "Show how the derivative is the slope of the tangent line at any point.", category: "Calculus", level: "High School / College" },
  limit: { className: "LimitScene", title: "The Concept of a Limit", description: "Approach a point on a curve from both sides to understand limits.", category: "Calculus", level: "High School / College" },
  integration: { className: "IntegrationScene", title: "Area Under a Curve", description: "Riemann rectangles converging to the exact integral as n → ∞.", category: "Calculus", level: "High School / College" },
  quadratic_formula: { className: "QuadraticFormulaScene", title: "Quadratic Formula", description: "Plot a parabola and find roots using the quadratic formula.", category: "Algebra", level: "Middle / High School" },
  vectors: { className: "VectorScene", title: "Vectors & Linear Combination", description: "Vector addition visualized with the parallelogram rule.", category: "Linear Algebra", level: "High School / College" },
  exponential_growth: { className: "ExponentialGrowthScene", title: "Exponential vs. Linear Growth", description: "Compare exponential and linear growth side by side.", category: "Algebra", level: "Middle / High School" },
  binomial_distribution: { className: "BinomialDistributionScene", title: "Binomial Distribution", description: "Animate the binomial probability distribution as a bar chart.", category: "Statistics", level: "High School / College" },
};

// In-progress renders (conceptId → promise)
const renderCache: Record<string, string> = {};

function runPythonRender(
  script: string,
  args: string[],
  timeoutMs = 150_000,
  extraEnv: Record<string, string> = {},
): Promise<{ path?: string; error?: string }> {
  return new Promise((resolve) => {
    let settled = false;
    const proc = spawn(PYTHON_BIN, [script, ...args], {
      env: { ...process.env, DISPLAY: ":0", PYTHONUNBUFFERED: "1", ...extraEnv },
    });
    let stdout = "";
    let stderr = "";
    const finish = (payload: { path?: string; error?: string }) => {
      if (settled) return;
      settled = true;
      clearTimeout(timer);
      resolve(payload);
    };
    const timer = setTimeout(() => {
      proc.kill("SIGTERM");
      finish({ error: `Render timeout (${Math.round(timeoutMs / 1000)}s)` });
    }, timeoutMs);
    proc.stdout.on("data", (d: Buffer) => (stdout += d.toString()));
    proc.stderr.on("data", (d: Buffer) => (stderr += d.toString()));
    proc.on("close", (code) => {
      if (settled) return;
      if (code !== 0) {
        finish({ error: (stderr + stdout).slice(-3000) });
        return;
      }
      const pathLine = stdout.split(/\r?\n/).find((l) => l.trimStart().startsWith("PATH:"));
      if (pathLine) finish({ path: pathLine.trim().slice("PATH:".length).trim() });
      else finish({ error: "No path returned.\n" + stdout.slice(-1000) });
    });
    proc.on("error", (e) => finish({ error: String(e) }));
  });
}

/**
 * Remove a Manim render cache folder (custom_<hash>) after the video has been
 * read into memory. Runs asynchronously so it never blocks the response.
 */
function cleanupRenderFolder(videoPath: string): void {
  try {
    const videoDir = path.dirname(videoPath);
    const mediaDir = path.resolve(process.cwd(), "media");
    // Only clean folders directly under media/ that match the custom_ pattern
    const relative = path.relative(mediaDir, videoDir);
    const topFolder = relative.split(path.sep)[0];
    if (!topFolder || !topFolder.startsWith("custom_")) return;
    const folderToRemove = path.join(mediaDir, topFolder);
    setTimeout(() => {
      try {
        fs.rmSync(folderToRemove, { recursive: true, force: true });
        console.log("Cleaned up render cache:", topFolder);
      } catch (e) {
        console.warn("Render cache cleanup failed (non-fatal):", String(e).slice(0, 200));
      }
    }, 3000);
  } catch {}
}

/**
 * Fix literal control characters (newlines, tabs, etc.) embedded inside JSON string values.
 * The LLM frequently emits real \n bytes inside the "code" string instead of \\n.
 * We scan char-by-char, track whether we're inside a JSON string, and escape bare
 * control characters found there.
 */
function fixJsonControlChars(str: string): string {
  let result = "";
  let inString = false;
  let i = 0;
  while (i < str.length) {
    const ch = str[i];
    if (inString) {
      if (ch === '\\') {
        // Pass through escape sequence as-is
        result += ch;
        i++;
        if (i < str.length) { result += str[i]; i++; }
        continue;
      }
      if (ch === '"') {
        inString = false;
        result += ch;
        i++;
        continue;
      }
      // Escape bare control characters inside strings
      const code = ch.charCodeAt(0);
      if (code < 0x20) {
        if (code === 0x0a) result += "\\n";
        else if (code === 0x0d) result += "\\r";
        else if (code === 0x09) result += "\\t";
        else result += `\\u${code.toString(16).padStart(4, "0")}`;
        i++;
        continue;
      }
    } else {
      if (ch === '"') inString = true;
    }
    result += ch;
    i++;
  }
  return result;
}

/**
 * Extract a JSON string value for a given key from raw LLM text.
 * Handles escaped characters by scanning char-by-char. Resilient to truncation.
 */
function extractStringField(text: string, key: string): string | null {
  const pattern = `"${key}"`;
  const keyIdx = text.indexOf(pattern);
  if (keyIdx < 0) return null;

  let i = keyIdx + pattern.length;
  while (i < text.length && text[i] !== '"') i++;
  if (i >= text.length) return null;
  i++; // skip opening quote

  let val = "";
  while (i < text.length) {
    if (text[i] === '\\' && i + 1 < text.length) {
      val += text[i] + text[i + 1];
      i += 2;
    } else if (text[i] === '"') {
      break;
    } else {
      val += text[i];
      i++;
    }
  }
  try {
    return JSON.parse(`"${val}"`);
  } catch {
    return val.replace(/\\n/g, "\n").replace(/\\t/g, "\t").replace(/\\"/g, '"').replace(/\\\\/g, "\\");
  }
}

// ─────────────────────────────────────────────────
// Quality validation types
// ─────────────────────────────────────────────────
type QualityCheckStatus = "pass" | "warn" | "fail";
interface QualityCheck {
  name: string;
  status: QualityCheckStatus;
  score: number;
  maxPoints: number;
  deductions: string[];
  note: string;
}
interface QualityReport {
  overall: QualityCheckStatus;
  score: number;
  checks: QualityCheck[];
}

/**
 * Extract `maxFrames` keyframes from a video as base64-encoded PNGs, spread
 * evenly across the whole clip (first, last, and equally spaced in between).
 */
async function extractKeyframes(videoPath: string, maxFrames = 16): Promise<string[]> {
  fs.mkdirSync(MEDIA_DIR, { recursive: true });
  const tmpDir = fs.mkdtempSync(path.join(MEDIA_DIR, "qc_frames_XXXXXX"));
  console.log("QC: extracting keyframes from", videoPath, "→", tmpDir);
  try {
    const pattern = path.join(tmpDir, "frame_%04d.png");
    const { stdout: durOut } = await execAsync(
      `ffprobe -v error -show_entries format=duration -of csv=p=0 "${videoPath}"`,
      { maxBuffer: 2 * 1024 * 1024 },
    );
    const duration = parseFloat(durOut.trim());
    console.log("QC: video duration =", duration);
    if (!Number.isFinite(duration) || duration <= 0) return [];

    // Spread maxFrames evenly across the whole clip.
    const interval = Math.max(0.5, duration / maxFrames);
    console.log(`QC: sampling ${maxFrames} frame(s), one every ${interval.toFixed(2)}s`);
    await execAsync(
      `ffmpeg -v error -i "${videoPath}" -vf "fps=1/${interval},scale=640:-2" -frames:v ${maxFrames} "${pattern}"`,
      { maxBuffer: 16 * 1024 * 1024 },
    );

    const frameFiles = fs.readdirSync(tmpDir).filter(f => f.endsWith(".png")).sort();
    console.log("QC: extracted", frameFiles.length, "frames");
    return frameFiles.map(f => fs.readFileSync(path.join(tmpDir, f)).toString("base64"));
  } catch (err) {
    console.warn("QC: keyframe extraction failed:", String(err).slice(0, 500));
    return [];
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
}

/**
 * Send keyframes to Claude Vision to evaluate animation quality.
 * Non-blocking: returns null on any failure so the main flow continues.
 */
async function validateAnimation(
  videoPath: string,
  prompt: string,
  _manimCode: string,
  llmOverrides?: { provider?: string; model?: string },
  voiceoverScript?: string,
  subtitleCues?: Array<{start: number; end: number; text: string}>,
): Promise<QualityReport | null> {
  console.log("QC: starting quality validation for prompt:", prompt.slice(0, 80));
  try {
    // Check 16 evenly-spaced frames across the clip (was 8).
    const frames = await extractKeyframes(videoPath, 16);
    if (frames.length === 0) {
      console.warn("QC: no keyframes extracted, skipping validation");
      return null;
    }

    const visionConfig = resolveVisionConfig(llmOverrides);
    console.log("QC: sending", frames.length, "frames to", visionConfig.provider, "(model:", visionConfig.model, ")");

    const visionImages = frames.map(b64 => ({
      base64: b64,
      mediaType: "image/png" as const,
    }));

    const hasVoiceover = voiceoverScript && voiceoverScript.length > 20;
    const voiceoverSection = hasVoiceover ? `

═══════════════════════════════════════════
VOICEOVER SCRIPT (for sync validation)
═══════════════════════════════════════════
The following narration script was generated to accompany this animation:

"${voiceoverScript}"

${subtitleCues && subtitleCues.length > 0 ? `Subtitle timing cues (start/end in seconds):
${subtitleCues.map(c => `  [${c.start.toFixed(1)}s – ${c.end.toFixed(1)}s] "${c.text}"`).join("\n")}` : ""}
` : "";

    const voiceoverCriterion = hasVoiceover ? `
6. VOICEOVER-ANIMATION SYNC — 15 points max
═══════════════════════════════════════════
Compare the voiceover script above against what is VISIBLE in the keyframes. The narration should describe what the viewer actually sees.

Check for:
- Does the narration describe visuals that DO appear in the animation? (e.g., if narration says "look at this triangle", is a triangle visible?)
- Does the narration describe visuals that are NOT present? (e.g., narration says "the blue circle grows" but no blue circle is visible in any frame)
- Is the narration describing content in approximately the right order? (early narration matches early frames, late narration matches late frames)
- Does the narration refer to colors, shapes, or labels that match what's on screen?
- Is the narration talking about something completely different from what's shown?
- Does the narration skip major visual elements that appear prominently on screen?

Deduction guide:
- Narration describes content that is completely absent from the animation: -12 to -15
- Narration refers to specific visuals (colors, shapes, labels) that don't match what's shown: -8 to -12
- Narration order is significantly misaligned with animation order: -5 to -8
- Minor mismatches (e.g., narration says "green" but it's teal): -2 to -4
- Narration matches animation well: 0 deductions
` : "";

    const totalPoints = hasVoiceover ? 115 : 100;
    const passThreshold = hasVoiceover ? 86 : 75;
    const warnThreshold = hasVoiceover ? 57 : 50;

    const validationPrompt = `You are an expert quality reviewer for educational math animations made with Manim.
You must be STRICT and CRITICAL. Do not give the benefit of the doubt.

The user asked for: "${prompt}"
${voiceoverSection}
Below are ${frames.length} keyframes extracted at regular intervals from the rendered animation (frame 1 is near the start, frame ${frames.length} is the final frame).

Score the animation on these ${hasVoiceover ? "6" : "5"} criteria. Each has a maximum point value. Deduct points for every issue found. List each deduction explicitly.

═══════════════════════════════════════════
1. CONCEPT ACCURACY — 40 points max (most important)
═══════════════════════════════════════════
This is the highest-weighted criterion because a wrong concept teaches wrong math.
- Is the core mathematical concept CORRECTLY represented?
- Are ALL formulas, equations, labels, and numeric values mathematically correct?
- For geometric concepts: are shapes constructed correctly? (e.g., a Fibonacci spiral must actually spiral outward through Fibonacci-ratio squares, a Pythagorean theorem must show squares ON the sides of the triangle, not inside)
- For algebraic concepts: are steps shown in the correct order with correct transformations?
- Are there any misleading simplifications or outright errors?

Deduction guide:
- Fundamental concept wrong (e.g., spiral doesn't spiral, wrong formula shown): -25 to -40
- Partially correct but key element flawed (e.g., spiral drawn but shape/ratio wrong): -15 to -25
- Minor label or value error: -5 to -10
- All correct: 0 deductions

2. GEOMETRIC & VISUAL CONSTRUCTION — 20 points max
═══════════════════════════════════════════
- Are shapes properly constructed? (circles look circular, squares have right angles, spirals curve smoothly)
- Are geometric relationships correct? (parallel lines are parallel, perpendicular lines meet at 90°, tangent lines touch curves at exactly one point)
- Do constructed elements match their mathematical definition? (e.g., Fibonacci squares must have side lengths matching the sequence 1,1,2,3,5,8…; golden spiral must pass through square corners)
- Are any shapes malformed, lopsided, or visually broken?

Deduction guide:
- Major construction error (shape fundamentally wrong): -15 to -20
- Shape exists but proportions/positioning are off: -8 to -12
- Minor visual imperfection: -3 to -5

3. LAYOUT & READABILITY — 15 points max
═══════════════════════════════════════════
THIS IS THE MOST COMMONLY MISSED ISSUE. Examine EVERY frame carefully for overlap.

For EACH frame, check:
- Do any text labels, formulas, or annotations overlap with shapes (lines, triangles, circles, arcs)?
- Do any text elements overlap with OTHER text elements?
- Are vertex/point labels colliding with nearby text (e.g., proof steps, descriptions)?
- When multiple elements are shown simultaneously (e.g., a geometric figure + proof text), do they share the same vertical/horizontal space and collide?
- Is text readable and appropriately sized?
- Are objects within the visible frame (nothing cut off at edges)?
- Is the screen well-organized or cluttered?

Common overlap patterns to watch for:
- Proof text rows placed at the same Y-coordinate as shape vertices
- Labels like "CPCTC", "Given", etc. colliding with vertex labels (A, B, C)
- Text placed along or near geometric edges (triangle sides, lines)
- Multiple text items stacked without sufficient vertical spacing

Deduction guide:
- Text overlapping shapes or other text, making content unreadable: -10 to -15
- Moderate overlap where content is partially obscured but still guessable: -5 to -8
- Crowded layout with elements very close but not directly overlapping: -3 to -5
- Minor spacing issues: -2 to -3
- IMPORTANT: Deduct for EACH frame where overlap occurs, not just once overall

4. ENDING & PACING — 15 points max
═══════════════════════════════════════════
IMPORTANT: Look carefully at the LAST 2-3 frames.
- Does the animation have a clear, satisfying conclusion? (e.g., summary text, "Key Takeaway", final formula highlight)
- Or does it end abruptly mid-explanation with content still appearing/animating?
- Is the final frame a proper ending screen, or does it look like the animation was cut off?
- Does the pacing feel rushed at the end? (lots of new content crammed into final frames)
- Is there a proper self.wait() at the end giving the viewer time to absorb the final content?
- Is the main diagram/figure STILL VISIBLE during the Key Takeaway? The diagram should remain on screen (possibly scaled down and shifted to one side) so the viewer can see both the visual and the summary text together. If the ending shows ONLY text with no diagram, that is a deduction.

Deduction guide:
- Animation clearly cut off mid-sentence or mid-animation: -12 to -15
- Ends too abruptly (no summary, no final pause, content still appearing): -8 to -12
- Diagram completely removed during Key Takeaway (only text visible): -4 to -6
- Ending exists but feels rushed: -4 to -6
- Proper conclusion with diagram visible and final pause: 0 deductions

5. COMPLETENESS — 10 points max
═══════════════════════════════════════════
- Does the animation cover the topic adequately? (introduction → explanation → example → conclusion)
- Are key aspects of the concept missing?
- Does it match what the user asked for?

Deduction guide:
- Major aspect of the topic missing: -7 to -10
- Covers topic but skips a meaningful part: -3 to -5
- Complete coverage: 0 deductions
${voiceoverCriterion}
═══════════════════════════════════════════
RESPONSE FORMAT
═══════════════════════════════════════════
Return ONLY a valid JSON object. For each check, provide:
- "name": the criterion name
- "score": points awarded (0 to maxPoints)
- "maxPoints": the maximum for this criterion
- "deductions": array of strings, each describing one specific issue found (empty array if none)
- "status": "pass" if score >= 80% of max, "warn" if score >= 50% of max, "fail" if below 50%
- "note": one-sentence summary

Top-level fields:
- "score": total points out of ${totalPoints} (sum of all criteria)
- "overall": "pass" if score >= ${passThreshold}, "warn" if score >= ${warnThreshold}, "fail" if below ${warnThreshold}

Example:
{"score":62,"overall":"warn","checks":[{"name":"Concept Accuracy","score":25,"maxPoints":40,"status":"warn","deductions":["Fibonacci spiral does not curve through the corners of the squares","Square ratios do not match Fibonacci sequence"],"note":"Core concept present but spiral construction is geometrically incorrect."},{"name":"Geometric & Visual Construction","score":10,"maxPoints":20,"status":"fail","deductions":["Spiral is drawn as a series of straight arcs rather than smooth quarter-circles","Squares are not aligned edge-to-edge"],"note":"Shapes are malformed and do not match mathematical definitions."},{"name":"Layout & Readability","score":12,"maxPoints":15,"status":"pass","deductions":["Minor overlap between '8' label and spiral line"],"note":"Generally readable with one minor overlap."},{"name":"Ending & Pacing","score":7,"maxPoints":15,"status":"fail","deductions":["Animation ends abruptly with no summary or final pause","Last frame shows content still being animated"],"note":"No conclusion; appears cut off mid-explanation."},{"name":"Completeness","score":8,"maxPoints":10,"status":"pass","deductions":["Missing connection to golden ratio"],"note":"Covers the main topic adequately."}${hasVoiceover ? `,{"name":"Voiceover-Animation Sync","score":10,"maxPoints":15,"status":"warn","deductions":["Narration mentions 'blue triangle' but the triangle is red in frames 2-4","Narration describes graph transformation not visible until frame 6 but spoken during frame 3 timing"],"note":"Several visual references in narration don't match what's shown on screen."}` : ""}]}`;

    const visionResult = await llmVision(visionConfig, {
      textPrompt: validationPrompt,
      images: visionImages,
      maxTokens: 1800,
    });

    const text = visionResult.text;
    const jsonMatch = text.match(/\{[\s\S]*\}/);
    if (!jsonMatch) return null;

    const parsed = JSON.parse(jsonMatch[0]) as QualityReport;
    if (typeof parsed.score !== "number" || !Array.isArray(parsed.checks)) return null;

    // Normalize to /100 when voiceover sync adds extra points
    if (hasVoiceover && totalPoints > 100) {
      const rawTotal = parsed.checks.reduce((s, c) => s + c.score, 0);
      const rawMax = parsed.checks.reduce((s, c) => s + c.maxPoints, 0);
      parsed.score = rawMax > 0 ? Math.round((rawTotal / rawMax) * 100) : 0;
    }

    parsed.overall = parsed.score >= 75 ? "pass" : parsed.score >= 50 ? "warn" : "fail";
    for (const c of parsed.checks) {
      c.deductions = c.deductions ?? [];
      const pct = c.maxPoints > 0 ? c.score / c.maxPoints : 0;
      c.status = pct >= 0.8 ? "pass" : pct >= 0.5 ? "warn" : "fail";
    }

    console.log(`Quality validation: ${parsed.score}/100 (${parsed.overall}) — ${parsed.checks.map(c => `${c.name}: ${c.score}/${c.maxPoints}`).join(", ")}`);
    return parsed;
  } catch (err) {
    console.warn("Quality validation failed (non-fatal):", String(err).slice(0, 300));
    return null;
  }
}

export async function registerRoutes(httpServer: Server, app: Express): Promise<Server> {
  // ── GET /api/scenes ────────────────────────────────────────────────────
  app.get("/api/scenes", (_req, res) => {
    const list = Object.entries(SCENE_REGISTRY).map(([id, meta]) => ({
      id,
      ...meta,
    }));
    res.json(list);
  });

  // ── POST /api/render ──────────────────────────────────────────────────
  // Body: { conceptId: string }
  app.post("/api/render", async (req, res) => {
    const { conceptId } = req.body as { conceptId?: string };
    if (!conceptId || !SCENE_REGISTRY[conceptId]) {
      res.status(400).json({ error: "Invalid conceptId" });
      return;
    }

    const meta = SCENE_REGISTRY[conceptId];

    // Check cache
    if (renderCache[conceptId]) {
      res.json({ videoUrl: `/api/video/${conceptId}` });
      return;
    }

    // Check disk cache
    const cacheDir = path.join(MEDIA_DIR, conceptId);
    const existingMp4 = fs.existsSync(cacheDir)
      ? fs.readdirSync(cacheDir, { recursive: true }).find((f) => String(f).endsWith(".mp4"))
      : null;

    if (existingMp4) {
      renderCache[conceptId] = path.join(cacheDir, String(existingMp4));
      res.json({ videoUrl: `/api/video/${conceptId}` });
      return;
    }

    // Run render via Python helper script
    const helperScript = path.resolve(process.cwd(), "server/render_helper.py");
    const result = await runPythonRender(helperScript, [conceptId, meta.className, "l"]);

    if (result.error) {
      console.error("Manim render error:", result.error);
      res.status(500).json({ error: result.error });
      return;
    }

    renderCache[conceptId] = result.path!;
    res.json({ videoUrl: `/api/video/${conceptId}` });
  });

  // ── POST /api/render-custom ───────────────────────────────────────────
  app.post("/api/render-custom", async (req, res) => {
    const { code, className } = req.body as { code?: string; className?: string };
    if (!code || !className) {
      res.status(400).json({ error: "code and className are required" });
      return;
    }

    const helperScript = path.resolve(process.cwd(), "server/render_custom_helper.py");
    const codeB64 = Buffer.from(code).toString("base64");
    const result = await runPythonRender(helperScript, [className, codeB64]);

    if (result.error) {
      res.status(500).json({ error: result.error });
      return;
    }

    const key = `custom_${className}`;
    renderCache[key] = result.path!;
    res.json({ videoUrl: `/api/video-custom/${key}` });
  });

  // ── GET /api/video/:conceptId ─────────────────────────────────────────
  app.get("/api/video/:conceptId", (req, res) => {
    const { conceptId } = req.params;
    // Walk media dir for this concept
    const cacheDir = path.join(MEDIA_DIR, conceptId);
    let mp4: string | undefined;

    if (fs.existsSync(cacheDir)) {
      const files = fs.readdirSync(cacheDir, { recursive: true }) as string[];
      const found = files.find((f) => f.endsWith(".mp4"));
      if (found) mp4 = path.join(cacheDir, found);
    }

    if (!mp4 && renderCache[conceptId]) mp4 = renderCache[conceptId];

    if (!mp4 || !fs.existsSync(mp4)) {
      res.status(404).json({ error: "Video not found. Please render first." });
      return;
    }

    res.setHeader("Content-Type", "video/mp4");
    res.setHeader("Accept-Ranges", "bytes");
    const stat = fs.statSync(mp4);
    const range = req.headers.range;

    if (range) {
      const parts = range.replace(/bytes=/, "").split("-");
      const start = parseInt(parts[0], 10);
      const end = parts[1] ? parseInt(parts[1], 10) : stat.size - 1;
      const chunkSize = end - start + 1;
      res.status(206);
      res.setHeader("Content-Range", `bytes ${start}-${end}/${stat.size}`);
      res.setHeader("Content-Length", chunkSize);
      fs.createReadStream(mp4, { start, end }).pipe(res);
    } else {
      res.setHeader("Content-Length", stat.size);
      fs.createReadStream(mp4).pipe(res);
    }
  });

  // ── GET /api/batch-library ── list batch-generated artifacts ──────
  app.get("/api/batch-library", (_req, res) => {
    const batchDir = path.join(MEDIA_DIR, "batch-library");
    if (!fs.existsSync(batchDir)) { res.json([]); return; }

    // Build a lookup from batchLibraryRef → subtitleCues so batch entries can carry cues
    const historyPath = path.join(MEDIA_DIR, "history", "history.json");
    const cuesByRef: Record<string, Array<{start: number; end: number; text: string}>> = {};
    try {
      if (fs.existsSync(historyPath)) {
        const hist = JSON.parse(fs.readFileSync(historyPath, "utf-8")) as Array<Record<string, unknown>>;
        for (const h of hist) {
          const ref = h.batchLibraryRef as string | undefined;
          const cues = h.subtitleCues as Array<{start: number; end: number; text: string}> | undefined;
          if (ref && cues && cues.length > 0) {
            cuesByRef[ref] = cues;
          }
        }
      }
    } catch { /* history unavailable — proceed without cues */ }

    const entries: Array<Record<string, unknown>> = [];
    for (const dir of fs.readdirSync(batchDir).sort()) {
      const metaPath = path.join(batchDir, dir, "metadata.json");
      if (!fs.existsSync(metaPath)) continue;
      try {
        const meta = JSON.parse(fs.readFileSync(metaPath, "utf-8"));
        const hasVisualAssessment = typeof meta.agentVisualScore === "number";
        const displayScore = hasVisualAssessment ? meta.agentVisualScore : meta.score;
        const displayOverall = displayScore >= 75 ? "pass" : displayScore >= 50 ? "warn" : "fail";

        // When a visual assessment exists, build checks from the visual issues
        // instead of showing the structural self-assessment checks (which don't
        // match the visual score).
        let displayChecks = meta.checks;
        if (hasVisualAssessment && meta.checks) {
          const visualIssues: string[] = meta.agentVisualIssues ?? [];
          const structuralTotal = (meta.checks as Array<{score: number; maxPoints: number}>)
            .reduce((sum: number, c: {maxPoints: number}) => sum + c.maxPoints, 0);
          const structuralScore = (meta.checks as Array<{score: number}>)
            .reduce((sum: number, c: {score: number}) => sum + c.score, 0);
          const deductionFromVisual = structuralScore - meta.agentVisualScore;

          displayChecks = [
            // Show structural checks scaled proportionally to the visual score
            ...(meta.checks as Array<{name: string; score: number; maxPoints: number; status: string; deductions: string[]; note: string}>).map(
              (c: {name: string; score: number; maxPoints: number; status: string; deductions: string[]; note: string}) => {
                const ratio = structuralTotal > 0 ? meta.agentVisualScore / structuralScore : 1;
                const adjusted = Math.round(c.score * ratio);
                const adjStatus = adjusted / c.maxPoints >= 0.8 ? "pass" : adjusted / c.maxPoints >= 0.5 ? "warn" : "fail";
                return { ...c, score: adjusted, status: adjStatus };
              }
            ),
            // Add a "Visual Issues" check showing what the agent found
            ...(visualIssues.length > 0 ? [{
              name: "Visual Issues",
              score: 0,
              maxPoints: deductionFromVisual > 0 ? deductionFromVisual : 0,
              status: "fail" as const,
              deductions: visualIssues,
              note: "Issues found during visual frame review",
            }] : []),
          ];
        }

        entries.push({
          id: dir,
          promptId: meta.promptId,
          topic: meta.topic,
          prompt: meta.prompt,
          score: displayScore,
          overall: displayOverall,
          durationSecs: meta.durationSecs,
          className: meta.className,
          savedAt: meta.savedAt,
          hasVideo: fs.existsSync(path.join(batchDir, dir, "animation.mp4")),
          hasVoiceover: meta.hasVoiceover ?? false,
          subtitleCues: cuesByRef[dir] ?? [],
          qualityReport: displayChecks ? { score: displayScore, overall: displayOverall, checks: displayChecks } : undefined,
          agentVisualIssues: meta.agentVisualIssues ?? [],
        });
      } catch { /* skip broken entries */ }
    }
    res.json(entries);
  });

  // ── GET /api/batch-library/:id/video ── serve batch video ─────────
  app.get("/api/batch-library/:id/video", (req, res) => {
    const { id } = req.params;
    const mp4Path = path.join(MEDIA_DIR, "batch-library", id, "animation.mp4");
    if (!fs.existsSync(mp4Path)) { res.status(404).json({ error: "Video not found" }); return; }
    const stat = fs.statSync(mp4Path);
    res.setHeader("Content-Type", "video/mp4");
    res.setHeader("Content-Length", stat.size);
    fs.createReadStream(mp4Path).pipe(res);
  });

  // ── POST /api/batch-library/:id/revalidate ── re-run the visual quality
  // review (16 evenly-spaced keyframes) on an existing library video and
  // persist a fresh agentVisualScore into its metadata.json.
  app.post("/api/batch-library/:id/revalidate", async (req, res) => {
    const { id } = req.params;
    const dir = path.join(MEDIA_DIR, "batch-library", id);
    const mp4Path = path.join(dir, "animation.mp4");
    const metaPath = path.join(dir, "metadata.json");
    if (!fs.existsSync(mp4Path) || !fs.existsSync(metaPath)) {
      res.status(404).json({ error: "Library entry not found" });
      return;
    }
    try {
      const meta = JSON.parse(fs.readFileSync(metaPath, "utf-8"));
      const prompt = (meta.prompt as string) || (meta.topic as string) || id;
      const report = await validateAnimation(mp4Path, prompt, "");
      if (!report) {
        res.status(502).json({ error: "Visual review returned no result" });
        return;
      }
      const issues = report.checks.flatMap(c => c.deductions ?? []);
      meta.agentVisualScore = report.score;
      meta.agentVisualOverall = report.overall;
      meta.agentVisualChecks = report.checks;
      meta.agentVisualIssues = issues;
      meta.agentVisualReviewedAt = new Date().toISOString();
      fs.writeFileSync(metaPath, JSON.stringify(meta, null, 2));
      console.log(`Revalidate ${id}: agentVisualScore -> ${report.score} (${report.overall})`);
      res.json({ id, agentVisualScore: report.score, overall: report.overall, issues });
    } catch (e) {
      res.status(500).json({ error: `Revalidation failed: ${String(e).slice(0, 300)}` });
    }
  });

  // ── GET /api/library/:id ── serve pre-generated AI library entry
  app.get("/api/library/:id", (req, res) => {
    const { id } = req.params;
    const libraryDir = path.join(MEDIA_DIR, "library");
    const filePath = path.join(libraryDir, `${id}.json`);
    if (!fs.existsSync(filePath)) {
      res.status(404).json({ error: "Library entry not found" });
      return;
    }
    try {
      const data = JSON.parse(fs.readFileSync(filePath, "utf8"));
      res.json({
        videoData: data.videoData,
        subtitleCues: data.subtitleCues ?? [],
        hasVoiceover: data.hasVoiceover ?? false,
        prompt: data.prompt ?? id,
      });
    } catch (e) {
      res.status(500).json({ error: "Failed to read library entry" });
    }
  });

  // Custom video endpoint
  app.get("/api/video-custom/:key", (req, res) => {
    const { key } = req.params;
    const mp4 = renderCache[key];
    if (!mp4 || !fs.existsSync(mp4)) {
      res.status(404).json({ error: "Custom video not found." });
      return;
    }
    res.setHeader("Content-Type", "video/mp4");
    const stat = fs.statSync(mp4);
    res.setHeader("Content-Length", stat.size);
    fs.createReadStream(mp4).pipe(res);
  });

  // ── POST /api/generate ───────────────────────────────────────────────
  // Body: { prompt: string }
  // 1. LLM generates Manim code + voiceover script simultaneously
  // 2. Manim renders the animation
  // 3. ElevenLabs generates TTS audio from the voiceover script
  // 4. ffmpeg muxes audio + video into final MP4
  // 5. Returns { videoData: "data:video/mp4;base64,..." }
  app.get("/api/models", (_req, res) => {
    const models = availableModels();
    const current = (() => {
      try { return resolveConfig(); }
      catch { return null; }
    })();
    res.json({ models, current: current ? { provider: current.provider, model: current.model } : null });
  });

  app.post("/api/generate", async (req, res) => {
    const { prompt, pacing = "standard", feedback, skipTts, ttsBackend, llmProvider, llmModel } = req.body as {
      prompt?: string; pacing?: "standard" | "instructor"; feedback?: string;
      skipTts?: boolean; ttsBackend?: string; llmProvider?: string; llmModel?: string;
    };
    if (!prompt || !prompt.trim()) {
      res.status(400).json({ error: "prompt is required" });
      return;
    }
    const isInstructor = pacing === "instructor";

    // ── Step 1: Ask the LLM for Manim code + voiceover script ────────
    let manimCode: string;
    let className: string;
    let voiceoverScript: string = "";
    let subtitleCues: Array<{start: number; end: number; text: string}> = [];

    let llmConfig: LlmConfig;
    try {
      llmConfig = resolveConfig({ provider: llmProvider, model: llmModel });
    } catch (err) {
      res.status(503).json({ error: (err as Error).message });
      return;
    }

    try {
      const durationGuidance = isInstructor
        ? `LET THE CONCEPT DICTATE THE LENGTH — but keep code concise.

Duration guidelines:
  • Simple concept (single formula, one visual): 60–90 seconds
  • Medium concept (a theorem with proof or 2–3 steps): 90–140 seconds
  • Complex concept (multi-step derivation, multiple visuals): 140–180 seconds

The animation should be exactly as long as the concept needs — no more, no less. NEVER rush the ending, but also do NOT pad with unnecessary content.
IMPORTANT: Keep your Manim code DRY. Use loops and helper functions to avoid repetitive code. The code should be under 200 lines.
Pace: ~1.4 words per second for narration.`
        : `LET THE CONCEPT DICTATE THE LENGTH — but keep code concise.

Duration guidelines:
  • Simple concept: 45–60 seconds
  • Medium concept: 60–90 seconds
  • Complex concept: 90–120 seconds

The animation should be as long as needed — no more, no less. Keep Manim code DRY and under 150 lines.`;

      const systemPrompt = `You are an expert Manim Community (v0.20.1) educator writing clear, visual math animations for classroom use.

TARGET LENGTH — ADAPTIVE:
${durationGuidance}
Use self.wait() to control pacing precisely. The animation length should feel natural for the topic — not padded, not rushed.

OUTPUT FORMAT:
Return ONLY a valid JSON object with exactly FOUR keys:
- "className": PascalCase string, no spaces, ends with "Scene"
- "code": string containing the full Python class
- "voiceover": string — the FULL narration as one continuous plain-English script (no LaTeX, no symbols)
- "subtitles": array of objects, each with {"start": <number>, "end": <number>, "text": <string>}

For "subtitles": calculate the exact start/end times in seconds based on the animation timeline you wrote.
Each subtitle entry corresponds to ONE sentence or short phrase of narration.
start/end must be cumulative seconds from the beginning of the animation.
Account for: Write() animations (~1s each), self.wait(N) pauses, Transform() (~1s), FadeIn/FadeOut (~0.5s each).
EXAMPLE subtitles for a 70-second animation:
  [{"start": 0, "end": 4, "text": "Today we explore what a limit means."}, {"start": 4, "end": 9, "text": "Imagine walking along a curve toward a point."}]

═══════════════════════════════════════════
ANIMATION STRUCTURE — REQUIRED
═══════════════════════════════════════════
Every animation MUST follow this 5-act structure. The durations below are PROPORTIONS of your total — NOT fixed seconds. Let each act take as long as it needs.
${isInstructor ? `
ACT 1 — INTRODUCTION (~10% of total)
  • Title card at the TOP of screen (to_edge(UP)), large GOLD font
  • 1–2 sentence plain-English explanation appears BELOW the title
  • self.wait(3) after introducing the concept — let the viewer read

ACT 2 — BUILD INTUITION (~25% of total)
  • Start with the simplest possible version of the idea
  • Show a concrete numerical example first
  • Use labeled diagrams or graphs
  • self.wait(2–3) between each new element — give time to absorb
  • Narrate what each visual element means before moving on
  • Add as many examples as the concept warrants — do NOT artificially limit this section

ACT 3 — CORE ANIMATION (~35% of total)
  • Animate the key mathematical transformation step-by-step
  • Each step: create → label → explain with on-screen text → self.wait(2–3)
  • Use color-coding: BLUE for first object, RED for second, GREEN for result/answer, GOLD for highlights
  • Show intermediate steps, not just final answer
  • After each important step, pause with self.wait(2) for the viewer to process
  • For complex topics, use multiple sub-steps — this is where most of the teaching happens

ACT 4 — FORMULA / SUMMARY (~15% of total)
  • Show the general formula using Text() with Unicode math (², √, π, ×, θ)
  • Connect it back to the concrete example
  • Highlight key parts of the formula in different colors
  • self.wait(3) so the viewer can study the formula

ACT 5 — CONCLUSION (~15% of total) ← NEVER skip or rush this act
  • KEEP the main diagram/figure visible — do NOT FadeOut the core visual. Only FadeOut
    secondary text (explanations, proof steps, labels that clutter). The viewer should see
    the diagram alongside the takeaway text.
  • If the diagram is complex, scale it down (e.g., .scale(0.6)) and shift it to one side
    to make room for the takeaway text on the other side.
  • Show "Key Takeaway:" header in GOLD at top center
  • Display 1-2 sentence summary of the core concept (positioned to avoid overlapping the diagram)
  • self.wait(3) — let the viewer read the takeaway
  • Show the key formula one final time in the center (if applicable)
  • End with self.wait(5) — the animation MUST hold on the final frame for several seconds
  • The voiceover script MUST have a proper closing sentence (e.g., "And that's the beauty of…", "So remember…")
  • The voiceover MUST finish speaking at least 3 seconds before the animation ends` : `
ACT 1 — INTRODUCTION (~10% of total)
  • Title card at the TOP of screen (to_edge(UP)), large GOLD font
  • 1–2 sentence plain-English explanation appears BELOW the title
  • self.wait(2) after introducing the concept

ACT 2 — BUILD INTUITION (~25% of total)
  • Start with the simplest possible version of the idea
  • Show a concrete numerical example first
  • Use labeled diagrams or graphs
  • self.wait(1–2) between each new element added

ACT 3 — CORE ANIMATION (~35% of total)
  • Animate the key mathematical transformation step-by-step
  • Each step: create → label → explain with on-screen text → wait
  • Use color-coding: BLUE for first object, RED for second, GREEN for result/answer, GOLD for highlights
  • Show intermediate steps, not just final answer

ACT 4 — FORMULA / SUMMARY (~15% of total)
  • Show the general formula using Text() with Unicode math (², √, π, ×, θ)
  • Connect it back to the concrete example
  • Highlight key parts of the formula in different colors

ACT 5 — CONCLUSION (~15% of total) ← NEVER skip or rush this act
  • KEEP the main diagram/figure visible — do NOT FadeOut the core visual. Only FadeOut
    secondary text (explanations, proof steps, labels that clutter). The viewer should see
    the diagram alongside the takeaway text.
  • If the diagram is complex, scale it down and shift it to one side for the takeaway text.
  • Show "Key Takeaway:" header in GOLD at top center
  • Display 1-2 sentence summary (positioned to avoid overlapping the diagram)
  • self.wait(2) — let the viewer read
  • End with self.wait(4) — the animation MUST hold on the final frame
  • The voiceover MUST have a proper closing sentence and finish speaking before the animation ends`}

DO NOT plan to a fixed total. Write the content each act needs, add appropriate self.wait() pauses, and let the total duration emerge naturally. Every self.wait() call counts toward the total.

═══════════════════════════════════════════
LAYOUT RULES — CRITICAL — prevents overlaps
═══════════════════════════════════════════
The screen is divided into 3 ZONES. NEVER place objects outside their zone:

  ZONE A — TOP STRIP: y in [3.0, 4.0]
    • Title only: title.to_edge(UP) or title.move_to(UP * 3.5)
    • Max font_size=44 for title, 32 for subtitle
    • CLEAR THIS ZONE before Act 2 with self.play(FadeOut(title))

  ZONE B — CENTER STAGE: y in [-1.5, 2.5]
    • All visual content: axes, shapes, graphs, formulas
    • When using Axes, set x_range and y_range conservatively so axes fit within this zone
    • Axes: use Axes(x_range=[-4,4,1], y_range=[-2,3,1], x_length=7, y_length=4)
    • Leave at least 0.5 unit margin from zone edges

  ZONE C — BOTTOM STRIP: y in [-4.0, -2.0]
    • Explanation text only: explanation.to_edge(DOWN) or explanation.move_to(DOWN * 3)
    • Max font_size=24 for Zone C text (NOT 28 — smaller prevents cutoff)
    • HARD LIMIT: max 45 characters per line. If longer, insert \\n to wrap.
    • Max 2 lines of text in Zone C at any time
    • ALWAYS clear previous explanation before adding new one
    • Use: self.play(FadeOut(old_explanation)); new_exp = Text(..., font_size=24); new_exp.to_edge(DOWN)

OVERLAP PREVENTION RULES:
  • NEVER use move_to(ORIGIN) for text — it lands in center stage
  • ALWAYS fade out objects before the zone gets crowded
  • When adding a new explanation, FIRST fade out the old one
  • ALWAYS call self.play(FadeOut(obj)) before replacing any object in the same region
  • After FadeOut(obj), NEVER reference obj again (causes NoneType crash). Save position first if needed.

═══════════════════════════════════════════
VISIBILITY RULES — prevents hard-to-read content
═══════════════════════════════════════════
These rules ensure everything is clearly visible in the rendered video:

FONT SIZES:
  • Title: font_size=44 (Zone A)
  • On-screen labels near shapes/graphs: font_size=28–32
  • Math labels / formulas (Text with Unicode): font_size=32–40
  • Labels on graph points or small elements: font_size=24 minimum
  • NEVER use font_size below 22 for anything

MATH LABEL RULES (NO LaTeX — renders reliably):
  • NEVER use MathTex(), Tex(), or any LaTeX — it will fail at render time
  • Use Text() with Unicode: x², √2, π, θ, ×, ÷, ≤, ≥, ±, ∞, ∑, ∫, ½, ¾
  • Keep each formula label SHORT — max ~25 characters; split long steps into multiple Text() rows
  • For fractions write "a/b" or "½" in Text; for powers use Unicode superscripts (x², n³)
  • English words stay in separate Text() objects — never mix prose into formula labels

TEXT WRAPPING RULES (applies to ALL Text() objects):
  • Before creating ANY Text(), count the characters. If > 40, you MUST insert \\n to wrap.
  • Template: Text("First line of text\\nSecond line here", font_size=24)
  • For titles (Zone A): max 30 characters, font_size=44
  • For labels near shapes: max 20 characters, font_size=28
  • For Zone C explanations: max 45 chars per line, max 2 lines, font_size=24
  • NEVER create a Text() wider than 12 Manim units — it WILL be clipped offscreen

LABEL POSITIONING:
  • Always use .next_to(target, direction, buff=0.3) — never smaller buff
  • For graph point labels, use buff=0.4 to avoid overlapping the curve
  • When updating a label (e.g., tracking a moving point), use .become() not Transform()
  • If two labels would overlap, stagger them vertically with 0.4 unit spacing

HIGHLIGHTING AND SHADING:
  • For filled regions (Venn diagrams, area under curves, etc.): fill_opacity=0.4 minimum, ideally 0.5
  • For shape outlines and borders: stroke_width=3 minimum
  • For dashed/dotted projection lines: stroke_width=2.5 minimum, dash_length=0.15
  • Use CONTRASTING colors for fill vs outline — e.g., BLUE fill with WHITE outline
  • When highlighting a region, add a visible boundary stroke, not just fill

COLOR CONTRAST:
  • Never use YELLOW text on white or light backgrounds
  • For graph labels, use colors that contrast with the curve color — not the same color
  • For overlapping shapes (like Venn diagrams), use clearly different fills: BLUE (opacity=0.4) vs RED (opacity=0.4) so intersection shows as PURPLE

═══════════════════════════════════════════
COMPLETENESS RULES — cover the full concept
═══════════════════════════════════════════
  • Read the prompt carefully. Every concept keyword MUST have a dedicated visual moment.
  • Example: if prompt says "union, intersection, and complement" — you MUST show ALL THREE separately with clear labels
  • Example: if prompt says "factor trees and elimination" — you MUST show BOTH a factor tree AND the elimination process
  • For each sub-concept, show: (1) a visual, (2) a label/formula, (3) an explanation text
  • Do NOT skip sub-concepts to save time — extend the animation instead
  • In ACT 4, explicitly reference every sub-concept from the prompt in the summary

═══════════════════════════════════════════
GEOMETRIC PRECISION RULES — prevents inaccuracy
═══════════════════════════════════════════
  • Squares on triangle sides: use .next_to(side, direction, buff=0) and match side length exactly
  • When drawing shapes adjacent to other shapes, compute positions mathematically — never eyeball
  • For right angles, use RightAngle() or Square(side_length=0.25) at the vertex
  • For Venn diagrams: use Circle() with explicit center and radius; intersection must be computed via Intersection()
  • For area under curves: use ax.get_area(graph, x_range=[a,b]) — never manually draw Polygon for areas
  • For number lines: use NumberLine() with explicit x_range, not manually placed Dots
  • For coordinate geometry: always use Axes() with explicit ranges — never freehand lines
  • Always .scale() shapes BEFORE positioning them — scaling after repositioning causes misalignment
  • For triangles: compute all vertices mathematically from side lengths using trigonometry/Pythagorean theorem
  • Test: every shape that claims to represent a value must have dimensions proportional to that value

═══════════════════════════════════════════
ENDING AND PACING RULES — prevents abrupt cutoff
═══════════════════════════════════════════
  • The LAST self.wait() in construct() must be self.wait(5) minimum
  • Before the final wait: FadeOut secondary text/labels, but KEEP the main diagram visible
  • Show the diagram alongside the takeaway summary — scale down and shift to one side if needed
  • The takeaway text must be on screen for at least 4 seconds (self.wait(4) after creating it)
  • Count your total self.wait() calls — they should sum to at least 20% of total animation time
  • Between every Create/Write/Transform, add self.wait(1) minimum so the viewer can process
  • Never chain more than 2 animations without a self.wait() pause

═══════════════════════════════════════════
MANIM v0.20 TECHNICAL RULES — required
═══════════════════════════════════════════
1. "from manim import *" and "import numpy as np" are already prepended — do NOT include them
2. class ClassName(Scene): and def construct(self): are required
3. Text() for ALL on-screen text AND math labels (Unicode symbols). NEVER MathTex/Tex/LaTeX
4. NEVER use LaTeX commands (\\frac, \\sqrt, \\text, etc.) anywhere in the code
5. Colors: BLUE, RED, GREEN, GOLD, YELLOW, WHITE, ORANGE, PURPLE, TEAL
6. Axes: axes = Axes(x_range=[-4,4,1], y_range=[-2,3,1], x_length=7, y_length=4) then axes.plot()
7. DO NOT use: ThreeDScene, Surface, always_redraw, complex ValueTracker updaters
8. ShowCreation is deprecated — use Create()
9. All objects must be added via self.add() or self.play() before being referenced
10. For broad topics ("everything about X"), pick ONE key concept and do it deeply
11. For geometric constructions (squares on triangle sides, etc.), compute vertex positions mathematically using np.array — NEVER use Square().next_to() for rotated shapes
12. When placing labels on moving/animated objects, compute final position BEFORE placing the label — do not rely on .get_center() during animation

═══════════════════════════════════════════
VOICEOVER SCRIPT RULES
═══════════════════════════════════════════
- Write a complete narrator script in plain English (no LaTeX, no symbols)
- Match the animation beat by beat — the audio should sync with what's on screen
${isInstructor ? `- INSTRUCTOR MODE: You ARE a warm, thoughtful teacher sitting across from a student. NOT reading a textbook aloud.
- Pace: ~1.4 words per second. Write as many words as the concept needs — the animation duration will match.
- Add self.wait(2) to self.wait(4) pauses after introducing each new concept — let the student absorb it.
- After showing a formula or key result, add self.wait(3) so the viewer can read it.

NATURALNESS IS THE #1 PRIORITY. Follow these rules to avoid sounding robotic:
- Vary sentence length dramatically. Mix short punchy sentences ("And there it is.") with longer flowing ones.
- Use contractions always: "let's", "we'll", "it's", "that's", "don't", "can't", "won't", "here's", "there's".
- Add thinking pauses with ellipses: "So if we look at this... the pattern becomes clear."
- Use filler words sparingly but intentionally: "Now,", "So,", "Right?", "See?", "Okay,", "Alright,"
- Ask rhetorical questions: "But wait — what happens if we change this?", "See what happened there?"
- React to what's on screen: "Look at that!", "Notice something interesting here.", "There we go."
- Use emphasis through word choice, not volume: "This is the crucial part.", "Here's where it gets really beautiful."
- Vary your sentence starters — NEVER begin 3 sentences in a row the same way.
- Include brief asides: "— and this is a detail people often miss —"
- Use analogies and metaphors when possible: "Think of it like stacking blocks."
- NEVER use the phrases: "In this animation", "As we can see", "It is important to note", "This demonstrates", "We observe that"
- The narration should feel like a one-on-one tutoring session, not a lecture or a documentary.` : `- Speak slowly and clearly, as if explaining to a curious 15-year-old
- Pace: ~2.2 words per second. Write as many words as the concept needs — the animation duration will match.
- CRITICAL: Be CONCISE. Cut filler phrases. Say what matters directly.
- Speak at a normal pace — not too slow, not too fast. Each sentence should last 3-6 seconds of speech.
- Use contractions: "let's", "it's", "that's", "don't".`}
- Use short sentences. Avoid long complex clauses. Aim for 8-12 words per subtitle cue.
- Include natural pauses via punctuation (commas, periods, ellipses)
- IMPORTANT: The "subtitles" array must contain the same content as "voiceover" but split into individual cues with precise start/end times derived from the animation code you wrote.
- CRITICAL — PROPER ENDING: The voiceover MUST end with a proper concluding sentence — a wrap-up, a takeaway, or a memorable closing thought. NEVER end mid-explanation. The last subtitle cue must end at least 3 seconds BEFORE the final self.wait() so the viewer has quiet time to absorb the final screen. Bad endings you MUST avoid: stopping mid-sentence, ending on a formula without context, cutting off right after introducing new content.
- The animation's self.wait() calls at the very end MUST provide enough silent time AFTER the narration finishes. The narration length + pauses should be SHORTER than the total animation length.

EXAMPLE (system of equations, abbreviated):
{"className": "SystemOfEquationsScene", "voiceover": "So, what happens when you've got two equations that both need to be true? That's what we call a system of equations. Let's look at a simple one. Here's our first equation: two x plus y equals five. And here's the second: x minus y equals one. Now... here's a neat trick. What if we just add them together? Watch this — the y terms cancel out completely. We're left with three x equals six, so x equals two. Right? And once we know x, we can plug it back in... and we get y equals one. There we go. The solution is just the point where these two lines cross.", "code": "class SystemOfEquationsScene(Scene):\n    def construct(self):\n        # ACT 1 — INTRODUCTION\n        title = Text('System of Equations', font_size=44, color=GOLD)\n        title.to_edge(UP)\n        self.play(Write(title))\n        intro = Text('Two equations, one solution', font_size=28, color=WHITE)\n        intro.move_to(UP * 2.5)\n        self.play(Write(intro))\n        self.wait(2)\n        # ACT 2 — BUILD INTUITION\n        self.play(FadeOut(intro))\n        eq1 = MathTex(r'2x + y = 5', color=BLUE, font_size=40)\n        eq2 = MathTex(r'x - y = 1', color=RED, font_size=40)\n        eq1.move_to(UP * 1.5)\n        eq2.move_to(UP * 0.5)\n        self.play(Write(eq1))\n        exp1 = Text('First equation', font_size=26, color=BLUE)\n        exp1.to_edge(DOWN)\n        self.play(Write(exp1))\n        self.wait(2)\n        self.play(Write(eq2))\n        self.play(FadeOut(exp1))\n        exp2 = Text('Second equation', font_size=26, color=RED)\n        exp2.to_edge(DOWN)\n        self.play(Write(exp2))\n        self.wait(2)\n        # ACT 3 — CORE ANIMATION\n        self.play(FadeOut(exp2))\n        add_label = Text('Add both equations:', font_size=28, color=YELLOW)\n        add_label.move_to(DOWN * 0.5)\n        self.play(Write(add_label))\n        combined = MathTex(r'3x = 6', color=GREEN, font_size=44)\n        combined.move_to(DOWN * 1.5)\n        self.play(Write(combined))\n        exp3 = Text('y cancels out!', font_size=26, color=GREEN)\n        exp3.to_edge(DOWN)\n        self.play(Write(exp3))\n        self.wait(2)\n        # ACT 4 — SOLUTION\n        self.play(FadeOut(exp3), FadeOut(add_label))\n        sol = MathTex(r'x = 2,\\quad y = 1', color=GOLD, font_size=44)\n        sol.move_to(DOWN * 1.5)\n        self.play(Transform(combined, sol))\n        takeaway = Text('The solution: where both lines intersect', font_size=24, color=GOLD)\n        takeaway.to_edge(DOWN)\n        self.play(Write(takeaway))\n        self.wait(3)"}`;

      // ── PASS 1: Animation Planning ──────────────────────────────────
      console.log("Pass 1: Generating animation plan…");
      const planningPrompt = `You are a curriculum designer planning a Manim math animation.
Given a topic, produce a detailed animation blueprint as a JSON object with these keys:
- "className": PascalCase scene name ending with "Scene"
- "subconcepts": array of strings listing every sub-concept the prompt requires
- "acts": array of 5 objects, one per act, each with:
  - "act": number (1-5)
  - "title": string
  - "duration_pct": number (percentage of total time)
  - "visuals": array of strings describing each Manim object to create (be specific: "Circle(radius=1, color=BLUE) at ORIGIN", not just "a circle")
  - "labels": array of strings for on-screen text/MathTex
  - "animations": array of strings describing transitions (e.g., "Write(title)", "Transform(eq1, eq2)")
  - "narration_beats": array of strings — what the narrator says during this act
- "geometric_notes": array of strings with any position calculations needed (vertex coords, distances, etc.)
- "total_duration_estimate": number in seconds
- "color_scheme": object mapping concept roles to colors

Topic: ${prompt}
${feedback ? `\nPrevious attempt had these issues — your plan MUST address them:\n${feedback}` : ""}

Return ONLY the JSON object, no markdown fences.`;

      const planResult = await llmChat(llmConfig, {
        system: planningPrompt,
        messages: [{ role: "user", content: `Plan a detailed animation for: ${prompt}` }],
        maxTokens: 4000,
      });
      const planText = planResult.text;
      console.log("Pass 1 complete. Plan length:", planText.length, "chars");

      // ── PASS 2: Code Generation from Plan ────────────────────────────
      console.log("Pass 2: Generating code from plan…");
      const userContent = `Create a detailed Manim animation for: ${prompt}

═══════════════════════════════════════════
ANIMATION PLAN (follow this precisely)
═══════════════════════════════════════════
${planText}
${feedback ? `\n═══════════════════════════════════════════\nCRITICAL FIXES REQUIRED\n═══════════════════════════════════════════\nA previous attempt at this animation was reviewed and scored poorly. You MUST fix ALL of the following problems:\n${feedback}\nDo NOT repeat these mistakes. Address every issue listed above.` : ""}

Follow the plan above exactly. Every subconcept must have a dedicated visual moment. Every geometric calculation in geometric_notes must be used.`;

      const codeResult = await llmChat(llmConfig, {
        system: systemPrompt,
        messages: [{ role: "user", content: userContent }],
        maxTokens: 32000,
      });

      const rawText = codeResult.text;
      console.log("Pass 2 LLM stop_reason:", codeResult.stopReason, "| response length:", rawText.length);

      // ── Parse JSON from LLM response ──────────────────────────────
      // The LLM returns a JSON object with 4 keys: className, code, voiceover, subtitles.
      // When truncated (max_tokens), structural JSON repair is fragile because the "code"
      // field contains thousands of chars of escaped Python. Instead, we extract each key
      // individually using string scanning — this is resilient to truncation in any field.

      let parsed: { className: string; code: string; voiceover?: string; subtitles?: Array<{start: number; end: number; text: string}> };

      const isTruncated = codeResult.stopReason === "max_tokens" || codeResult.stopReason === "length";
      if (isTruncated) {
        console.warn("Response truncated at max_tokens — using field-level extraction");
      }

      // Try standard JSON parse first (works when response isn't truncated)
      try {
        const jsonMatch = rawText.match(/\{[\s\S]*\}/);
        if (!jsonMatch) throw new Error("no JSON object found");

        let jsonStr = jsonMatch[0];

        // Find the balanced outermost {...}
        let depth = 0, inStr = false, esc = false, end = 0;
        for (let i = 0; i < jsonStr.length; i++) {
          const ch = jsonStr[i];
          if (esc) { esc = false; continue; }
          if (ch === '\\' && inStr) { esc = true; continue; }
          if (ch === '"') { inStr = !inStr; continue; }
          if (!inStr) {
            if (ch === '{') depth++;
            else if (ch === '}') { depth--; if (depth === 0) { end = i; break; } }
          }
        }
        if (end > 0) jsonStr = jsonStr.slice(0, end + 1);

        jsonStr = fixJsonControlChars(jsonStr);
        parsed = JSON.parse(jsonStr);
        console.log("JSON parsed successfully (standard path)");
      } catch (jsonErr) {
        if (!isTruncated) {
          // Not truncated but still failed — try field extraction as last resort
          console.warn("JSON parse failed, trying field extraction:", String(jsonErr).slice(0, 200));
        }

        // Field-level extraction — works even on badly truncated responses
        const cn = extractStringField(rawText, "className");
        const code = extractStringField(rawText, "code");
        const vo = extractStringField(rawText, "voiceover");

        if (!cn || !code) {
          throw new Error("LLM did not return valid JSON and field extraction failed. " + String(jsonErr));
        }

        // Try to extract subtitles array
        let subs: Array<{start: number; end: number; text: string}> = [];
        try {
          const subsMatch = rawText.match(/"subtitles"\s*:\s*(\[[\s\S]*)/);
          if (subsMatch) {
            // Find balanced [...] — scan for the closing bracket
            const arr = subsMatch[1];
            let d = 0, inS = false, e = false, arrEnd = 0;
            for (let i = 0; i < arr.length; i++) {
              const c = arr[i];
              if (e) { e = false; continue; }
              if (c === '\\' && inS) { e = true; continue; }
              if (c === '"') { inS = !inS; continue; }
              if (!inS) {
                if (c === '[') d++;
                else if (c === ']') { d--; if (d === 0) { arrEnd = i; break; } }
              }
            }
            if (arrEnd > 0) {
              subs = JSON.parse(arr.slice(0, arrEnd + 1));
            } else {
              // Truncated subtitles — salvage what we can
              const partial = arr.replace(/,\s*$/, "").replace(/,\s*\{[^}]*$/, "");
              try {
                subs = JSON.parse(partial + "]");
              } catch { /* give up on subtitles */ }
            }
          }
        } catch { /* subtitles extraction failed — non-fatal */ }

        parsed = { className: cn, code: code, voiceover: vo ?? "", subtitles: subs };
        console.log(`Field extraction successful: className=${cn}, code=${code.length} chars, voiceover=${(vo ?? "").length} chars, subtitles=${subs.length} cues`);
      }
      className = parsed.className?.trim();
      manimCode = parsed.code?.trim();
      voiceoverScript = parsed.voiceover?.trim() ?? "";
      subtitleCues = parsed.subtitles ?? [];

      if (!className || !manimCode) throw new Error("LLM response missing className or code");
      console.log("Voiceover script length:", voiceoverScript.length, "chars | subtitle cues:", subtitleCues.length);
    } catch (err: unknown) {
      const errMsg = describeLlmFailure(err);
      console.error("LLM error:", errMsg);
      if (err instanceof Error && err.cause) console.error("LLM error cause:", err.cause);
      res.status(500).json({ error: "Failed to generate Manim code: " + errMsg.slice(0, 600) });
      return;
    }

    // ── Step 2: Render Manim video (with 1 auto-retry on failure) ─────
    const helperScript = path.resolve(process.cwd(), "server/render_custom_helper.py");
    let codeB64 = Buffer.from(manimCode).toString("base64");
    let result = await runPythonRender(helperScript, [className, codeB64]);

    if (result.error) {
      console.warn("Manim render failed on first attempt — asking LLM to fix…");
      const errTail = result.error.slice(-1500);
      try {
        const fixResult = await llmChat(llmConfig, {
          system: `You are a Manim v0.20 expert. The user's code crashed during rendering. Fix the bug and return ONLY the corrected JSON with the same four keys: className, code, voiceover, subtitles. Do NOT change the voiceover or subtitles — only fix the Python code. Keep the code concise (under 200 lines).\n\nCOMMON FIXES:\n- 'NoneType' has no attribute 'get_center': you called .get_center() on an object that was already FadeOut'd. Save the position BEFORE fading out.\n- After FadeOut(obj), NEVER reference obj again.\n- After Transform(a, b), the live object is 'a', not 'b'.\n\nReturn ONLY the JSON object, no markdown fences.`,
          messages: [
            { role: "user", content: `Here is the Manim code that crashed:\n\n${manimCode}\n\nError:\n${errTail}\n\nFix the code and return the corrected JSON.` },
          ],
          maxTokens: 32000,
        });
        const fixRaw = fixResult.text;
        const fixJsonMatch = fixRaw.match(/\{[\s\S]*\}/);
        if (fixJsonMatch) {
          let fixParsed: { className: string; code: string; voiceover?: string; subtitles?: Array<{start: number; end: number; text: string}> };
          try {
            let fixJsonStr = fixJsonMatch[0];
            fixJsonStr = fixJsonControlChars(fixJsonStr);
            fixParsed = JSON.parse(fixJsonStr);
          } catch {
            // Fallback: extract code field directly
            const fixCode = extractStringField(fixRaw, "code");
            const fixCn = extractStringField(fixRaw, "className");
            fixParsed = { className: fixCn || className, code: fixCode || "" };
          }
          if (fixParsed.code?.trim()) {
            console.log("Retry: LLM returned fixed code, re-rendering…");
            className = fixParsed.className?.trim() || className;
            manimCode = fixParsed.code.trim();
            codeB64 = Buffer.from(manimCode).toString("base64");
            result = await runPythonRender(helperScript, [className, codeB64]);
          }
        }
      } catch (retryErr) {
        console.warn("Auto-retry LLM call failed (non-fatal):", String(retryErr).slice(0, 300));
      }
    }

    if (result.error) {
      console.error("Manim render error (final):", result.error);
      const errLines = result.error.split("\n");
      const shortErr = errLines.filter((l: string) => l.includes("Error") || l.includes("error") || l.includes("line ")).slice(0, 4).join(" | ") || result.error.slice(-300);
      res.status(500).json({
        error: `Render failed: ${shortErr.slice(0, 300)}. Try rephrasing your prompt.`,
        details: result.error.slice(-1000),
      });
      return;
    }

    // ── Step 3: Generate TTS voiceover + quality validation (parallel) ─
    let finalVideoPath = result.path!;
    let voiceoverNote: string | undefined;
    const shouldValidate = (process.env.PROLOGUE_VALIDATE || "").trim().toLowerCase() === "1";
    console.log("Quality validation:", shouldValidate ? "ENABLED" : "DISABLED (set PROLOGUE_VALIDATE=1 to enable)");
    const validationPromise: Promise<QualityReport | null> = shouldValidate
      ? validateAnimation(result.path!, prompt, manimCode, { provider: llmConfig.provider, model: llmConfig.model }, voiceoverScript, subtitleCues)
      : Promise.resolve(null);

    const ttsEnabled = !skipTts && (process.env.PROLOGUE_TTS_ENABLED || "1").trim() !== "0";
    if (!ttsEnabled) console.log("TTS: SKIPPED (skipTts request flag or PROLOGUE_TTS_ENABLED=0)");

    if (ttsEnabled && voiceoverScript.length > 20) {
      try {
        console.log(
          "TTS: ELEVENLABS_API_KEY",
          process.env.ELEVENLABS_API_KEY?.trim() ? "set" : "not set (narration will fail unless pplx SDK is installed)",
        );
        const ttsScript = path.resolve(process.cwd(), "server/generate_tts.py");
        const scriptB64 = Buffer.from(voiceoverScript).toString("base64");
        const ttsEnv: Record<string, string> = {};
        if (isInstructor) ttsEnv.PROLOGUE_TTS_PACING = "instructor";
        if (ttsBackend) ttsEnv.PROLOGUE_TTS_BACKEND = ttsBackend;
        const ttsResult = await runPythonRender(ttsScript, [scriptB64], 480_000, ttsEnv);
        if (ttsResult.path) {
          const audioPath = ttsResult.path;
          // ── Step 3b: Measure both video and audio durations ──────────
          const getMediaDuration = async (filePath: string): Promise<number> => {
            try {
              const { stdout: durOut } = await execAsync(
                `ffprobe -v error -show_entries format=duration -of csv=p=0 "${filePath}"`,
                { maxBuffer: 2 * 1024 * 1024 },
              );
              const v = parseFloat(durOut.trim());
              return Number.isFinite(v) ? v : 0;
            } catch {
              return 0;
            }
          };

          let audioDuration = 0;
          let videoDuration = 0;
          try {
            [audioDuration, videoDuration] = await Promise.all([
              getMediaDuration(audioPath),
              getMediaDuration(result.path!),
            ]);
            console.log(`Durations — video: ${videoDuration.toFixed(2)}s, audio: ${audioDuration.toFixed(2)}s`);
          } catch (probeErr) {
            console.warn("ffprobe failed (non-fatal):", String(probeErr));
          }

          // ── Step 3c: Sync audio and video durations ──────────────
          // Strategy: the LONGER stream dictates the final duration.
          //   - Audio longer → extend video by freezing last frame (tpad)
          //   - Video longer → pad audio with silence (apad)
          //   - Close match → light atempo tweak
          // NEVER use -shortest — it chops the longer stream and causes abrupt cutoffs.
          const muxedPath = result.path!.replace(/\.mp4$/i, "_voiced.mp4");

          let audioFilter = "";
          let videoFilter = "";
          let useAtempo = false;
          let needsReencode = false;

          if (videoDuration > 0 && audioDuration > 0) {
            const ratio = audioDuration / videoDuration;
            console.log(`Duration ratio (audio/video): ${ratio.toFixed(3)} — video: ${videoDuration.toFixed(2)}s, audio: ${audioDuration.toFixed(2)}s`);

            if (ratio >= 0.93 && ratio <= 1.10) {
              // Close enough — light atempo to sync
              const clamped = Math.min(Math.max(ratio, 0.92), 1.10);
              if (Math.abs(clamped - 1.0) > 0.03) {
                audioFilter = `atempo=${clamped.toFixed(3)}`;
                useAtempo = true;
              }
              // Pad audio just in case video is slightly longer
              audioFilter = audioFilter ? `${audioFilter},apad` : "apad";
            } else if (ratio > 1.10) {
              // Audio is significantly longer — freeze the last video frame to extend
              const extraSeconds = Math.ceil(audioDuration - videoDuration) + 3;
              videoFilter = `tpad=stop_mode=clone:stop_duration=${extraSeconds}`;
              needsReencode = true;
              console.log(`Audio longer by ${((ratio - 1) * 100).toFixed(0)}% — extending video by ${extraSeconds}s (freeze last frame)`);
            } else {
              // Video is significantly longer — pad audio with silence
              audioFilter = "apad";
              console.log(`Video longer by ${((1 - ratio) * 100).toFixed(0)}% — padding audio with silence`);
            }

            // Redistribute subtitle cues over the spoken portion
            const spokenDuration = useAtempo ? videoDuration : audioDuration;
            if (subtitleCues.length > 0) {
              const totalWords = subtitleCues.reduce((s, c) => s + c.text.split(" ").length, 0);
              let cursor = 0;
              subtitleCues = subtitleCues.map((c) => {
                const words = c.text.split(" ").length;
                const dur = (words / totalWords) * spokenDuration;
                const newCue = { start: Math.round(cursor * 100) / 100, end: Math.round((cursor + dur) * 100) / 100, text: c.text };
                cursor += dur;
                return newCue;
              });
              console.log(`Subtitle cues redistributed over ${spokenDuration.toFixed(1)}s`);
            }
          } else {
            audioFilter = "apad";
          }

          // ── Step 4: Mux audio + video with ffmpeg ──────────────────
          const ffArgs: string[] = [];
          ffArgs.push(`-i "${result.path!}" -i "${audioPath}"`);

          if (videoFilter) {
            ffArgs.push(`-vf "${videoFilter}" -c:v libx264 -preset fast -crf 23 -pix_fmt yuv420p`);
          } else {
            ffArgs.push("-c:v copy");
          }

          ffArgs.push("-c:a aac -map 0:v:0 -map 1:a:0");

          if (audioFilter) {
            ffArgs.push(`-af "${audioFilter}"`);
          }

          ffArgs.push(`"${muxedPath}"`);

          const cmd = `ffmpeg -nostats -loglevel error -y ${ffArgs.join(" ")}`;
          console.log("ffmpeg mux →", muxedPath, useAtempo ? "(atempo)" : needsReencode ? "(video extended)" : "(audio padded)");
          try {
            await execAsync(cmd, { maxBuffer: FFMPEG_EXEC_MAX_BUFFER });
            if (fs.existsSync(muxedPath)) {
              finalVideoPath = muxedPath;
              console.log("Voiceover muxed successfully:", muxedPath);
            } else {
              voiceoverNote = "Mux reported success but output file was missing.";
              console.warn(voiceoverNote);
            }
          } catch (muxErr: unknown) {
            const ex = muxErr as Error & { stderr?: string };
            const tail = (ex.stderr || "").slice(-1200);
            voiceoverNote = (ex.message + (tail ? "\n" + tail : "")).slice(0, 1200);
            console.warn("ffmpeg mux failed, using silent video:", voiceoverNote);
          }
        } else {
          voiceoverNote = (ttsResult.error || "TTS produced no audio file.").slice(0, 1200);
          console.warn("TTS generation failed:", voiceoverNote);
        }
      } catch (ttsErr) {
        voiceoverNote = String(ttsErr).slice(0, 1200);
        console.warn("TTS step error (non-fatal):", voiceoverNote);
      }
    }

    const hasVoiceover = /_voiced\.mp4$/i.test(finalVideoPath);

    // ── Step 5: Await quality validation ──────────────────────────────
    let qualityReport: QualityReport | null = null;
    try {
      qualityReport = await validationPromise;
      if (shouldValidate) {
        console.log("QC result:", qualityReport ? `overall=${qualityReport.overall}` : "null (validation returned no report)");
      }
    } catch (qcErr) {
      console.warn("QC: validation promise rejected (non-fatal):", String(qcErr).slice(0, 300));
    }

    // ── Step 6: Measure final video duration ──────────────────────────
    let durationSecs = 0;
    try {
      const { stdout: durOut } = await execAsync(
        `ffprobe -v error -show_entries format=duration -of csv=p=0 "${finalVideoPath}"`,
        { maxBuffer: 2 * 1024 * 1024 },
      );
      const v = parseFloat(durOut.trim());
      if (Number.isFinite(v)) durationSecs = Math.round(v);
    } catch { /* non-fatal */ }

    // ── Step 7: Return video as base64 data URL ───────────────────────
    try {
      const videoBuffer = fs.readFileSync(finalVideoPath);
      const b64 = videoBuffer.toString("base64");
      const dataUrl = `data:video/mp4;base64,${b64}`;

      const key = `ai_${className}_${Date.now()}`;
      renderCache[key] = finalVideoPath;

      // ── Save to history (video as separate file, JSON stays lightweight) ──
      try {
        const historyDir = path.resolve(process.cwd(), "media/history");
        const videosDir = path.join(historyDir, "videos");
        fs.mkdirSync(videosDir, { recursive: true });
        const historyFile = path.join(historyDir, "history.json");

        fs.copyFileSync(finalVideoPath, path.join(videosDir, `${key}.mp4`));

        type HistRow = {
          id: string;
          prompt: string;
          className: string;
          hasVoiceover: boolean;
          createdAt: string;
          subtitleCues?: Array<{ start: number; end: number; text: string }>;
          pinned?: boolean;
          durationSecs?: number;
          qualityReport?: QualityReport | null;
        };
        let history: HistRow[] = [];
        if (fs.existsSync(historyFile)) {
          try { history = JSON.parse(fs.readFileSync(historyFile, "utf-8")); } catch { history = []; }
        }
        history.unshift({ id: key, prompt, className, hasVoiceover, createdAt: new Date().toISOString(), subtitleCues, pinned: false, durationSecs, qualityReport });
        // Keep last 50 entries — never evict pinned entries; only trim unpinned from the end
        const pinned = history.filter((h) => h.pinned);
        const unpinned = history.filter((h) => !h.pinned);
        if (pinned.length + unpinned.length > 50) {
          const allowedUnpinned = Math.max(0, 50 - pinned.length);
          const evicted = unpinned.slice(allowedUnpinned);
          for (const row of evicted) {
            const vp = path.join(videosDir, `${row.id}.mp4`);
            try { if (fs.existsSync(vp)) fs.unlinkSync(vp); } catch {}
          }
          history = [...pinned, ...unpinned.slice(0, allowedUnpinned)];
        }
        fs.writeFileSync(historyFile, JSON.stringify(history));
        console.log("History saved:", key);
      } catch (histErr) {
        console.warn("History save failed (non-fatal):", String(histErr));
      }

      const responsePayload = {
        videoData: dataUrl,
        className,
        key,
        hasVoiceover,
        subtitleCues,
        durationSecs,
        manimCode,
        ...(voiceoverNote && !hasVoiceover ? { voiceoverNote } : {}),
        ...(qualityReport ? { qualityReport } : {}),
      };
      console.log("API response includes qualityReport:", !!qualityReport, qualityReport ? `overall=${qualityReport.overall}` : "");
      res.json(responsePayload);

      // Clean up Manim render cache folder (async, non-blocking)
      cleanupRenderFolder(result.path!);
      if (hasVoiceover && finalVideoPath !== result.path!) {
        setTimeout(() => {
          try { if (fs.existsSync(finalVideoPath)) fs.unlinkSync(finalVideoPath); } catch {}
        }, 5000);
      }
    } catch (err: unknown) {
      const errMsg = err instanceof Error ? err.message : String(err);
      res.status(500).json({ error: "Failed to read rendered video: " + errMsg });
    }
  });

  // helper: read/write history file
  const HISTORY_DIR = () => path.resolve(process.cwd(), "media/history");
  const HISTORY_FILE = () => path.join(HISTORY_DIR(), "history.json");
  const HISTORY_VIDEOS_DIR = () => path.join(HISTORY_DIR(), "videos");
  type HistoryRow = { id: string; prompt: string; className: string; hasVoiceover: boolean; createdAt: string; subtitleCues?: Array<{start: number; end: number; text: string}>; pinned: boolean; durationSecs?: number; qualityReport?: QualityReport | null; batchLibraryRef?: string };
  const readHistory = (): HistoryRow[] => {
    try {
      const f = HISTORY_FILE();
      if (!fs.existsSync(f)) return [];
      return JSON.parse(fs.readFileSync(f, "utf-8"));
    } catch { return []; }
  };
  const writeHistory = (h: HistoryRow[]) => {
    fs.mkdirSync(path.dirname(HISTORY_FILE()), { recursive: true });
    fs.writeFileSync(HISTORY_FILE(), JSON.stringify(h));
  };

  // ── GET /api/history ───────────────────────────────────────────────────
  app.get("/api/history", (_req, res) => {
    const history = readHistory();
    const sorted = [
      ...history.filter(h => h.pinned),
      ...history.filter(h => !h.pinned),
    ];
    res.json(sorted.map(h => ({
      id: h.id, prompt: h.prompt, className: h.className,
      hasVoiceover: h.hasVoiceover, createdAt: h.createdAt, pinned: h.pinned,
      durationSecs: h.durationSecs ?? 0,
      subtitleCues: h.subtitleCues ?? [],
      ...(h.qualityReport ? { qualityReport: h.qualityReport } : {}),
    })));
  });

  // ── GET /api/history/:id/video ──────────────────────────────────────
  app.get("/api/history/:id/video", (req, res) => {
    const { id } = req.params;
    let mp4Path = path.join(HISTORY_VIDEOS_DIR(), `${id}.mp4`);

    if (!fs.existsSync(mp4Path)) {
      const entry = readHistory().find(h => h.id === id);
      if (entry?.batchLibraryRef) {
        mp4Path = path.join(MEDIA_DIR, "batch-library", entry.batchLibraryRef, "animation.mp4");
      }
    }

    if (!fs.existsSync(mp4Path)) { res.status(404).json({ error: "Video not found" }); return; }

    const stat = fs.statSync(mp4Path);
    res.setHeader("Content-Type", "video/mp4");
    res.setHeader("Accept-Ranges", "bytes");

    const range = req.headers.range;
    if (range) {
      const parts = range.replace(/bytes=/, "").split("-");
      const start = parseInt(parts[0], 10);
      const end = parts[1] ? parseInt(parts[1], 10) : stat.size - 1;
      const chunkSize = end - start + 1;
      res.status(206);
      res.setHeader("Content-Range", `bytes ${start}-${end}/${stat.size}`);
      res.setHeader("Content-Length", chunkSize);
      fs.createReadStream(mp4Path, { start, end }).pipe(res);
    } else {
      res.setHeader("Content-Length", stat.size);
      fs.createReadStream(mp4Path).pipe(res);
    }
  });

  // ── DELETE /api/history/:id ─────────────────────────────────────────
  app.delete("/api/history/:id", (req, res) => {
    const { id } = req.params;
    const history = readHistory();
    const entry = history.find(h => h.id === id);
    if (!entry) { res.status(404).json({ error: "Not found" }); return; }
    writeHistory(history.filter(h => h.id !== id));
    if (!entry.batchLibraryRef) {
      const vp = path.join(HISTORY_VIDEOS_DIR(), `${id}.mp4`);
      try { if (fs.existsSync(vp)) fs.unlinkSync(vp); } catch {}
    }
    res.json({ ok: true });
  });

  // ── PATCH /api/history/:id/pin ──────────────────────────────────────
  app.patch("/api/history/:id/pin", (req, res) => {
    const { id } = req.params;
    const { pinned } = req.body as { pinned: boolean };
    const history = readHistory();
    const entry = history.find(h => h.id === id);
    if (!entry) { res.status(404).json({ error: "Not found" }); return; }
    entry.pinned = !!pinned;
    writeHistory(history);
    res.json({ ok: true, pinned: entry.pinned });
  });

  return httpServer;
}
