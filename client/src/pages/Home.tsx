import { useState, useEffect, useRef } from "react";

import { useMutation } from "@tanstack/react-query";
import { apiRequest } from "@/lib/queryClient";
import { useToast } from "@/hooks/use-toast";
import {
  Play,
  Code2,
  Loader2,
  Download,
  RefreshCcw,
  CheckCircle2,
  Sparkles,
  Search,
  Volume2,
  History,
  Clock,
  BookMarked,
  Trash2,
  Pin,
  PinOff,
  StopCircle,
  ChevronDown,
  AlertTriangle,
  XCircle,
  Shield,
} from "lucide-react";
import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";

// ──────────────────────────────────────────────────
// Types
// ──────────────────────────────────────────────────
interface SubtitleCue {
  start: number; // seconds
  end: number;
  text: string;
}

interface QualityCheck {
  name: string;
  status: "pass" | "warn" | "fail";
  score: number;
  maxPoints: number;
  deductions: string[];
  note: string;
}

interface QualityReport {
  overall: "pass" | "warn" | "fail";
  score: number;
  checks: QualityCheck[];
}

interface HistoryEntry {
  id: string;
  prompt: string;
  className: string;
  hasVoiceover: boolean;
  createdAt: string;
  pinned: boolean;
  durationSecs?: number;
  subtitleCues?: SubtitleCue[];
  qualityReport?: QualityReport;
}

// ──────────────────────────────────────────────────
// Logo
// ──────────────────────────────────────────────────
function Logo() {
  return (
    <div className="flex items-center gap-2.5">
      <div className="w-7 h-7 rounded-md flex items-center justify-center" style={{ background: "var(--color-terracotta)" }}>
        <BookMarked size={15} color="#FAFAF7" />
      </div>
      <span style={{ fontFamily: "'DM Serif Display', serif", fontSize: "1.2rem", color: "var(--color-parchment)", letterSpacing: "-0.01em" }}>
        Prologue
      </span>
    </div>
  );
}

// ──────────────────────────────────────────────────
// Video Player with subtitle overlay
// ──────────────────────────────────────────────────
function VideoPlayer({
  videoUrl,
  title,
  hasVoiceover,
  subtitleCues,
}: {
  videoUrl: string;
  title: string;
  hasVoiceover?: boolean;
  subtitleCues?: SubtitleCue[];
}) {
  const videoRef = useRef<HTMLVideoElement>(null);
  const [currentTime, setCurrentTime] = useState(0);
  const [captionsOn, setCaptionsOn] = useState(false);

  // Reset on video change
  useEffect(() => {
    setCurrentTime(0);
    setCaptionsOn(false);
  }, [videoUrl]);

  const cues = subtitleCues ?? [];
  const activeCue = cues.find(c => currentTime >= c.start && currentTime < c.end);

  return (
    <div className="fade-in rounded-xl overflow-hidden" style={{ border: "1px solid var(--color-surface-2)", background: "#000" }}>
      <div className="video-wrapper" style={{ position: "relative", background: "#000" }}>
        <video
          ref={videoRef}
          key={videoUrl}
          controls
          autoPlay
          className="w-full"
          style={{ maxHeight: "480px", width: "100%", display: "block", objectFit: "contain" }}
          data-testid="video-player"
          onTimeUpdate={() => setCurrentTime(videoRef.current?.currentTime ?? 0)}
        >
          <source src={videoUrl} type="video/mp4" />
        </video>

        {/* Subtitle overlay — only shown when captions are enabled and cue is active */}
        {captionsOn && activeCue && (
          <div className="subtitle-overlay" key={activeCue.text}>
            <span className="subtitle-text">{activeCue.text}</span>
          </div>
        )}
      </div>

      {/* Footer bar */}
      <div
        className="px-4 py-3 flex items-center justify-between gap-3 flex-wrap"
        style={{ background: "var(--color-surface-1)", borderTop: "1px solid var(--color-surface-2)" }}
      >
        <div className="flex items-center gap-3 flex-wrap">
          <div className="flex items-center gap-1.5">
            <CheckCircle2 size={13} style={{ color: "#7aaa5a" }} />
            <span className="text-xs" style={{ color: "var(--color-muted-1)" }}>Manim Community</span>
          </div>
          {/* CC toggle — shown whenever there are subtitle cues, regardless of voiceover flag */}
          {(hasVoiceover || (subtitleCues && subtitleCues.length > 0)) && (
            <>
              {hasVoiceover && (
                <div
                  className="flex items-center gap-1 text-xs px-2 py-0.5 rounded-full"
                  style={{ background: "rgba(204,120,92,0.12)", border: "1px solid rgba(204,120,92,0.35)", color: "var(--color-sand)" }}
                >
                  <Volume2 size={10} /> Narrated
                </div>
              )}
              <button
                onClick={() => setCaptionsOn(v => !v)}
                className="flex items-center gap-1 text-xs px-2 py-0.5 rounded-full transition-colors"
                style={{
                  background: captionsOn ? "rgba(204,120,92,0.18)" : "transparent",
                  border: captionsOn ? "1px solid rgba(204,120,92,0.5)" : "1px solid var(--color-surface-2)",
                  color: captionsOn ? "var(--color-terracotta)" : "var(--color-muted-1)",
                }}
                title={captionsOn ? "Hide captions" : "Show captions"}
                data-testid="toggle-captions"
              >
                CC
              </button>
            </>
          )}
        </div>
        <a
          href={videoUrl}
          download={`${title}.mp4`}
          className="inline-flex items-center gap-1.5 text-xs font-medium px-3 py-1.5 rounded-lg transition-colors"
          style={{ color: "var(--color-parchment)", border: "1px solid var(--color-surface-2)" }}
          data-testid="download-btn"
        >
          <Download size={12} /> Download MP4
        </a>
      </div>
    </div>
  );
}

// ──────────────────────────────────────────────────
// Quality Check Panel
// ──────────────────────────────────────────────────
function ScoreRing({ score, size = 44 }: { score: number; size?: number }) {
  const r = (size - 6) / 2;
  const c = 2 * Math.PI * r;
  const pct = Math.max(0, Math.min(100, score)) / 100;
  const color = score >= 75 ? "#7aaa5a" : score >= 50 ? "#d4a843" : "#d45050";
  return (
    <svg width={size} height={size} style={{ flexShrink: 0 }}>
      <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke="var(--color-surface-2)" strokeWidth={3} />
      <circle
        cx={size / 2} cy={size / 2} r={r} fill="none" stroke={color} strokeWidth={3}
        strokeDasharray={`${pct * c} ${c}`}
        strokeLinecap="round"
        transform={`rotate(-90 ${size / 2} ${size / 2})`}
        style={{ transition: "stroke-dasharray 0.6s ease" }}
      />
      <text x="50%" y="50%" textAnchor="middle" dominantBaseline="central"
        style={{ fontSize: size > 36 ? 13 : 10, fontWeight: 700, fill: color }}
      >{score}</text>
    </svg>
  );
}

function ScoreBar({ score, max }: { score: number; max: number }) {
  const pct = max > 0 ? Math.max(0, Math.min(100, (score / max) * 100)) : 0;
  const color = pct >= 80 ? "#7aaa5a" : pct >= 50 ? "#d4a843" : "#d45050";
  return (
    <div style={{ height: 4, borderRadius: 2, background: "var(--color-surface-2)", flex: 1 }}>
      <div style={{ height: "100%", borderRadius: 2, width: `${pct}%`, background: color, transition: "width 0.4s ease" }} />
    </div>
  );
}

function QualityPanel({ report }: { report: QualityReport }) {
  const [expanded, setExpanded] = useState(report.overall !== "pass");
  const [expandedCheck, setExpandedCheck] = useState<string | null>(null);

  const statusIcon = (s: "pass" | "warn" | "fail", sz = 13) => {
    if (s === "pass") return <CheckCircle2 size={sz} style={{ color: "#7aaa5a" }} />;
    if (s === "warn") return <AlertTriangle size={sz} style={{ color: "#d4a843" }} />;
    return <XCircle size={sz} style={{ color: "#d45050" }} />;
  };

  const score = typeof report.score === "number" ? report.score : 0;
  const overallColor = score >= 75 ? "#7aaa5a" : score >= 50 ? "#d4a843" : "#d45050";
  const overallLabel = score >= 75 ? "Good" : score >= 50 ? "Needs improvement" : "Poor quality";

  return (
    <div
      className="rounded-xl overflow-hidden"
      style={{
        border: `1px solid ${score < 50 ? "rgba(212,80,80,0.4)" : score < 75 ? "rgba(212,168,67,0.3)" : "var(--color-surface-2)"}`,
        background: score < 50 ? "rgba(212,80,80,0.04)" : "var(--color-surface-1)",
      }}
    >
      <button
        onClick={() => setExpanded(v => !v)}
        className="w-full flex items-center justify-between px-4 py-2.5 transition-colors"
      >
        <div className="flex items-center gap-3">
          <ScoreRing score={score} size={36} />
          <div>
            <div className="flex items-center gap-1.5">
              <Shield size={12} style={{ color: overallColor }} />
              <span className="text-xs font-semibold" style={{ color: overallColor }}>Quality Score: {score}/100</span>
            </div>
            <span className="text-xs" style={{ color: "var(--color-muted-1)" }}>{overallLabel}</span>
          </div>
        </div>
        <ChevronDown
          size={13}
          style={{
            color: "var(--color-muted-1)",
            transform: expanded ? "rotate(180deg)" : "rotate(0deg)",
            transition: "transform 0.2s",
          }}
        />
      </button>

      {expanded && (
        <div className="px-4 pb-3 space-y-2" style={{ borderTop: "1px solid var(--color-surface-2)" }}>
          {report.checks.map((check) => {
            const hasDeductions = check.deductions && check.deductions.length > 0;
            const isOpen = expandedCheck === check.name;
            return (
              <div key={check.name} className="pt-2">
                <button
                  onClick={() => hasDeductions ? setExpandedCheck(isOpen ? null : check.name) : undefined}
                  className="w-full text-left"
                  style={{ cursor: hasDeductions ? "pointer" : "default" }}
                >
                  <div className="flex items-center gap-2">
                    <div className="flex-shrink-0">{statusIcon(check.status, 12)}</div>
                    <span className="text-xs font-medium flex-1" style={{ color: "var(--color-muted-3)" }}>{check.name}</span>
                    <span className="text-xs font-semibold" style={{
                      color: check.score / check.maxPoints >= 0.8 ? "#7aaa5a" : check.score / check.maxPoints >= 0.5 ? "#d4a843" : "#d45050",
                    }}>{check.score}/{check.maxPoints}</span>
                    {hasDeductions && (
                      <ChevronDown size={11} style={{
                        color: "var(--color-muted-1)",
                        transform: isOpen ? "rotate(180deg)" : "rotate(0deg)",
                        transition: "transform 0.15s",
                      }} />
                    )}
                  </div>
                  <div className="flex items-center gap-2 mt-1">
                    <div style={{ width: 12, flexShrink: 0 }} />
                    <ScoreBar score={check.score} max={check.maxPoints} />
                  </div>
                </button>

                {check.note && (
                  <p className="text-xs mt-1 ml-5" style={{ color: "var(--color-muted-1)" }}>{check.note}</p>
                )}

                {isOpen && hasDeductions && (
                  <div className="mt-1.5 ml-5 space-y-1">
                    {check.deductions.map((d, i) => (
                      <div key={i} className="flex items-start gap-1.5">
                        <span className="text-xs mt-px" style={{ color: "#d45050" }}>−</span>
                        <span className="text-xs" style={{ color: "var(--color-muted-2)" }}>{d}</span>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}

// ──────────────────────────────────────────────────
// Custom Code Editor
// ──────────────────────────────────────────────────
const STARTER_CODE = `class MyScene(Scene):
    def construct(self):
        circle = Circle(color=BLUE, fill_opacity=0.5)
        label = Text("Hello, Math!", font_size=36)
        label.next_to(circle, DOWN, buff=0.5)
        self.play(Create(circle))
        self.play(Write(label))
        self.wait(2)`;

function CustomEditor({ onVideoReady }: { onVideoReady: (url: string) => void }) {
  const [code, setCode] = useState(STARTER_CODE);
  const [className, setClassName] = useState("MyScene");
  const { toast } = useToast();

  const renderMutation = useMutation({
    mutationFn: async () => {
      const res = await apiRequest("POST", "/api/render-custom", { code, className });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    onSuccess: (data) => {
      if (data.error) {
        toast({ title: "Render Error", description: data.error.slice(0, 500), variant: "destructive" });
      } else {
        onVideoReady(data.videoUrl);
        toast({ title: "Animation ready!" });
      }
    },
    onError: (err: Error) => {
      toast({ title: "Render failed", description: err.message, variant: "destructive" });
    },
  });

  return (
    <div className="space-y-3">
      <div className="rounded-xl overflow-hidden" style={{ border: "1px solid var(--color-surface-2)" }}>
        <div
          className="flex items-center justify-between px-4 py-2.5"
          style={{ background: "var(--color-surface-2)", borderBottom: "1px solid var(--color-surface-2)" }}
        >
          <div className="flex items-center gap-2">
            <Code2 size={13} style={{ color: "var(--color-sand)" }} />
            <span className="text-xs font-medium" style={{ color: "var(--color-muted-2)" }}>Manim Scene</span>
          </div>
          <div className="flex items-center gap-2">
            <label className="text-xs" style={{ color: "var(--color-muted-1)" }}>Class:</label>
            <input
              value={className}
              onChange={(e) => setClassName(e.target.value)}
              className="code-editor text-xs px-2 py-1 rounded"
              style={{ background: "var(--color-surface-1)", border: "1px solid var(--color-surface-2)", color: "var(--color-muted-3)", width: "130px" }}
              data-testid="input-classname"
            />
          </div>
        </div>
        <textarea
          value={code}
          onChange={(e) => setCode(e.target.value)}
          className="code-editor w-full resize-none p-4 outline-none"
          style={{ background: "var(--color-ink)", color: "var(--color-muted-2)", minHeight: "280px", borderRadius: 0 }}
          spellCheck={false}
          data-testid="input-code"
        />
      </div>

      <div className="flex items-center gap-3">
        <Button
          onClick={() => renderMutation.mutate()}
          disabled={renderMutation.isPending || !code.trim() || !className.trim()}
          data-testid="button-render-custom"
          className="flex items-center gap-2 text-sm font-semibold px-4 py-2 rounded-lg"
          style={{ background: "var(--color-terracotta)", color: "#FAFAF7" }}
        >
          {renderMutation.isPending
            ? <><Loader2 size={13} className="animate-spin" /> Rendering…</>
            : <><Play size={13} /> Run</>}
        </Button>
        <button
          onClick={() => setCode(STARTER_CODE)}
          className="flex items-center gap-1.5 text-xs px-3 py-2 rounded-lg"
          style={{ color: "var(--color-muted-1)", border: "1px solid var(--color-surface-2)" }}
          data-testid="button-reset-code"
        >
          <RefreshCcw size={11} /> Reset
        </button>
      </div>
    </div>
  );
}

// ──────────────────────────────────────────────────
// History Panel
// ──────────────────────────────────────────────────
function HistoryPanel({
  onVideoReady,
}: {
  onVideoReady: (url: string, title: string, hasVoiceover?: boolean, subtitleCues?: SubtitleCue[], qualityReport?: QualityReport) => void;
}) {
  const [entries, setEntries] = useState<HistoryEntry[]>([]);
  const [loading, setLoading] = useState(true);
  const [actionId, setActionId] = useState<string | null>(null);
  const [searchQuery, setSearchQuery] = useState("");
  const { toast } = useToast();
  const API_BASE = "__PORT_4444__".startsWith("__") ? "" : "__PORT_4444__";

  const loadHistory = () => {
    fetch(`${API_BASE}/api/history`)
      .then(r => r.json())
      .then((data: HistoryEntry[]) => { setEntries(data); setLoading(false); })
      .catch(() => { setEntries([]); setLoading(false); });
  };

  useEffect(() => { setLoading(true); loadHistory(); }, []);

  const filteredEntries = searchQuery.trim()
    ? entries.filter(e => e.prompt.toLowerCase().includes(searchQuery.toLowerCase()))
    : entries;

  const handlePlay = (entry: HistoryEntry) => {
    const videoUrl = `${API_BASE}/api/history/${entry.id}/video`;
    onVideoReady(videoUrl, entry.prompt, entry.hasVoiceover, entry.subtitleCues ?? [], entry.qualityReport);
  };

  const handleDelete = async (e: React.MouseEvent, id: string) => {
    e.stopPropagation();
    setActionId(id);
    try {
      await fetch(`${API_BASE}/api/history/${id}`, { method: "DELETE" });
      setEntries(prev => prev.filter(h => h.id !== id));
      toast({ title: "Deleted" });
    } catch {
      toast({ title: "Delete failed", variant: "destructive" });
    } finally {
      setActionId(null);
    }
  };

  const handlePin = async (e: React.MouseEvent, entry: HistoryEntry) => {
    e.stopPropagation();
    setActionId(entry.id);
    const newPinned = !entry.pinned;
    try {
      await fetch(`${API_BASE}/api/history/${entry.id}/pin`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ pinned: newPinned }),
      });
      setEntries(prev => {
        const updated = prev.map(h => h.id === entry.id ? { ...h, pinned: newPinned } : h);
        // Re-sort: pinned first
        return [...updated.filter(h => h.pinned), ...updated.filter(h => !h.pinned)];
      });
      toast({ title: newPinned ? "Saved forever" : "Unpinned" });
    } catch {
      toast({ title: "Action failed", variant: "destructive" });
    } finally {
      setActionId(null);
    }
  };

  const formatTime = (iso: string) => {
    const d = new Date(iso);
    const diffMins = Math.floor((Date.now() - d.getTime()) / 60000);
    if (diffMins < 1) return "just now";
    if (diffMins < 60) return `${diffMins}m ago`;
    const diffHrs = Math.floor(diffMins / 60);
    if (diffHrs < 24) return `${diffHrs}h ago`;
    return d.toLocaleDateString(undefined, { month: "short", day: "numeric" });
  };

  const formatDuration = (secs?: number) => {
    if (!secs) return null;
    const m = Math.floor(secs / 60);
    const s = secs % 60;
    return m > 0 ? `${m}m ${s}s` : `${s}s`;
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center py-16">
        <div className="spinner" />
      </div>
    );
  }

  if (entries.length === 0) {
    return (
      <div className="flex flex-col items-center justify-center py-14 gap-3 text-center">
        <History size={26} style={{ color: "var(--color-surface-2)" }} />
        <p className="text-sm" style={{ color: "var(--color-muted-1)" }}>
          No history yet.<br />Generate an animation and it will appear here.
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-2">
      {entries.length > 3 && (
        <div
          className="flex items-center gap-2 rounded-lg px-3 py-2"
          style={{ background: "var(--color-surface-1)", border: "1px solid var(--color-surface-2)" }}
        >
          <Search size={13} style={{ color: "var(--color-muted-1)", flexShrink: 0 }} />
          <input
            type="text"
            placeholder="Search history…"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="flex-1 bg-transparent text-sm outline-none"
            style={{ color: "var(--color-muted-3)" }}
          />
          {searchQuery && (
            <button onClick={() => setSearchQuery("")} className="text-xs" style={{ color: "var(--color-muted-1)" }}>✕</button>
          )}
        </div>
      )}
      <div className="space-y-2 max-h-[520px] overflow-y-auto pr-1">
      {filteredEntries.map((entry) => (
        <div
          key={entry.id}
          className="rounded-xl overflow-hidden"
          style={{
            border: `1px solid ${entry.pinned ? "rgba(204,120,92,0.45)" : "var(--color-surface-2)"}`,
            background: entry.pinned ? "rgba(204,120,92,0.05)" : "var(--color-surface-1)",
          }}
        >
          {/* Clickable play row */}
          <button
            onClick={() => handlePlay(entry)}
            className="w-full text-left p-3 transition-colors"
          >
            <div className="flex items-start gap-3">
              <div className="mt-0.5 flex-shrink-0">
                <Play size={13} style={{ color: "var(--color-terracotta)" }} />
              </div>
              <div className="flex-1 min-w-0">
                <p className="text-sm leading-snug" style={{ color: "var(--color-muted-3)" }}>
                  {entry.prompt}
                </p>
                <div className="flex items-center gap-2 mt-1.5 flex-wrap">
                  {entry.pinned && (
                    <span className="inline-flex items-center gap-1 text-xs" style={{ color: "var(--color-terracotta)" }}>
                      <Pin size={9} /> Saved
                    </span>
                  )}
                  <Clock size={10} style={{ color: "var(--color-muted-1)" }} />
                  <span className="text-xs" style={{ color: "var(--color-muted-1)" }}>{formatTime(entry.createdAt)}</span>
                  {formatDuration(entry.durationSecs) && (
                    <span className="text-xs" style={{ color: "var(--color-muted-2)" }}>
                      · {formatDuration(entry.durationSecs)}
                    </span>
                  )}
                  {entry.hasVoiceover && (
                    <span
                      className="inline-flex items-center gap-1 text-xs px-1.5 py-0.5 rounded-full"
                      style={{ background: "rgba(204,120,92,0.12)", color: "var(--color-sand)", border: "1px solid rgba(204,120,92,0.3)" }}
                    >
                      <Volume2 size={9} /> Narrated
                    </span>
                  )}
                  {entry.qualityReport && typeof entry.qualityReport.score === "number" && (
                    <span
                      className="inline-flex items-center gap-1 text-xs px-1.5 py-0.5 rounded-full"
                      style={{
                        background: entry.qualityReport.score >= 75 ? "rgba(122,170,90,0.12)" : entry.qualityReport.score >= 50 ? "rgba(212,168,67,0.12)" : "rgba(212,80,80,0.12)",
                        color: entry.qualityReport.score >= 75 ? "#7aaa5a" : entry.qualityReport.score >= 50 ? "#d4a843" : "#d45050",
                        border: `1px solid ${entry.qualityReport.score >= 75 ? "rgba(122,170,90,0.3)" : entry.qualityReport.score >= 50 ? "rgba(212,168,67,0.3)" : "rgba(212,80,80,0.3)"}`,
                      }}
                    >
                      <Shield size={9} /> {entry.qualityReport.score}/100
                    </span>
                  )}
                </div>
              </div>
            </div>
          </button>

          {/* Action bar */}
          <div
            className="flex items-center justify-end gap-1 px-3 pb-2"
            style={{ borderTop: "1px solid var(--color-surface-2)" }}
          >
            <button
              onClick={(e) => handlePin(e, entry)}
              disabled={actionId === entry.id}
              className="flex items-center gap-1 text-xs px-2 py-1 rounded-md transition-colors mt-1"
              style={{
                color: entry.pinned ? "var(--color-terracotta)" : "var(--color-muted-1)",
                background: entry.pinned ? "rgba(204,120,92,0.1)" : "transparent",
              }}
              title={entry.pinned ? "Unpin (allow auto-delete)" : "Save forever"}
            >
              {entry.pinned ? <PinOff size={11} /> : <Pin size={11} />}
              <span>{entry.pinned ? "Unpin" : "Save forever"}</span>
            </button>
            <button
              onClick={(e) => handleDelete(e, entry.id)}
              disabled={actionId === entry.id}
              className="flex items-center gap-1 text-xs px-2 py-1 rounded-md transition-colors mt-1"
              style={{ color: "var(--color-muted-1)" }}
              title="Delete"
            >
              <Trash2 size={11} />
              <span>Delete</span>
            </button>
          </div>
        </div>
      ))}
      {filteredEntries.length === 0 && searchQuery && (
        <p className="text-center text-sm py-6" style={{ color: "var(--color-muted-1)" }}>
          No history matches "{searchQuery}"
        </p>
      )}
      </div>
    </div>
  );
}

// ──────────────────────────────────────────────────
// Batch Library Panel
// ──────────────────────────────────────────────────
interface BatchEntry {
  id: string;
  promptId: number;
  topic: string;
  prompt: string;
  score: number;
  overall: string;
  durationSecs: number;
  className: string;
  savedAt: string;
  hasVideo: boolean;
  hasVoiceover?: boolean;
  subtitleCues?: SubtitleCue[];
  qualityReport?: QualityReport;
}

function BatchLibraryPanel({
  onVideoReady,
}: {
  onVideoReady: (url: string, title: string, hasVoiceover?: boolean, subtitleCues?: SubtitleCue[], qualityReport?: QualityReport) => void;
}) {
  const [entries, setEntries] = useState<BatchEntry[]>([]);
  const [loading, setLoading] = useState(true);
  const [playingId, setPlayingId] = useState<string | null>(null);
  const [filterTopic, setFilterTopic] = useState("All");
  const [expandedScoreId, setExpandedScoreId] = useState<string | null>(null);
  const [searchQuery, setSearchQuery] = useState("");
  const { toast } = useToast();
  const API_BASE = "__PORT_4444__".startsWith("__") ? "" : "__PORT_4444__";

  useEffect(() => {
    fetch(`${API_BASE}/api/batch-library`)
      .then(r => r.json())
      .then((data: BatchEntry[]) => { setEntries(data); setLoading(false); })
      .catch(() => { setEntries([]); setLoading(false); });
  }, []);

  const topics = ["All", ...Array.from(new Set(entries.map(e => e.topic)))];
  const topicFiltered = filterTopic === "All" ? entries : entries.filter(e => e.topic === filterTopic);
  const filtered = searchQuery.trim()
    ? topicFiltered.filter(e =>
        e.prompt.toLowerCase().includes(searchQuery.toLowerCase()) ||
        e.topic.toLowerCase().includes(searchQuery.toLowerCase()) ||
        e.className.toLowerCase().includes(searchQuery.toLowerCase())
      )
    : topicFiltered;

  const handlePlay = async (entry: BatchEntry) => {
    if (!entry.hasVideo) return;
    setPlayingId(entry.id);
    try {
      const videoUrl = `${API_BASE}/api/batch-library/${entry.id}/video`;
      onVideoReady(videoUrl, entry.prompt, entry.hasVoiceover, entry.subtitleCues ?? [], entry.qualityReport);
    } catch {
      toast({ title: "Couldn't load video", variant: "destructive" });
    } finally {
      setPlayingId(null);
    }
  };

  const scoreColor = (score: number) => {
    if (score >= 80) return { bg: "rgba(122,170,90,0.12)", fg: "#7aaa5a", border: "rgba(122,170,90,0.3)" };
    if (score >= 60) return { bg: "rgba(212,168,67,0.12)", fg: "#d4a843", border: "rgba(212,168,67,0.3)" };
    return { bg: "rgba(212,80,80,0.12)", fg: "#d45050", border: "rgba(212,80,80,0.3)" };
  };

  const formatDuration = (secs: number) => {
    if (!secs) return null;
    const m = Math.floor(secs / 60);
    const s = Math.round(secs % 60);
    return m > 0 ? `${m}m ${s}s` : `${s}s`;
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center py-16">
        <div className="spinner" />
      </div>
    );
  }

  if (entries.length === 0) {
    return (
      <div className="flex flex-col items-center justify-center py-14 gap-3 text-center">
        <BookMarked size={26} style={{ color: "var(--color-surface-2)" }} />
        <p className="text-sm" style={{ color: "var(--color-muted-1)" }}>
          No animations in the library yet.<br />Run the batch generator to build your reference collection.
        </p>
        <code className="text-xs px-3 py-1.5 rounded-lg" style={{ background: "var(--color-surface-1)", color: "var(--color-muted-2)" }}>
          npx tsx server/batch-generate.ts --tts --reuse-feedback
        </code>
      </div>
    );
  }

  return (
    <div className="space-y-3">
      {/* Search + Topic filters */}
      <div
        className="flex items-center gap-2 rounded-lg px-3 py-2"
        style={{ background: "var(--color-surface-1)", border: "1px solid var(--color-surface-2)" }}
      >
        <Search size={13} style={{ color: "var(--color-muted-1)", flexShrink: 0 }} />
        <input
          type="text"
          placeholder="Search library…"
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          className="flex-1 bg-transparent text-sm outline-none"
          style={{ color: "var(--color-muted-3)" }}
        />
        {searchQuery && (
          <button onClick={() => setSearchQuery("")} className="text-xs" style={{ color: "var(--color-muted-1)" }}>✕</button>
        )}
      </div>
      <div className="flex gap-1.5 flex-wrap">
        {topics.map((topic) => (
          <button
            key={topic}
            onClick={() => setFilterTopic(topic)}
            className="text-xs px-2.5 py-1 rounded-full transition-colors"
            style={{
              background: filterTopic === topic ? "var(--color-terracotta)" : "var(--color-surface-1)",
              color: filterTopic === topic ? "#FAFAF7" : "var(--color-muted-1)",
              border: `1px solid ${filterTopic === topic ? "var(--color-terracotta)" : "var(--color-surface-2)"}`,
              fontWeight: filterTopic === topic ? 600 : 400,
            }}
          >
            {topic}
          </button>
        ))}
      </div>

      {/* Entry list */}
      <div className="space-y-2 max-h-[560px] overflow-y-auto pr-1">
        {filtered.map((entry) => {
          const sc = scoreColor(entry.score);
          const isScoreExpanded = expandedScoreId === entry.id;
          return (
            <div
              key={entry.id}
              className="rounded-xl transition-colors"
              style={{
                background: "var(--color-surface-1)",
                border: "1px solid var(--color-surface-2)",
                opacity: entry.hasVideo ? 1 : 0.5,
              }}
            >
              <button
                onClick={() => handlePlay(entry)}
                disabled={!entry.hasVideo || playingId === entry.id}
                className="w-full text-left p-3"
              >
                <div className="flex items-start gap-3">
                  <div className="mt-0.5 flex-shrink-0">
                    {playingId === entry.id
                      ? <Loader2 size={13} className="animate-spin" style={{ color: "var(--color-terracotta)" }} />
                      : <Play size={13} style={{ color: "var(--color-terracotta)" }} />}
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm leading-snug" style={{ color: "var(--color-muted-3)" }}>
                      {entry.prompt}
                    </p>
                    <div className="flex items-center gap-2 mt-1.5 flex-wrap">
                      <span
                        className="text-xs px-1.5 py-0.5 rounded-full"
                        style={{ background: "rgba(204,120,92,0.12)", color: "var(--color-sand)", border: "1px solid rgba(204,120,92,0.3)" }}
                      >
                        {entry.topic}
                      </span>
                      <span
                        className="inline-flex items-center gap-1 text-xs px-1.5 py-0.5 rounded-full cursor-pointer"
                        style={{ background: sc.bg, color: sc.fg, border: `1px solid ${sc.border}` }}
                        onClick={(e) => {
                          e.stopPropagation();
                          setExpandedScoreId(isScoreExpanded ? null : entry.id);
                        }}
                      >
                        <Shield size={9} /> {entry.score}/100
                        <ChevronDown size={9} style={{
                          transform: isScoreExpanded ? "rotate(180deg)" : "rotate(0deg)",
                          transition: "transform 0.15s",
                        }} />
                      </span>
                      {formatDuration(entry.durationSecs) && (
                        <span className="text-xs" style={{ color: "var(--color-muted-1)" }}>
                          <Clock size={10} className="inline mr-0.5" style={{ verticalAlign: "-1px" }} />
                          {formatDuration(entry.durationSecs)}
                        </span>
                      )}
                    </div>
                  </div>
                </div>
              </button>

              {isScoreExpanded && entry.qualityReport && (
                <div className="px-3 pb-3" style={{ borderTop: "1px solid var(--color-surface-2)" }}>
                  <QualityPanel report={entry.qualityReport} />
                </div>
              )}
            </div>
          );
        })}
        {filtered.length === 0 && (
          <p className="text-center text-sm py-6" style={{ color: "var(--color-muted-1)" }}>
            {searchQuery ? `No results for "${searchQuery}"` : "No animations in this category yet."}
          </p>
        )}
      </div>
    </div>
  );
}

// ──────────────────────────────────────────────────
// AI Generator
// ──────────────────────────────────────────────────
const EXAMPLE_PROMPTS = [
  "Fibonacci sequence spiral",
  "Prime number sieve",
  "Fourier series approximation",
  "Complex number multiplication",
  "Law of cosines",
  "Matrix multiplication",
];

function AIGenerator({
  onVideoReady,
  onPendingChange,
}: {
  onVideoReady: (url: string, title: string, hasVoiceover?: boolean, subtitleCues?: SubtitleCue[], qualityReport?: QualityReport) => void;
  onPendingChange?: (pending: boolean) => void;
}) {
  const [prompt, setPrompt] = useState("");
  const [pacing, setPacing] = useState<"standard" | "instructor">("instructor");
  const [generatingStage, setGeneratingStage] = useState<"writing" | "rendering" | "voiceover" | "done">("writing");
  const { toast } = useToast();
  const abortRef = useRef<AbortController | null>(null);
  const timersRef = useRef<ReturnType<typeof setTimeout>[]>([]);

  const [libraryEntries, setLibraryEntries] = useState<BatchEntry[]>([]);
  const [showSuggestions, setShowSuggestions] = useState(false);
  const [loadingMatch, setLoadingMatch] = useState<string | null>(null);
  const suggestionsRef = useRef<HTMLDivElement | null>(null);
  const inputRef = useRef<HTMLInputElement | null>(null);

  useEffect(() => {
    const API = "__PORT_4444__".startsWith("__") ? "" : "__PORT_4444__";
    fetch(`${API}/api/batch-library`)
      .then(r => r.json())
      .then((data: BatchEntry[]) => setLibraryEntries(data))
      .catch(() => {});
  }, []);

  const matchedEntries = prompt.trim().length >= 2
    ? libraryEntries
        .filter(e =>
          e.prompt.toLowerCase().includes(prompt.toLowerCase()) ||
          e.topic.toLowerCase().includes(prompt.toLowerCase())
        )
        .slice(0, 6)
    : [];

  useEffect(() => {
    setShowSuggestions(matchedEntries.length > 0 && document.activeElement === inputRef.current);
  }, [prompt, matchedEntries.length]);

  useEffect(() => {
    const onClickOutside = (e: MouseEvent) => {
      if (
        suggestionsRef.current && !suggestionsRef.current.contains(e.target as Node) &&
        inputRef.current && !inputRef.current.contains(e.target as Node)
      ) {
        setShowSuggestions(false);
      }
    };
    document.addEventListener("mousedown", onClickOutside);
    return () => document.removeEventListener("mousedown", onClickOutside);
  }, []);

  const playLibraryMatch = async (entry: BatchEntry) => {
    if (!entry.hasVideo) return;
    setLoadingMatch(entry.id);
    setShowSuggestions(false);
    try {
      const API = "__PORT_4444__".startsWith("__") ? "" : "__PORT_4444__";
      const res = await fetch(`${API}/api/batch-library/${entry.id}/video`);
      if (!res.ok) throw new Error("Video unavailable");
      const blob = await res.blob();
      const url = URL.createObjectURL(blob);
      onVideoReady(url, entry.prompt, entry.hasVoiceover, entry.subtitleCues ?? [], entry.qualityReport);
      toast({ title: "Playing from library", description: `"${entry.topic}" — pre-generated animation` });
    } catch {
      toast({ title: "Could not load video", variant: "destructive" });
    } finally {
      setLoadingMatch(null);
    }
  };

  const cancelGeneration = () => {
    abortRef.current?.abort();
    abortRef.current = null;
    timersRef.current.forEach(clearTimeout);
    timersRef.current = [];
  };

  const generateMutation = useMutation({
    mutationFn: async (userPrompt: string) => {
      const controller = new AbortController();
      abortRef.current = controller;
      const timeoutMs = pacing === "instructor" ? 8 * 60 * 1000 : 5 * 60 * 1000;
      const timeoutId = setTimeout(() => controller.abort(), timeoutMs);

      setGeneratingStage("writing");
      onPendingChange?.(true);
      const renderDelay = pacing === "instructor" ? 12000 : 8000;
      const voiceoverDelay = pacing === "instructor" ? 120000 : 75000;
      const stageTimer1 = setTimeout(() => setGeneratingStage("rendering"), renderDelay);
      const stageTimer2 = setTimeout(() => setGeneratingStage("voiceover"), voiceoverDelay);
      timersRef.current = [timeoutId, stageTimer1, stageTimer2];

      const API_BASE = "__PORT_4444__".startsWith("__") ? "" : "__PORT_4444__";
      let res: Response;
      try {
        res = await fetch(`${API_BASE}/api/generate`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ prompt: userPrompt, pacing }),
          signal: controller.signal,
        });
      } catch (e: unknown) {
        timersRef.current.forEach(clearTimeout);
        timersRef.current = [];
        const msg = e instanceof Error ? e.message : String(e);
        if (msg.includes("abort") || msg.includes("signal")) {
          throw new Error("Generation cancelled.");
        }
        throw new Error("Could not reach the local server. Make sure `npm run dev` is running (default port 4444).");
      }
      timersRef.current.forEach(clearTimeout);
      timersRef.current = [];

      if (!res.ok) {
        const err = await res.json().catch(() => ({ error: `HTTP ${res.status}` }));
        throw new Error(err.error ?? `HTTP ${res.status}`);
      }
      return res.json() as Promise<{
        videoData: string;
        className: string;
        key: string;
        hasVoiceover?: boolean;
        subtitleCues?: SubtitleCue[];
        voiceoverNote?: string;
        qualityReport?: QualityReport;
      }>;
    },
    onSuccess: (data) => {
      setGeneratingStage("done");
      abortRef.current = null;
      console.log("[Prologue] qualityReport in response:", data.qualityReport ? data.qualityReport.overall : "absent");
      onVideoReady(data.videoData, prompt, data.hasVoiceover, data.subtitleCues ?? [], data.qualityReport);
      toast({
        title: data.hasVoiceover ? "Animation ready" : "Animation ready (no narration)",
        description: data.hasVoiceover
          ? "Includes voiceover in the video."
          : (data.voiceoverNote?.slice(0, 400) ?? "Narration was skipped or failed. Check the server terminal for details."),
      });
    },
    onSettled: () => { setGeneratingStage("writing"); onPendingChange?.(false); abortRef.current = null; },
    onError: (err: Error) => {
      if (err.message === "Generation cancelled.") {
        toast({ title: "Generation stopped", description: "You can start a new one anytime." });
      } else {
        toast({ title: "Generation failed", description: err.message.slice(0, 300), variant: "destructive" });
      }
    },
  });

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (prompt.trim()) generateMutation.mutate(prompt.trim());
  };

  const stages = ["writing", "rendering", "voiceover"] as const;
  const stageLabels = {
    writing:   { label: "AI writing scene…",          sub: "Duration adapts to topic complexity" },
    rendering: { label: "Rendering with Manim…",       sub: pacing === "instructor" ? "Longer animations take 2–3 minutes to render" : "This takes 60–120 seconds" },
    voiceover: { label: "Generating narration audio…", sub: "Creating voiceover" },
  };

  return (
    <div className="space-y-4">
      {/* Search bar */}
      <form onSubmit={handleSubmit} className="relative">
        <div
          className="flex items-center gap-2 rounded-xl px-4 py-3"
          style={{
            background: "var(--color-surface-1)",
            border: generateMutation.isPending
              ? "1px solid var(--color-terracotta)"
              : "1px solid var(--color-surface-2)",
            transition: "border-color 0.2s",
          }}
        >
          <Search size={15} style={{ color: "var(--color-muted-1)", flexShrink: 0 }} />
          <input
            ref={inputRef}
            type="text"
            value={prompt}
            onChange={(e) => setPrompt(e.target.value)}
            onFocus={() => { if (matchedEntries.length > 0) setShowSuggestions(true); }}
            onKeyDown={(e) => { if (e.key === "Escape") setShowSuggestions(false); }}
            placeholder="Describe any math concept…"
            disabled={generateMutation.isPending}
            className="flex-1 bg-transparent outline-none text-sm"
            style={{ color: "var(--color-muted-3)", caretColor: "var(--color-terracotta)" }}
            autoComplete="off"
            data-testid="ai-prompt-input"
          />
          {generateMutation.isPending ? (
            <button
              type="button"
              onClick={cancelGeneration}
              className="flex items-center gap-1.5 text-xs font-semibold px-3 py-1.5 rounded-lg flex-shrink-0 transition-all"
              style={{ background: "rgba(220,80,60,0.85)", color: "#FAFAF7" }}
              data-testid="ai-stop-btn"
            >
              <StopCircle size={12} /> Stop
            </button>
          ) : (
            <button
              type="submit"
              disabled={!prompt.trim()}
              className="flex items-center gap-1.5 text-xs font-semibold px-3 py-1.5 rounded-lg flex-shrink-0 transition-all"
              style={{
                background: !prompt.trim() ? "rgba(204,120,92,0.3)" : "var(--color-terracotta)",
                color: "#FAFAF7",
                opacity: !prompt.trim() ? 0.7 : 1,
              }}
              data-testid="ai-generate-btn"
            >
              <Sparkles size={12} /> Animate
            </button>
          )}
        </div>

        {/* Library matches dropdown */}
        {showSuggestions && matchedEntries.length > 0 && !generateMutation.isPending && (
          <div
            ref={suggestionsRef}
            className="absolute left-0 right-0 z-50 mt-1 rounded-xl overflow-hidden shadow-lg"
            style={{
              background: "var(--color-surface-1)",
              border: "1px solid var(--color-surface-2)",
              maxHeight: 320,
              overflowY: "auto",
            }}
          >
            <div
              className="flex items-center gap-1.5 px-3 py-1.5"
              style={{ borderBottom: "1px solid var(--color-surface-2)", background: "rgba(204,120,92,0.06)" }}
            >
              <BookMarked size={11} style={{ color: "var(--color-terracotta)" }} />
              <span className="text-[10px] font-semibold" style={{ color: "var(--color-terracotta)" }}>
                Already in Library — click to play instantly
              </span>
            </div>
            {matchedEntries.map((entry) => (
              <button
                key={entry.id}
                type="button"
                onClick={() => playLibraryMatch(entry)}
                disabled={loadingMatch === entry.id}
                className="w-full text-left px-3 py-2.5 flex items-start gap-2.5 transition-colors"
                style={{ borderBottom: "1px solid var(--color-surface-2)" }}
                onMouseEnter={(e) => { (e.currentTarget as HTMLElement).style.background = "rgba(204,120,92,0.08)"; }}
                onMouseLeave={(e) => { (e.currentTarget as HTMLElement).style.background = "transparent"; }}
              >
                <div className="flex-shrink-0 mt-0.5">
                  {loadingMatch === entry.id
                    ? <Loader2 size={14} className="animate-spin" style={{ color: "var(--color-terracotta)" }} />
                    : <Play size={14} style={{ color: "var(--color-terracotta)" }} />}
                </div>
                <div className="flex-1 min-w-0">
                  <p className="text-xs font-medium truncate" style={{ color: "var(--color-parchment)" }}>
                    {entry.prompt}
                  </p>
                  <div className="flex items-center gap-2 mt-0.5">
                    <span
                      className="text-[10px] px-1.5 py-0.5 rounded-full"
                      style={{ background: "rgba(204,120,92,0.12)", color: "var(--color-terracotta)" }}
                    >
                      {entry.topic}
                    </span>
                    <span className="text-[10px]" style={{ color: "var(--color-muted-1)" }}>
                      {entry.durationSecs}s · Score {entry.score}
                    </span>
                  </div>
                </div>
              </button>
            ))}
          </div>
        )}
      </form>

      {/* Pacing mode toggle */}
      <div className="flex items-center gap-2">
        <button
          type="button"
          onClick={() => setPacing(pacing === "standard" ? "instructor" : "standard")}
          disabled={generateMutation.isPending}
          className="flex items-center gap-1.5 text-xs px-3 py-1.5 rounded-full transition-all"
          style={{
            background: pacing === "instructor" ? "rgba(204,120,92,0.15)" : "var(--color-surface-1)",
            border: pacing === "instructor" ? "1px solid rgba(204,120,92,0.4)" : "1px solid var(--color-surface-2)",
            color: pacing === "instructor" ? "var(--color-terracotta)" : "var(--color-muted-1)",
            opacity: generateMutation.isPending ? 0.5 : 1,
          }}
        >
          <Volume2 size={12} />
          {pacing === "instructor" ? "Instructor Mode" : "Standard Pace"}
        </button>
        <span className="text-xs" style={{ color: "var(--color-muted-1)" }}>
          {pacing === "instructor" ? "Natural teaching pace — duration adapts to topic" : "Concise pace — duration adapts to topic"}
        </span>
      </div>

      {/* Stage progress */}
      {generateMutation.isPending && (
        <div
          className="rounded-xl p-4 space-y-3"
          style={{ background: "rgba(204,120,92,0.05)", border: "1px solid rgba(204,120,92,0.18)" }}
        >
          <div className="space-y-2.5">
            {stages.map((stage) => {
              const currentIdx = stages.indexOf(generatingStage as typeof stages[number]);
              const thisIdx = stages.indexOf(stage);
              const isDone = thisIdx < currentIdx;
              const isActive = thisIdx === currentIdx;
              return (
                <div key={stage} className="flex items-start gap-2.5">
                  <div className="mt-0.5 flex-shrink-0" style={{ width: 15, height: 15 }}>
                    {isDone
                      ? <CheckCircle2 size={13} style={{ color: "#7aaa5a" }} />
                      : isActive
                        ? <div className="spinner" style={{ width: 13, height: 13 }} />
                        : <div style={{ width: 13, height: 13, borderRadius: "50%", border: "1.5px solid var(--color-surface-2)" }} />}
                  </div>
                  <div>
                    <p className="text-xs font-medium" style={{
                      color: isActive ? "var(--color-terracotta)" : isDone ? "#7aaa5a" : "var(--color-muted-1)"
                    }}>
                      {stageLabels[stage].label}
                    </p>
                    {isActive && <p className="text-xs mt-0.5" style={{ color: "var(--color-muted-1)" }}>{stageLabels[stage].sub}</p>}
                  </div>
                </div>
              );
            })}
          </div>
          <p className="text-xs" style={{ color: "var(--color-muted-1)", borderTop: "1px solid var(--color-surface-2)", paddingTop: "0.5rem" }}>
            Approximately 2–3 minutes. Do not close this tab.
          </p>
        </div>
      )}

      {/* Example prompts */}
      {!generateMutation.isPending && (
        <div className="space-y-2">
          <p className="text-xs" style={{ color: "var(--color-muted-1)" }}>Try an example:</p>
          <div className="flex flex-wrap gap-1.5">
            {EXAMPLE_PROMPTS.map((ex) => (
              <button
                key={ex}
                onClick={() => setPrompt(ex)}
                className="text-xs px-2.5 py-1 rounded-full transition-colors"
                style={{
                  background: "var(--color-surface-1)",
                  color: "var(--color-muted-2)",
                  border: "1px solid var(--color-surface-2)",
                }}
              >
                {ex}
              </button>
            ))}
          </div>
        </div>
      )}

      {/* How it works */}
      <div
        className="rounded-lg p-3 space-y-1"
        style={{ background: "rgba(204,120,92,0.05)", border: "1px solid rgba(204,120,92,0.18)" }}
      >
        <p className="text-xs font-semibold" style={{ color: "var(--color-sand)" }}>How it works</p>
        <ul className="space-y-0.5 list-disc list-inside text-xs" style={{ color: "var(--color-muted-1)" }}>
          <li>AI writes a detailed 60–90 second Manim scene</li>
          <li>Manim renders the animation step-by-step</li>
          <li>ElevenLabs generates a synchronized narration</li>
          <li>Subtitles display in sync as the video plays</li>
        </ul>
      </div>
    </div>
  );
}

// ──────────────────────────────────────────────────
// Main Page
// ──────────────────────────────────────────────────
export default function HomePage() {
  const [videoUrl, setVideoUrl] = useState<string | null>(null);
  const [videoTitle, setVideoTitle] = useState<string>("animation");
  const [videoHasVoiceover, setVideoHasVoiceover] = useState<boolean>(false);
  const [subtitleCues, setSubtitleCues] = useState<SubtitleCue[]>([]);
  const [qualityReport, setQualityReport] = useState<QualityReport | null>(null);
  const [activeTab, setActiveTab] = useState("generate");
  const [isLoading, setIsLoading] = useState(false);
  const [isGenerating, setIsGenerating] = useState(false);

  const handleVideoReady = (url: string, title: string, hasVoiceover?: boolean, cues?: SubtitleCue[], qr?: QualityReport) => {
    console.log("[Prologue] handleVideoReady — qualityReport:", qr ? qr.overall : "none");
    setVideoUrl(url);
    setVideoTitle(title);
    setVideoHasVoiceover(hasVoiceover ?? false);
    setSubtitleCues(cues ?? []);
    setQualityReport(qr ?? null);
  };

  return (
    <div className="min-h-screen flex flex-col" style={{ background: "var(--color-ink)" }}>
      {/* Header */}
      <header style={{ background: "var(--color-surface-1)", borderBottom: "1px solid var(--color-surface-2)" }}>
        <div className="max-w-screen-xl mx-auto px-6 py-4 flex items-center justify-between">
          <Logo />
          <div className="flex items-center gap-3">
            <span
              className="hidden sm:block text-xs px-2.5 py-1 rounded-full"
              style={{ background: "rgba(204,120,92,0.1)", color: "var(--color-sand)", border: "1px solid rgba(204,120,92,0.25)" }}
            >
              For Educators
            </span>
            <span className="text-xs" style={{ color: "var(--color-muted-1)" }}>Powered by Manim</span>
          </div>
        </div>
      </header>

      {/* Hero */}
      <div style={{ background: "linear-gradient(to bottom, var(--color-surface-1), var(--color-ink))", borderBottom: "1px solid var(--color-surface-2)" }}>
        <div className="max-w-screen-xl mx-auto px-6 py-10 text-center">
          <p className="text-xs font-medium mb-2 tracking-widest uppercase" style={{ color: "var(--color-terracotta)" }}>
            Math Animation Studio
          </p>
          <h1 style={{ fontFamily: "'DM Serif Display', serif", fontSize: "2.4rem", color: "var(--color-parchment)", lineHeight: 1.2, marginBottom: "0.75rem" }}>
            Bring Mathematics to Life
          </h1>
          <p className="text-base max-w-xl mx-auto" style={{ color: "var(--color-muted-2)" }}>
            Type any math topic in plain English and AI will generate a narrated animation — or browse the library of generated concepts.
          </p>
        </div>
      </div>

      {/* Main layout */}
      <div className="flex-1 max-w-screen-xl mx-auto px-4 sm:px-6 py-8 w-full">
        <div className="grid grid-cols-1 lg:grid-cols-5 gap-6">

          {/* Left panel */}
          <div className="lg:col-span-2 space-y-4">
            <Tabs value={activeTab} onValueChange={(v) => { setActiveTab(v); }}>
              <TabsList
                className="w-full"
                style={{ background: "var(--color-surface-1)", border: "1px solid var(--color-surface-2)" }}
              >
                <TabsTrigger value="generate" data-testid="tab-generate" className="flex-1 text-xs">
                  {isGenerating ? <Loader2 size={12} className="mr-1 animate-spin" /> : <Sparkles size={12} className="mr-1" />}
                  Generate{isGenerating && activeTab !== "generate" ? "…" : ""}
                </TabsTrigger>
                <TabsTrigger value="history" data-testid="tab-history" className="flex-1 text-xs">
                  <History size={12} className="mr-1" /> History
                </TabsTrigger>
                <TabsTrigger value="library" data-testid="tab-library" className="flex-1 text-xs">
                  <BookMarked size={12} className="mr-1" /> Library
                </TabsTrigger>
                <TabsTrigger value="custom" data-testid="tab-custom" className="flex-1 text-xs">
                  <Code2 size={12} className="mr-1" /> Code
                </TabsTrigger>
              </TabsList>

              <TabsContent value="generate" className="mt-3" forceMount style={activeTab !== "generate" ? { display: "none" } : undefined}>
                <AIGenerator
                  onVideoReady={(url, title, hasVo, cues, qr) => { setActiveTab("generate"); handleVideoReady(url, title, hasVo, cues, qr); }}
                  onPendingChange={setIsGenerating}
                />
              </TabsContent>

              <TabsContent value="history" className="mt-3">
                <HistoryPanel onVideoReady={handleVideoReady} />
              </TabsContent>

              <TabsContent value="library" className="mt-3">
                <BatchLibraryPanel onVideoReady={handleVideoReady} />
              </TabsContent>

              <TabsContent value="custom" className="mt-3">
                <CustomEditor onVideoReady={(url) => {
                  setVideoUrl(url);
                  setVideoHasVoiceover(false);
                  setSubtitleCues([]);
                  setQualityReport(null);
                }} />
              </TabsContent>
            </Tabs>
          </div>

          {/* Right panel — video */}
          <div className="lg:col-span-3 space-y-4">
            {/* Loading */}
            {isLoading && (
              <div
                className="rounded-xl flex flex-col items-center justify-center gap-4"
                style={{ background: "var(--color-surface-1)", border: "1px solid var(--color-surface-2)", minHeight: "260px" }}
              >
                <div className="spinner" />
                <p className="text-sm" style={{ color: "var(--color-muted-1)" }}>Loading animation…</p>
              </div>
            )}

            {/* Video player */}
            {videoUrl && !isLoading && (
              <div className="space-y-3">
                <VideoPlayer
                  videoUrl={videoUrl}
                  title={videoTitle}
                  hasVoiceover={videoHasVoiceover}
                  subtitleCues={subtitleCues}
                />
                {qualityReport && <QualityPanel report={qualityReport} />}
              </div>
            )}

            {/* Empty — generate tab */}
            {!videoUrl && !isLoading && activeTab === "generate" && (
              <div
                className="rounded-xl flex flex-col items-center justify-center gap-4 text-center"
                style={{ background: "var(--color-surface-1)", border: "1px dashed var(--color-surface-2)", minHeight: "380px" }}
              >
                <div
                  className="w-16 h-16 rounded-2xl flex items-center justify-center"
                  style={{ background: "rgba(204,120,92,0.1)", border: "1px solid rgba(204,120,92,0.2)" }}
                >
                  <Sparkles size={26} style={{ color: "var(--color-terracotta)" }} />
                </div>
                <div>
                  <p style={{ fontFamily: "'DM Serif Display', serif", fontSize: "1.15rem", color: "var(--color-parchment)", marginBottom: "0.4rem" }}>
                    Describe any math concept
                  </p>
                  <p className="text-sm max-w-xs mx-auto" style={{ color: "var(--color-muted-1)" }}>
                    Try &ldquo;Show the Fibonacci spiral&rdquo; or &ldquo;Explain eigenvalues&rdquo; and AI will animate it with narration.
                  </p>
                </div>
              </div>
            )}

            {/* Empty — history tab */}
            {!videoUrl && !isLoading && activeTab === "history" && (
              <div
                className="rounded-xl flex flex-col items-center justify-center gap-4 text-center"
                style={{ background: "var(--color-surface-1)", border: "1px dashed var(--color-surface-2)", minHeight: "380px" }}
              >
                <History size={28} style={{ color: "var(--color-surface-2)" }} />
                <p className="text-sm max-w-xs mx-auto" style={{ color: "var(--color-muted-1)" }}>
                  Click any past prompt to replay it instantly.
                </p>
              </div>
            )}

            {/* Empty — custom tab */}
            {!videoUrl && !isLoading && activeTab === "custom" && (
              <div
                className="rounded-xl flex flex-col items-center justify-center gap-3 text-center"
                style={{ background: "var(--color-surface-1)", border: "1px dashed var(--color-surface-2)", minHeight: "240px" }}
              >
                <Code2 size={24} style={{ color: "var(--color-surface-3)" }} />
                <p className="text-sm" style={{ color: "var(--color-muted-1)" }}>Write your Manim scene and click Run.</p>
              </div>
            )}
          </div>
        </div>

      </div>

      {/* Footer */}
      <footer style={{ borderTop: "1px solid var(--color-surface-2)", marginTop: "3rem" }}>
        <div className="max-w-screen-xl mx-auto px-6 py-5 flex items-center justify-between">
          <Logo />
          <p className="text-xs" style={{ color: "var(--color-muted-1)" }}>
            Built with{" "}
            <a href="https://www.manim.community" target="_blank" rel="noopener" style={{ textDecoration: "underline", color: "inherit" }}>
              Manim Community
            </a>
          </p>
        </div>
      </footer>
    </div>
  );
}
