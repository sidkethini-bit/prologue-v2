# Prologue v2 — Detailed Design Document

> **Math Animation Studio** — AI-powered educational math video generation using Manim, LLM, and TTS.

---

## Table of Contents

1. [System Overview](#1-system-overview)
2. [Architecture Block Diagram](#2-architecture-block-diagram)
3. [Component Architecture](#3-component-architecture)
4. [Workflow — Interactive Pipeline](#4-workflow--interactive-pipeline)
5. [Workflow — Batch Pipeline](#5-workflow--batch-pipeline)
6. [Workflow — Agent-Assisted Pipeline](#6-workflow--agent-assisted-pipeline)
7. [API Reference](#7-api-reference)
8. [File-by-File Description](#8-file-by-file-description)
9. [Data Models & Schemas](#9-data-models--schemas)
10. [LLM Prompt Architecture](#10-llm-prompt-architecture)
11. [TTS System](#11-tts-system)
12. [Quality Validation System](#12-quality-validation-system)
13. [Audio-Video Muxing Strategy](#13-audio-video-muxing-strategy)
14. [Media Directory Structure](#14-media-directory-structure)
15. [Configuration & Environment](#15-configuration--environment)
16. [Technology Stack](#16-technology-stack)
17. [Security Considerations](#17-security-considerations)

---

## 1. System Overview

Prologue is a full-stack application that converts plain-English math prompts into narrated, animated videos. The system orchestrates three core engines:

- **LLM Engine** — Claude/GPT generates Manim Python scene code + narration script
- **Manim Engine** — Manim Community v0.20.1 renders the Python code into MP4 video
- **TTS Engine** — ElevenLabs/edge-tts/macOS `say` converts narration text to audio
- **ffmpeg** — Muxes video and audio with smart duration sync (never truncates)

Three pipeline modes exist:
1. **Interactive** — User submits prompt via web UI → real-time generation
2. **Batch** — CLI tool iterates through a prompt catalog with quality feedback loops
3. **Agent-assisted** — AI agent writes scene.py + narration.json, server handles rendering

---

## 2. Architecture Block Diagram

```mermaid
graph TB
    subgraph "Client (Browser)"
        UI[React SPA<br/>Vite + Tailwind + shadcn]
        VP[Video Player<br/>with Subtitle Overlay]
        QP[Quality Panel<br/>Score Ring + Checks]
        HIS[History Panel]
        LIB[Library Panel]
        CE[Code Editor]
    end

    subgraph "Server (Node.js / Express)"
        IDX[index.ts<br/>Express App Bootstrap]
        RT[routes.ts<br/>API Routes + LLM Orchestration]
        LLM[llm-provider.ts<br/>Anthropic / OpenAI Abstraction]
        ENV[load-env.ts<br/>.env Parser]
        VT[vite.ts<br/>Dev Server HMR]
        ST[static.ts<br/>Production Static Files]
        STR[storage.ts<br/>SQLite + Drizzle ORM]
    end

    subgraph "Python Scripts (Server-side)"
        RCH[render_custom_helper.py<br/>Sanitize + Render Custom Manim]
        RH[render_helper.py<br/>Render Pre-built Scenes]
        MR[manim_runner.py<br/>Rendering Utility Library]
        TTS[generate_tts.py<br/>Multi-backend TTS]
    end

    subgraph "Batch Pipeline"
        BG[batch-generate.ts<br/>CLI Batch Orchestrator]
        BP[batch-prompts.json<br/>100+ Prompt Catalog]
        SP[sync_pipeline.py<br/>8-Step Audio-Sync Pipeline]
    end

    subgraph "Quality & Validation Scripts"
        AP[animation_prompt.py<br/>Prompt Templates]
        BVK[batch_validate_keyframes.py<br/>Keyframe Extraction]
        SV[save_validation.py<br/>Save QC Reports]
        EF[extract_frames.py<br/>Frame Extraction]
        BC[backfill_checks.py<br/>Backfill Structural Checks]
    end

    subgraph "External Services"
        ANTH[Anthropic API<br/>Claude Sonnet/Opus]
        OAI[OpenAI API<br/>GPT-5.4 / o3]
        EL[ElevenLabs API<br/>TTS Voice Synthesis]
        EDGE[edge-tts<br/>Free Microsoft TTS]
        MANIM[Manim Community v0.20.1<br/>Math Animation Engine]
        FF[ffmpeg<br/>Audio/Video Processing]
    end

    subgraph "Storage"
        DB[(SQLite<br/>data.db)]
        MEDIA[media/<br/>Videos, Audio, Library]
    end

    UI -->|HTTP| RT
    RT --> LLM
    LLM --> ANTH
    LLM --> OAI
    RT --> RCH
    RT --> RH
    RT --> TTS
    RCH --> MANIM
    RH --> MANIM
    TTS --> EL
    TTS --> EDGE
    RT --> FF
    RT --> STR
    STR --> DB
    RT --> MEDIA
    BG -->|HTTP /api/generate| RT
    SP --> TTS
    SP --> MANIM
    SP --> FF
    SP --> MEDIA
    VP --- UI
    QP --- UI
    HIS --- UI
    LIB --- UI
    CE --- UI
    IDX --> RT
    IDX --> ENV
    IDX --> VT
    IDX --> ST
```

---

## 3. Component Architecture

### 3.1 Frontend (React SPA)

```mermaid
graph LR
    subgraph "App.tsx — Router"
        HP[HomePage]
    end

    subgraph "HomePage Components"
        AG[AIGenerator<br/>Prompt input + stage progress]
        HP2[HistoryPanel<br/>Past generations with search]
        BLP[BatchLibraryPanel<br/>Pre-generated library with filters]
        CED[CustomEditor<br/>Raw Manim code editor]
        VPLR[VideoPlayer<br/>HTML5 video + CC overlay]
        QPL[QualityPanel<br/>Score ring + expandable checks]
    end

    HP --> AG
    HP --> HP2
    HP --> BLP
    HP --> CED
    HP --> VPLR
    HP --> QPL
```

**Tab-based navigation:** Generate | History | Library | Code

The UI is a single-page app with hash-based routing (`wouter` with `useHashLocation`). The main page has a **2-column layout** (left: controls/tabs, right: video player + quality report).

### 3.2 Backend (Express Server)

```mermaid
graph TD
    REQ[Incoming Request] --> IDX[index.ts]
    IDX --> LENV[load-env.ts<br/>Parse .env]
    IDX --> EXP[Express Middleware<br/>JSON + URL encoding + Logging]
    IDX --> ROUTES[routes.ts<br/>registerRoutes]
    IDX --> VITE[vite.ts<br/>HMR in dev]
    IDX --> STATIC[static.ts<br/>Serve dist/ in prod]
    
    ROUTES --> GEN[POST /api/generate<br/>2-pass LLM + Render + TTS + Mux]
    ROUTES --> REN[POST /api/render<br/>Pre-built scene render]
    ROUTES --> CUS[POST /api/render-custom<br/>Custom code render]
    ROUTES --> VID[GET /api/video/:id<br/>Video streaming with range support]
    ROUTES --> BL[GET /api/batch-library<br/>List library entries]
    ROUTES --> HIST[GET /api/history<br/>Generation history]
    ROUTES --> MOD[GET /api/models<br/>Available LLM models]
```

---

## 4. Workflow — Interactive Pipeline

This is the primary user-facing flow when a user types a prompt in the web UI.

```mermaid
sequenceDiagram
    participant U as User (Browser)
    participant S as Express Server
    participant LLM as LLM (Claude/GPT)
    participant M as Manim
    participant T as TTS Engine
    participant F as ffmpeg
    participant V as Vision LLM

    U->>S: POST /api/generate {prompt, pacing}
    
    Note over S,LLM: Pass 1 — Animation Planning
    S->>LLM: Planning prompt → JSON blueprint
    LLM-->>S: {className, subconcepts, acts[], geometric_notes}
    
    Note over S,LLM: Pass 2 — Code Generation
    S->>LLM: System prompt + plan + feedback → JSON
    LLM-->>S: {className, code, voiceover, subtitles}
    
    Note over S,M: Step 2 — Render
    S->>M: render_custom_helper.py (sanitize + manim render)
    M-->>S: video.mp4
    
    alt Render fails
        S->>LLM: Send error + code for auto-fix
        LLM-->>S: Fixed code
        S->>M: Re-render
        M-->>S: video.mp4
    end
    
    Note over S,T: Step 3 — TTS (parallel with validation)
    par TTS Generation
        S->>T: generate_tts.py (voiceover script)
        T-->>S: audio.mp3
    and Quality Validation (if PROLOGUE_VALIDATE=1)
        S->>F: Extract 8 keyframes
        F-->>S: PNG frames
        S->>V: Vision prompt + frames
        V-->>S: QualityReport JSON
    end
    
    Note over S,F: Step 4 — Smart Mux
    S->>F: ffmpeg mux (tpad/apad/atempo)
    F-->>S: final_voiced.mp4
    
    S->>S: Save to history (JSON + SQLite)
    S-->>U: {videoData: base64, subtitleCues, qualityReport}
```

### Key Details:

1. **2-Pass LLM Architecture:**
   - Pass 1 produces a structured animation blueprint (subconcepts, 5-act breakdown, geometric notes)
   - Pass 2 uses the blueprint + massive system prompt (~3000 words of rules) to generate actual code

2. **Code Sanitization** (`sanitize_manim_code()` in render_custom_helper.py):
   - 16+ regex-based fixes for common LLM mistakes
   - `\text{}` → `\mathrm{}`, `ShowCreation` → `Create`, `get_graph()` → `plot()`
   - Font size capping at 52, buff enforcement on `next_to()`, `arrange()` spacing

3. **Auto-retry on render failure:** If Manim crashes, the error is sent back to the LLM for a single fix attempt

---

## 5. Workflow — Batch Pipeline

Used for bulk generation of a math concept library.

```mermaid
sequenceDiagram
    participant CLI as batch-generate.ts
    participant S as Server (/api/generate)
    participant SP as sync_pipeline.py

    Note over CLI: Load batch-prompts.json (100+ prompts)
    
    loop For each prompt (up to 5 retries, target score 90)
        CLI->>S: POST /api/generate {prompt, pacing, feedback}
        S-->>CLI: {videoData, qualityReport, manimCode}
        
        alt Score < 90
            CLI->>CLI: Extract deductions from qualityReport
            Note over CLI: Feed deductions as 'feedback' into next attempt
        else Score >= 90
            CLI->>CLI: Save best result
        end
    end
    
    Note over CLI: Save results to media/batch-results.json
```

### Sync Pipeline (sync_pipeline.py) — 8 Steps:

```mermaid
graph TD
    A[1. Generate TTS per segment] --> B[2. Patch D array in scene.py]
    B --> C[3. Generate silence gap files]
    C --> D[4. Build synced audio concat]
    D --> E[5. Render Manim scene]
    E --> F[6. Smart-mux video + audio]
    F --> G[7. Extract validation keyframes]
    G --> H[8. Save to batch-library + history]
```

**D[] Array Innovation:**
The scene.py uses a class-level `D = [6.432, 7.08, ...]` array where each entry is the target duration for that narration segment. The Manim code uses `self.wait(D[i] - animation_time)` to pace animations to match the narration. The pipeline patches these values with actual measured TTS durations before rendering.

---

## 6. Workflow — Agent-Assisted Pipeline

The AI agent (GitHub Copilot) generates scene.py + narration.json directly, bypassing the LLM API entirely.

```mermaid
graph LR
    A[Agent writes<br/>scene.py + narration.json] -->|Place in media/_gen_temp_ID/| B[sync_pipeline.py ID]
    B --> C[TTS per segment<br/>edge-tts / macOS say]
    C --> D[Patch D array]
    D --> E[Manim render]
    E --> F[ffmpeg smart-mux]
    F --> G[Save to<br/>batch-library]
```

**Command:** `python3 scripts/sync_pipeline.py <prompt_id>`

---

## 7. API Reference

### 7.1 Generation & Rendering

| Method | Endpoint | Description | Request Body | Response |
|--------|----------|-------------|--------------|----------|
| `POST` | `/api/generate` | Generate animation from prompt | `{prompt, pacing?, feedback?, skipTts?, ttsBackend?, llmProvider?, llmModel?}` | `{videoData, className, key, hasVoiceover, subtitleCues[], qualityReport?, voiceoverNote?}` |
| `POST` | `/api/render` | Render pre-built scene | `{conceptId}` | `{videoUrl}` |
| `POST` | `/api/render-custom` | Render custom Manim code | `{code, className}` | `{videoUrl}` |

### 7.2 Video Serving

| Method | Endpoint | Description | Notes |
|--------|----------|-------------|-------|
| `GET` | `/api/video/:conceptId` | Stream pre-built video | Supports HTTP Range headers for seeking |
| `GET` | `/api/video-custom/:key` | Stream custom render video | |
| `GET` | `/api/batch-library/:id/video` | Stream batch library video | |
| `GET` | `/api/history/:id/video` | Stream history video + subtitles | Returns `{videoData, subtitleCues}` |

### 7.3 Library & History

| Method | Endpoint | Description | Response |
|--------|----------|-------------|----------|
| `GET` | `/api/batch-library` | List all batch library entries | `[{id, promptId, topic, prompt, score, overall, durationSecs, className, hasVideo, subtitleCues[], qualityReport?}]` |
| `GET` | `/api/library/:id` | Get pre-generated library entry | `{videoData, subtitleCues, hasVoiceover, prompt}` |
| `GET` | `/api/history` | List generation history | `[{id, prompt, className, hasVoiceover, createdAt, pinned, durationSecs, subtitleCues[], qualityReport?}]` |
| `DELETE` | `/api/history/:id` | Delete history entry | |
| `PATCH` | `/api/history/:id/pin` | Pin/unpin history entry | `{pinned: boolean}` |

### 7.4 Configuration

| Method | Endpoint | Description | Response |
|--------|----------|-------------|----------|
| `GET` | `/api/models` | Available LLM models + current | `{models: [{provider, model, label}], current: {provider, model}}` |
| `GET` | `/api/scenes` | Pre-built scene registry | `[{id, className, title, description, category, level}]` |

---

## 8. File-by-File Description

### 8.1 Server Files (`server/`)

| File | Lines | Description |
|------|-------|-------------|
| **index.ts** | ~80 | Express app bootstrap. Loads env, sets up JSON parsing, request logging, error handling, and Vite HMR (dev) or static serving (prod). Starts HTTP server on `PORT` (default 4444). |
| **routes.ts** | ~1544 | **Core orchestration file.** Contains all API route handlers, the 2-pass LLM generation pipeline, Manim rendering via Python subprocess, TTS generation, ffmpeg audio-video muxing, quality validation with vision LLM, history management (JSON-file based), and all video streaming endpoints with HTTP range support. Also contains the massive LLM system prompt (~3000 words) with animation rules. |
| **llm-provider.ts** | ~290 | LLM abstraction layer. Supports Anthropic (Claude) and OpenAI (GPT) with streaming for Anthropic and standard completion for OpenAI. Handles config resolution from env vars, model enumeration, vision API (for keyframe validation), and detailed error diagnostics (TLS certificate issues, network errors). |
| **load-env.ts** | ~35 | Minimal `.env` file parser. Supports `export` prefix, single/double-quoted values. Loads at import time (side-effect), never overrides existing env vars. |
| **storage.ts** | ~35 | SQLite storage via Drizzle ORM + better-sqlite3. Single `render_history` table tracking concept renders. Provides `addHistory()` and `getHistory()` (last 20 entries). |
| **vite.ts** | ~50 | Development-mode Vite integration. Sets up HMR middleware with custom WebSocket path (`/vite-hmr`), serves `client/index.html` with cache-busting query params. |
| **static.ts** | ~20 | Production static file serving. Serves the built `dist/` directory with SPA fallback to `index.html`. |
| **batch-generate.ts** | ~552 | CLI batch generation orchestrator. Loads prompts from `batch-prompts.json`, runs them through `/api/generate` with a quality feedback loop (up to 5 retries, target score 90). Supports `--workers N` for parallel generation, `--first-per-topic`, `--ids`, `--tts`, `--reuse-feedback`. Saves results to `media/batch-results.json`. |
| **batch-prompts.json** | — | Catalog of 100+ math animation prompts organized by topic: Foundations, Number Systems, Arithmetic, Elementary Math, Algebra, Geometry, Trigonometry, Calculus, Statistics, Linear Algebra, etc. Each entry: `{id, topic, prompt}`. |
| **generate_tts.py** | ~405 | Multi-backend TTS generator. Priority: ElevenLabs (premium) → edge-tts (free) → pplx SDK (internal) → macOS `say` (last resort). Features: content-hash caching in `media/tts_cache/`, SSML pause injection (ellipses → `<break time="0.6s"/>`), long-script chunking at 4200 chars with ffmpeg concatenation, instructor/standard pacing modes, configurable SSL for corporate networks. |
| **render_custom_helper.py** | ~214 | Custom Manim scene renderer. Decodes base64 code from CLI args, applies `sanitize_manim_code()` (16 regex-based fixes for AI-generated mistakes), writes to temp file, runs `manim -qm`, caches by MD5 hash. |
| **render_helper.py** | ~48 | Pre-built scene renderer. Renders named scenes from `manim_scenes/concepts.py`. Simple subprocess wrapper that runs manim and returns the MP4 path. |
| **manim_runner.py** | ~115 | Manim rendering utility library. Provides `render_scene()` and `render_custom()` functions with hash-based caching, timeout handling, and structured error returns. |
| **generate_library.sh** | — | Shell script for generating the pre-built scene library. |
| **manim_scenes/** | — | Directory containing pre-built Manim scene classes (Pythagorean theorem, unit circle, derivatives, etc.). |

### 8.2 Client Files (`client/src/`)

| File | Lines | Description |
|------|-------|-------------|
| **main.tsx** | ~8 | React app entry point. Sets up hash-based routing fallback and mounts `<App />`. |
| **App.tsx** | ~20 | Root component. Sets up QueryClientProvider (react-query), wouter Router with hash location, and global Toaster for notifications. Single route: `/` → `HomePage`. |
| **pages/Home.tsx** | ~1449 | **Main application page.** Contains all major UI components: `Logo`, `VideoPlayer` (with subtitle overlay and CC toggle), `ScoreRing` + `ScoreBar` + `QualityPanel` (expandable quality report with deductions), `CustomEditor` (Manim code editor with syntax-highlighted textarea), `HistoryPanel` (searchable list with pin/delete/play), `BatchLibraryPanel` (topic-filtered library with inline score expansion), `AIGenerator` (prompt input with library autocomplete, pacing toggle, 3-stage progress indicator, stop button), and the main `HomePage` layout (2-column grid, tab navigation). |
| **pages/not-found.tsx** | — | 404 page component. |
| **lib/queryClient.ts** | ~55 | TanStack React Query client config. Provides `apiRequest()` helper for mutations and `getQueryFn()` factory for queries. Configured with no auto-refetch, infinite stale time, and no retry. |
| **lib/utils.ts** | — | Utility functions (class name merging via `clsx` + `tailwind-merge`). |
| **hooks/use-toast.ts** | — | Toast notification hook (shadcn pattern). |
| **hooks/use-mobile.tsx** | — | Mobile breakpoint detection hook. |
| **components/ui/** | — | shadcn/ui component library (Accordion, Button, Dialog, Tabs, etc.). |
| **index.css** | — | Global styles: CSS custom properties for the warm parchment/terracotta design system, subtitle overlay styles, spinner animation. |

### 8.3 Script Files (`scripts/`)

| File | Lines | Description |
|------|-------|-------------|
| **sync_pipeline.py** | ~802 | **Complete batch rendering pipeline.** 8-step orchestrator: (1) TTS per narration segment, (2) patch D[] array with actual durations, (3) generate silence gap files, (4) concatenate segments + silence into full audio, (5) render Manim scene, (6) smart-mux video + audio (tpad/apad/atempo), (7) extract validation keyframes, (8) save to batch-library + history. Also contains structural quality checks (`_build_checks()`) and overlap risk estimation. |
| **animation_prompt.py** | ~522 | **Canonical prompt templates.** Python module containing all the LLM prompt fragments used by routes.ts, organized as composable constants: `DURATION_GUIDANCE_*`, `FIVE_ACT_STRUCTURE_*`, `LAYOUT_RULES`, `VISIBILITY_RULES`, `GEOMETRIC_RULES`, `GEOMETRY_CONCEPT_RULES`, `ENDING_RULES`, `MANIM_TECHNICAL_RULES`, `VOICEOVER_RULES_*`, `COMPLETENESS_RULES`. Provides `get_system_prompt()`, `get_planning_prompt()`, `get_user_prompt()`, and `get_fix_prompt()` functions. Also loads concept-specific enrichments from `geometry_enrichments.json`. |
| **batch_validate_keyframes.py** | ~113 | Bulk keyframe extraction for validation. Extracts 8 evenly-spaced PNG frames from batch-library videos using ffmpeg. Supports topic filtering (`python3 batch_validate_keyframes.py geometry`) and ID filtering (`--ids 26,27`). Saves to `<entry>/frames/`. |
| **save_validation.py** | ~84 | Saves agent-produced visual quality reports into `metadata.json` and `history.json`. CLI: `python3 save_validation.py <prompt_id> '<json_report>'`. Updates the score, overall, and checks array. |
| **extract_frames.py** | ~74 | Single-entry keyframe extraction. Extracts N frames from a specific batch-library entry's `animation.mp4` using ffmpeg. Prints paths for agent inspection. |
| **backfill_checks.py** | ~374 | Retroactive quality check generator. Generates structural-only quality checks (no vision model) for all batch-library entries that lack them. Performs heuristic overlap detection via regex analysis of scene.py code (simultaneous Write/Create count, small buff values, Y-position clustering). Updates both `metadata.json` and `history.json`. |
| **geometry_enrichments.json** | — | Concept-specific guidance overrides for geometry prompts, loaded by `animation_prompt.py` to provide hard-won lessons from validation failures. |

### 8.4 Configuration Files (Root)

| File | Description |
|------|-------------|
| **package.json** | Node.js project config. Scripts: `dev`, `dev:with-system-ca`, `build`, `start`, `check`, `db:push`. Key deps: `@anthropic-ai/sdk`, `openai`, `express`, `drizzle-orm`, `better-sqlite3`, React + Tailwind + shadcn ecosystem. |
| **tsconfig.json** | TypeScript config with path aliases (`@/` → `client/src/`, `@shared/` → shared/). |
| **vite.config.ts** | Vite build config for the React frontend. |
| **tailwind.config.ts** | Tailwind CSS config with custom design tokens. |
| **postcss.config.js** | PostCSS with Tailwind and autoprefixer. |

---

## 9. Data Models & Schemas

### 9.1 LLM Generation Output

```typescript
interface LLMOutput {
  className: string;         // PascalCase, e.g., "PythagoreanTheoremScene"
  code: string;              // Full Manim Python class body
  voiceover: string;         // Complete narration script in plain English
  subtitles: SubtitleCue[];  // Timed subtitle entries
}

interface SubtitleCue {
  start: number;  // seconds from video start
  end: number;    // seconds from video start
  text: string;   // subtitle text (8-12 words)
}
```

### 9.2 Quality Report

```typescript
interface QualityReport {
  score: number;                        // 0-100
  overall: "pass" | "warn" | "fail";    // pass ≥ 75, warn ≥ 50, fail < 50
  checks: QualityCheck[];
}

interface QualityCheck {
  name: string;                         // e.g., "Concept Accuracy"
  score: number;                        // points awarded
  maxPoints: number;                    // maximum possible
  status: "pass" | "warn" | "fail";     // pass ≥ 80% of max
  deductions: string[];                 // specific issues found
  note: string;                         // one-sentence summary
}
```

### 9.3 Narration JSON (Batch Pipeline)

```json
{
  "segments": [
    "Slope is the steepness of a line...",
    "A horizontal line is perfectly flat..."
  ],
  "silence_after": {
    "0": 0.65,
    "1": 0.65
  }
}
```

### 9.4 Scene.py Structure (Batch Pipeline)

```python
from manim import *

class SlopeSteepnessScene(Scene):
    D = [6.432, 7.08, 4.2]  # Segment durations (patched by pipeline)

    def construct(self):
        d = self.D
        S = {"0": 0.65, "1": 0.65}  # Silence durations

        # ACT 1 — Introduction
        title = Text("Slope", font_size=44, color=GOLD).to_edge(UP)
        self.play(Write(title))
        self.wait(d[0] - 1.8)
        self.play(FadeOut(title), run_time=S["0"])

        # ... ACT 2-5 ...
```

### 9.5 Batch Library Metadata

```json
{
  "promptId": 285,
  "topic": "Algebra",
  "prompt": "Show the slope of a line...",
  "className": "SlopeSteepnessScene",
  "score": 90,
  "overall": "pass",
  "durationSecs": 65,
  "hasVoiceover": true,
  "audioSync": "per-segment",
  "audioSegments": 8,
  "ttsBackend": "edge-tts (en-US-GuyNeural, rate=-15%)",
  "checks": [ ... ],
  "savedAt": "2026-06-12T00:00:00.000Z"
}
```

### 9.6 History Entry

```json
{
  "id": "ai_SlopeSteepnessScene_synced_1718150400000",
  "prompt": "Show the slope of a line...",
  "className": "SlopeSteepnessScene",
  "hasVoiceover": true,
  "createdAt": "2026-06-12T00:00:00.000Z",
  "subtitleCues": [{"start": 0, "end": 4, "text": "..."}],
  "pinned": false,
  "durationSecs": 65,
  "qualityReport": {"overall": "pass", "score": 90, "checks": [...]},
  "batchLibraryRef": "285-algebra"
}
```

### 9.7 SQLite Schema

```sql
CREATE TABLE render_history (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  concept_id TEXT NOT NULL,
  title TEXT NOT NULL,
  rendered_at TEXT NOT NULL
);
```

---

## 10. LLM Prompt Architecture

### 10.1 Two-Pass Strategy

```mermaid
graph LR
    P[User Prompt] --> P1[Pass 1: Planning]
    P1 --> PLAN[Animation Blueprint JSON]
    PLAN --> P2[Pass 2: Code Generation]
    FB[Quality Feedback<br/>from prior attempt] -.-> P2
    P2 --> OUT[className + code + voiceover + subtitles]
```

### 10.2 System Prompt Components (assembled in routes.ts & animation_prompt.py)

| Component | Purpose | Key Rules |
|-----------|---------|-----------|
| **Duration Guidance** | Controls animation length | Instructor: 60-180s at ~1.4 wps; Standard: 45-120s at ~2.2 wps |
| **5-Act Structure** | Enforces pedagogical flow | Introduction (10%) → Build Intuition (25%) → Core Animation (35%) → Formula/Summary (15%) → Conclusion (15%) |
| **Layout Rules** | Prevents overlaps | 3-zone system: Zone A (y 3.0-4.0, title), Zone B (y -1.5-2.5, visuals), Zone C (y -4.0 to -2.0, explanations) |
| **Visibility Rules** | Ensures readability | Font size minimums (22+), MathTex max 30 chars, text wrapping at 40 chars, label buff ≥ 0.3 |
| **Geometric Precision** | Prevents inaccuracy | Compute positions mathematically via np.array, never eyeball. Scale before positioning. |
| **Geometry Concept Rules** | Hard-won validation lessons | Right triangle rules (theta at acute angle, hypotenuse opposite 90°), circle theorems, conic sections, triangle centers |
| **Ending Rules** | Prevents abrupt cutoff | Final self.wait(5)+, keep diagram visible during takeaway, narration ends 3s before animation |
| **Manim Technical Rules** | v0.20.1 compatibility | 12 rules: no ThreeDScene, Create() not ShowCreation, no always_redraw, etc. |
| **Voiceover Rules** | Natural narration style | Instructor: warm tutoring session, contractions, rhetorical questions, varied sentence length. Standard: concise, 15-year-old audience |
| **Completeness Rules** | Full topic coverage | Every prompt keyword must have a visual moment, no skipped sub-concepts |

### 10.3 Feedback Loop

When a quality validation score is below target (90 in batch mode), the specific deduction strings are injected verbatim into the next generation's prompt under "CRITICAL FIXES REQUIRED". This creates a targeted improvement loop where each retry addresses specific identified issues.

---

## 11. TTS System

### 11.1 Backend Priority

```mermaid
graph TD
    A{PROLOGUE_TTS_BACKEND set?} -->|elevenlabs| E[ElevenLabs API]
    A -->|edge| ED[edge-tts]
    A -->|macos| M[macOS say]
    A -->|auto / not set| B{ELEVENLABS_API_KEY?}
    B -->|Yes| E
    B -->|No| C{edge-tts installed?}
    C -->|Yes| ED
    C -->|No| D{macOS?}
    D -->|Yes| M
    D -->|No| FAIL[Error: No backend]
```

### 11.2 ElevenLabs Configuration

| Parameter | Instructor Mode | Standard Mode |
|-----------|----------------|---------------|
| Voice | Brian (nPczCjzI2devNBz1zQrb) | Brian |
| Model | eleven_multilingual_v2 | eleven_multilingual_v2 |
| Stability | 0.38 | 0.50 |
| Similarity Boost | 0.82 | 0.75 |
| Style | 0.42 | 0.30 |
| Speed | 0.82 | 1.0 |

### 11.3 Pause Injection

Before sending to ElevenLabs, the narration text is pre-processed:
- `...` (ellipses) → `<break time="0.6s" />`
- `—` (em-dash) → `<break time="0.35s" />`
- `? ` (question + space) → `? <break time="0.4s" />`

### 11.4 Chunking

Scripts over 4200 characters are split at sentence boundaries and synthesized as separate requests, then concatenated with ffmpeg (`-f concat -c copy`).

### 11.5 Caching

All TTS output is cached by content hash + pacing mode in `media/tts_cache/{hash}.mp3`.

---

## 12. Quality Validation System

### 12.1 Vision-Based Validation (Interactive Pipeline)

Triggered when `PROLOGUE_VALIDATE=1`. Extracts 8 keyframes from the rendered video, sends them to a vision LLM with a detailed scoring rubric.

| Criterion | Max Points | What It Checks |
|-----------|-----------|----------------|
| **Concept Accuracy** | 40 | Math correctness, formulas, geometric constructions |
| **Geometric & Visual Construction** | 20 | Shape quality, proportions, smoothness |
| **Layout & Readability** | 15 | Text/shape overlaps per frame, clutter, edge cutoff |
| **Ending & Pacing** | 15 | Proper conclusion, diagram visible during takeaway |
| **Completeness** | 10 | Full topic coverage matching prompt |
| **Voiceover-Animation Sync** | 15 | Narration matches visuals (only with TTS) |

**Scoring:** Without voiceover: /100. With voiceover: /115, normalized to /100.

**Thresholds:** Pass ≥ 75, Warn ≥ 50, Fail < 50.

### 12.2 Structural Validation (Batch Pipeline)

`sync_pipeline.py` and `backfill_checks.py` perform static code analysis:
- Count `self.play()` calls (animation complexity)
- Detect overlap risk (simultaneous Write/Create count, small buff values, Y-position clustering)
- Measure audio/video drift
- Assess segment count for completeness

### 12.3 Agent Visual Validation (Manual)

```bash
# Step 1: Extract keyframes
python3 scripts/extract_frames.py 285

# Step 2: Agent inspects frames visually and produces QualityReport JSON

# Step 3: Save report
python3 scripts/save_validation.py 285 '{"score":85,"overall":"pass","checks":[...]}'
```

---

## 13. Audio-Video Muxing Strategy

The smart mux logic (identical in routes.ts and sync_pipeline.py) **never uses `-shortest`**, which would chop content:

```mermaid
graph TD
    A[Measure video_dur & audio_dur] --> B{audio/video ratio}
    B -->|0.93 - 1.10| C[Light atempo adjustment<br/>+ apad silence padding]
    B -->|> 1.10| D[tpad: freeze last video frame<br/>to extend video duration]
    B -->|< 0.93| E[apad: pad audio<br/>with silence]
    C --> F[ffmpeg mux]
    D --> F
    E --> F
    F --> G[Output duration = max of both streams]
```

**ffmpeg command template:**
```bash
ffmpeg -y -i video.mp4 -i audio.mp3 \
  [-vf "tpad=stop_mode=clone:stop_duration=N"] \
  -c:v copy|libx264 \
  -c:a aac \
  -map 0:v:0 -map 1:a:0 \
  [-af "atempo=X,apad"] \
  -t <max_duration> \
  output.mp4
```

---

## 14. Media Directory Structure

```
media/
├── batch-library/                   # Generated animation library
│   ├── 01-foundations/
│   │   ├── animation.mp4            # Final muxed video
│   │   ├── scene.py                 # Manim source code
│   │   ├── metadata.json            # Score, checks, prompt, etc.
│   │   └── frames/                  # Validation keyframes
│   │       ├── frame_01.png
│   │       └── frame_08.png
│   ├── 02-foundations/
│   └── ...
│
├── batch-results.json               # Batch run summary
│
├── _gen_temp/                       # Default temp dir for sync_pipeline
│   ├── scene.py                     # Manim scene (input)
│   ├── narration.json               # Narration segments (input)
│   └── segments/                    # TTS audio segments
│       ├── seg_00.mp3
│       └── silence_0.65.mp3
│
├── _gen_temp_{id}/                  # Per-prompt temp dirs
│   ├── scene.py
│   ├── narration.json
│   ├── synced_concat.txt
│   ├── segments/
│   └── output/                      # Manim render output
│
├── custom_{hash}/                   # Interactive custom renders
│   └── videos/.../ClassName.mp4
│
├── history/
│   └── history.json                 # Generation history (JSON array)
│
├── tts_cache/                       # Cached TTS audio by content hash
│   └── {hash}.mp3
│
├── Tex/                             # LaTeX compilation cache (Manim)
│
└── {conceptId}/                     # Pre-built scene renders
    └── videos/.../SceneName.mp4
```

---

## 15. Configuration & Environment

### 15.1 Environment Variables

| Variable | Default | Required | Description |
|----------|---------|----------|-------------|
| **LLM Configuration** | | | |
| `ANTHROPIC_API_KEY` | — | One of these | Anthropic API key for Claude |
| `OPENAI_API_KEY` | — | required | OpenAI API key for GPT |
| `PROLOGUE_LLM_PROVIDER` | auto | No | Force `anthropic` or `openai` |
| `ANTHROPIC_MODEL` | `claude-sonnet-4-20250514` | No | Override Claude model |
| `OPENAI_MODEL` | `gpt-5.4` | No | Override GPT model |
| **TTS Configuration** | | | |
| `PROLOGUE_TTS_BACKEND` | auto | No | `elevenlabs`, `edge`, `macos`, or `auto` |
| `PROLOGUE_TTS_ENABLED` | `1` | No | Set `0` to skip voiceover entirely |
| `PROLOGUE_TTS_PACING` | `instructor` | No | `instructor` (1.4 wps) or `standard` (2.2 wps) |
| `ELEVENLABS_API_KEY` | — | No | ElevenLabs premium TTS |
| `ELEVENLABS_VOICE_ID` | `nPczCjzI2devNBz1zQrb` | No | Override voice (default: Brian) |
| `ELEVENLABS_MODEL_ID` | `eleven_multilingual_v2` | No | Override TTS model |
| `EDGE_TTS_VOICE` | `en-US-GuyNeural` | No | Override edge-tts voice |
| `EDGE_TTS_RATE` | `-15%` (instructor) | No | Override edge-tts speed |
| **Server Configuration** | | | |
| `PORT` | `4444` | No | Server port |
| `NODE_ENV` | — | No | `development` or `production` |
| `PROLOGUE_VALIDATE` | `0` | No | Set `1` for vision-based QC |
| **TLS / Network** | | | |
| `NODE_USE_SYSTEM_CA` | — | No | Node 22.19+ uses OS trust store |
| `NODE_EXTRA_CA_CERTS` | — | No | Path to custom CA PEM |
| `NODE_TLS_REJECT_UNAUTHORIZED` | — | No | Set `0` to disable TLS verify (dev only) |
| `PROLOGUE_INSECURE_TTS_SSL` | — | No | Disable TLS for TTS only |
| **Batch Configuration** | | | |
| `BATCH_API_BASE` | `http://localhost:4444` | No | Server URL for batch generator |
| `BATCH_WORKERS` | `1` | No | Parallel workers for batch |
| `PROLOGUE_KEEP_TEMP` | — | No | Set `1` to keep temp files |

### 15.2 Model Availability

When `ANTHROPIC_API_KEY` is set:
- Claude Sonnet 4, Claude Opus 4, Claude 3.5 Haiku

When `OPENAI_API_KEY` is set:
- GPT-5.4, GPT-5.4 Mini, GPT-5.4 Nano, o3, o4-mini, GPT-4.1

---

## 16. Technology Stack

### 16.1 Runtime

| Component | Technology | Version |
|-----------|-----------|---------|
| Server Runtime | Node.js | 20+ |
| TypeScript Executor | tsx | — |
| Python Runtime | Python | 3.12+ |
| Animation Engine | Manim Community | 0.20.1 |
| Media Processing | ffmpeg | — |

### 16.2 Backend

| Library | Purpose |
|---------|---------|
| Express | HTTP server |
| @anthropic-ai/sdk | Claude API client |
| openai | OpenAI API client |
| better-sqlite3 | SQLite database |
| drizzle-orm | SQL query builder |

### 16.3 Frontend

| Library | Purpose |
|---------|---------|
| React 18 | UI framework |
| Vite | Build tool + dev server |
| Tailwind CSS | Utility-first styling |
| shadcn/ui + Radix | UI component library |
| TanStack React Query | Server state management |
| wouter | Lightweight router |
| lucide-react | Icon library |

### 16.4 Python Dependencies

| Library | Purpose |
|---------|---------|
| manim 0.20.1 | Math animation rendering |
| edge-tts | Free Microsoft TTS |
| numpy | Mathematical computation (via Manim) |

---

## 17. Security Considerations

1. **API Keys:** Stored in `.env` (gitignored), loaded at startup, never exposed to the client
2. **Code Execution:** LLM-generated Python code is executed in a subprocess with timeout limits (180s for custom renders, 120s for pre-built)
3. **Input Sanitization:** `sanitize_manim_code()` applies 16+ regex-based fixes, capping font sizes, fixing APIs — but this is for correctness, not security
4. **File System:** Media files are served from a fixed `media/` directory; no path traversal via Express static serving
5. **Video Streaming:** HTTP Range header support for seeking, but only serves files from known directories
6. **TLS:** Multiple configuration options for corporate SSL inspection environments (custom CA bundles, system CA store)
7. **No Authentication:** The app is designed for local/trusted network use. No user authentication or authorization
8. **Subprocess Security:** Python scripts are invoked with fixed arguments (base64-encoded data, class names); no shell interpolation

---

*Generated from codebase analysis on 2026-06-12. Total source: ~6,300 lines across 13 core files.*
