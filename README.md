# Prologue

**Math Animation App for Teachers**  
Generate, narrate, and present animated math explanations — powered by Manim, Claude AI, and ElevenLabs.

![Prologue](https://img.shields.io/badge/stack-React%20%2B%20Manim%20%2B%20Claude-CC785C?style=flat-square)

---

## What It Does

Teachers type any math concept (e.g. "Pythagorean theorem", "Taylor series", "matrix transformations") and Prologue:

1. **Writes** a 75-second Manim animation script via Claude Sonnet
2. **Renders** it with Manim v0.20.1
3. **Narrates** it with ElevenLabs TTS (Brian voice)
4. **Syncs** audio and subtitles to the video timeline
5. **Saves** every generation to history (up to 50 entries, pin to keep forever)

There is also a **Library** of 9 pre-built concepts and a **Code editor** for writing raw Manim scenes.

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 18 + TypeScript + Vite + Tailwind CSS v3 + shadcn/ui |
| Backend | Express + TypeScript (Node 20) |
| Animation | Manim Community v0.20.1 (Python 3.12) |
| AI | Claude (`claude-sonnet-4-6` by default; override with `ANTHROPIC_MODEL`) via `@anthropic-ai/sdk` |
| TTS | ElevenLabs (`ELEVENLABS_API_KEY`); optional legacy Perplexity `pplx` SDK |
| Muxing | ffmpeg (audio/video sync, atempo speed adjustment) |

---

## Prerequisites

- **Node.js** 20+
- **Python** 3.12+
- **Manim Community** v0.20.1: `pip install manim==0.20.1`
- **ffmpeg**: `apt install ffmpeg` or `brew install ffmpeg`
- **Anthropic API key** — set `ANTHROPIC_API_KEY` in the environment or in a `.env` file at the project root (loaded automatically on server start). Optional: `ANTHROPIC_MODEL`, `ANTHROPIC_BASE_URL` (corporate gateway)

**Corporate TLS / “unable to get local issuer certificate”:** Your network may MITM HTTPS with an internal CA that Node’s built-in bundle does not trust. On **Node 22.19+**, run **`npm run dev:with-system-ca`** (sets `NODE_USE_SYSTEM_CA=1` so Node uses the OS trust store for **Claude**). That flag does **not** apply to **Python** (Manim / ElevenLabs TTS): add the same org PEM to **`.env`** as **`NODE_EXTRA_CA_CERTS=/absolute/path/to/corp-root.pem`** (loaded into the server process and inherited by `python3`), or use the other bundle vars listed under ElevenLabs below.

- **ElevenLabs (voiceover)** — set **`ELEVENLABS_API_KEY`** in `.env` (from [ElevenLabs](https://elevenlabs.io/)). Optional: **`ELEVENLABS_VOICE_ID`** (default Brian), **`ELEVENLABS_MODEL_ID`** (default `eleven_multilingual_v2`). TTS runs in **Python** against `api.elevenlabs.io`. For corporate TLS inspection, put your org root PEM in **`NODE_EXTRA_CA_CERTS`** (same as Node) or **`ELEVENLABS_CA_BUNDLE`** / **`SSL_CERT_FILE`** / **`REQUESTS_CA_BUNDLE`** — `generate_tts.py` loads the first file that exists. Last-resort dev only: **`PROLOGUE_INSECURE_TTS_SSL=1`** (disables TLS verify for ElevenLabs calls only).
- **Perplexity `pplx` SDK** (optional) — only if you use TTS **without** `ELEVENLABS_API_KEY` in an environment that provides `pplx.python.sdks.llm_api`.

---

## Setup & Running

```bash
# 1. Install dependencies
npm install

# 2. API keys — create `.env` in the project root (do not commit it), e.g.:
#    ANTHROPIC_API_KEY=sk-ant-...
#    ELEVENLABS_API_KEY=...   # required for narrated video (ElevenLabs)
#    The dev server loads `.env` on startup.

# 3a. Development
npm run dev

# 3b. Production — build then run
npm run build
ANTHROPIC_API_KEY=your_key_here node dist/index.cjs
```

The app runs on **http://localhost:4444** (override with `PORT`).

> **Note on TTS:** Voiceover uses **ElevenLabs** when `ELEVENLABS_API_KEY` is set. Without it, the app still renders video but **without** narration (unless the legacy Perplexity `pplx` SDK is available).

---

## Project Structure

```
mathviz/
├── client/
│   └── src/
│       ├── pages/
│       │   └── Home.tsx          # Main UI (video player, AI generator, history, library)
│       ├── assets/videos/        # Static library MP4s (bundled at build time)
│       └── index.css             # Global styles + Prologue color palette
├── server/
│   ├── routes.ts                 # Express API routes + LLM orchestration
│   ├── render_custom_helper.py   # Manim render script with 16-rule sanitizer
│   ├── generate_tts.py           # ElevenLabs TTS script
│   └── manim_scenes/
│       └── concepts.py           # Pre-built library scene classes
├── media/
│   ├── history/history.json      # Persistent generation history
│   ├── library/*.json            # AI-generated library entries (video + subtitles)
│   └── tts_cache/                # Cached TTS audio files
├── dist/                         # Built output (gitignored)
└── README.md
```

---

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/api/generate` | Generate animation from prompt (AI pipeline) |
| `GET` | `/api/history` | List history entries (metadata only) |
| `GET` | `/api/history/:id/video` | Fetch video + subtitles for a history entry |
| `DELETE` | `/api/history/:id` | Delete a history entry |
| `PATCH` | `/api/history/:id/pin` | Pin/unpin a history entry |
| `GET` | `/api/library/:id` | Fetch a pre-generated library entry |
| `GET` | `/api/scenes` | List available library scene IDs |
| `POST` | `/api/render` | Render a pre-built library scene |
| `POST` | `/api/render-custom` | Render raw user-written Manim code |

---

## Color Palette (Prologue Brand)

| Token | Hex | Use |
|-------|-----|-----|
| `--color-terracotta` | `#CC785C` | Primary accent, buttons |
| `--color-sand` | `#D4A27F` | Secondary warm accent |
| `--color-parchment` | `#EBDBBC` | Headings, important text |
| `--color-ink` | `#191919` | Deepest background |
| `--color-surface-1` | `#262625` | Card backgrounds |
| `--color-surface-2` | `#40403E` | Elevated surfaces, borders |
| `--color-surface-3` | `#666663` | Subtle borders |

---

## Features

- **In-page fullscreen** — click the maximize button to go fullscreen in the same tab; press Escape or click again to exit
- **Closed captions** — off by default, toggle with the CC button; subtitles are synced to the animation timeline
- **Narrated voiceover** — every AI-generated animation includes a synchronized voiceover
- **History** — last 50 generations saved; pin entries to keep them forever
- **Library** — 9 pre-built animations covering Geometry, Calculus, Algebra, Trigonometry, Linear Algebra, and Statistics
- **Code editor** — write and run raw Manim scenes directly in the browser

---

## License

MIT
