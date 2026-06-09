# Prologue v2

**Math animation app for teachers** — generate, narrate, and present animated math explanations powered by Manim, Claude/OpenAI, and TTS.

![Prologue](https://img.shields.io/badge/stack-React%20%2B%20Manim%20%2B%20Claude-CC785C?style=flat-square)

---

## Quick start

```bash
# 1. Install dependencies
npm install
pip install manim==0.20.1 edge-tts

# 2. Configure API keys (never commit .env)
cp .env.example .env
# Edit .env — at minimum set ANTHROPIC_API_KEY

# 3. Start the dev server
npm run dev
```

Open **http://localhost:4444** in your browser.

---

## What it does

Type any math concept (e.g. "Pythagorean theorem", "circle tangent theorems") and Prologue:

1. **Plans** the animation with an LLM (Claude or OpenAI)
2. **Writes** Manim Python code
3. **Renders** the animation with Manim v0.20.1
4. **Narrates** it with TTS (ElevenLabs, edge-tts, or macOS `say`)
5. **Syncs** audio and subtitles to the video timeline
6. **Validates** quality with optional Claude Vision keyframe review
7. **Saves** generations to history and a batch library

---

## Prerequisites

| Requirement | Install |
|-------------|---------|
| Node.js 20+ | `node --version` |
| Python 3.12+ | `python3 --version` |
| Manim Community 0.20.1 | `pip install manim==0.20.1` |
| ffmpeg | `brew install ffmpeg` or `apt install ffmpeg` |
| edge-tts (free TTS) | `pip install edge-tts` |

**API keys** (in `.env`, not committed):

- `ANTHROPIC_API_KEY` — required for AI generation (or use `OPENAI_API_KEY`)
- `ELEVENLABS_API_KEY` — optional; higher-quality voiceover (otherwise uses edge-tts)

---

## Running the server

```bash
# Standard dev server (port 4444)
npm run dev

# Use OS certificate store (corporate networks / Node 22.19+)
npm run dev:with-system-ca

# Enable visual quality validation on generated animations
PROLOGUE_VALIDATE=1 npm run dev

# Bypass TLS certificate verification (local dev only — insecure)
NODE_TLS_REJECT_UNAUTHORIZED=0 npm run dev
```

**Production:**

```bash
npm run build
ANTHROPIC_API_KEY=your_key node dist/index.cjs
```

Override port with `PORT=3000 npm run dev`.

---

## Environment variables

| Variable | Default | Description |
|----------|---------|-------------|
| `ANTHROPIC_API_KEY` | — | Anthropic API key for LLM generation |
| `OPENAI_API_KEY` | — | OpenAI API key (alternative LLM) |
| `PROLOGUE_LLM_PROVIDER` | auto | `anthropic` or `openai` |
| `ANTHROPIC_MODEL` | `claude-sonnet-4-6` | Claude model name |
| `PROLOGUE_TTS_BACKEND` | auto | `elevenlabs`, `edge`, `macos`, or `auto` |
| `ELEVENLABS_API_KEY` | — | ElevenLabs TTS key |
| `PROLOGUE_VALIDATE` | `0` | Set `1` to run vision-based QC |
| `PROLOGUE_TTS_ENABLED` | `1` | Set `0` to skip voiceover |
| `PORT` | `4444` | Server port |
| `BATCH_API_BASE` | `http://localhost:4444` | URL for batch generator |

See `.env.example` for the full list.

---

## Using the web UI

1. Start the server (`npm run dev`)
2. Open http://localhost:4444
3. Enter a math prompt in the generator (e.g. "Show the quadratic formula")
4. Wait for render + optional narration (can take 1–3 minutes)
5. Play the video; toggle closed captions with the CC button
6. Browse **History** for past generations or **Library** for pre-built concepts
7. Use the **Code editor** to write and run raw Manim scenes

---

## Batch generation (CLI)

Generate many animations from `server/batch-prompts.json`:

```bash
# Terminal 1 — start server with validation
PROLOGUE_VALIDATE=1 npm run dev

# Terminal 2 — run batch generator
npx tsx server/batch-generate.ts --first-per-topic
npx tsx server/batch-generate.ts --ids 251,252
npx tsx server/batch-generate.ts --workers 2 --tts
```

Options: `--ids`, `--first-per-topic`, `--workers N`, `--tts`, `--reuse-feedback`.

---

## Sync pipeline (Python)

For pre-generated `scene.py` + `narration.json` in a temp folder:

```bash
python3 scripts/sync_pipeline.py 251
```

This runs TTS, patches timing, renders Manim, muxes audio, extracts validation keyframes, and saves to `media/batch-library/`.

**Visual validation workflow:**

```bash
# Extract keyframes for inspection
python3 scripts/batch_validate_keyframes.py --ids 251,252

# Save an agent-produced quality report
python3 scripts/save_validation.py 251 '{"score":68,"overall":"warn","checks":[...]}'
```

---

## Project structure

```
prologue-v2/
├── client/src/          # React UI (Vite + Tailwind + shadcn)
├── server/
│   ├── routes.ts        # Express API + LLM orchestration
│   ├── batch-generate.ts
│   ├── generate_tts.py
│   └── render_custom_helper.py
├── scripts/
│   ├── animation_prompt.py   # LLM prompt templates
│   ├── sync_pipeline.py      # Batch render + TTS pipeline
│   └── batch_validate_keyframes.py
├── media/
│   ├── batch-library/   # Generated animations (scene.py + metadata)
│   └── history/         # User generation history (gitignored)
├── .env.example         # Template — copy to .env
└── README.md
```

---

## API endpoints

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/api/generate` | Generate animation from prompt |
| `GET` | `/api/batch-library` | List batch library entries |
| `GET` | `/api/history` | List generation history |
| `GET` | `/api/history/:id/video` | Fetch video + subtitles |
| `POST` | `/api/render-custom` | Render raw Manim code |
| `GET` | `/api/scenes` | List pre-built library scenes |

---

## Corporate TLS / certificate issues

If you see `unable to get local issuer certificate`:

1. Try `npm run dev:with-system-ca` (Node 22.19+)
2. Add your org root CA: `NODE_EXTRA_CA_CERTS=/path/to/corp.pem` in `.env`
3. Last resort (dev only): `NODE_TLS_REJECT_UNAUTHORIZED=0 npm run dev`

For Python TTS/Manim TLS, use `NODE_EXTRA_CA_CERTS` or `ELEVENLABS_CA_BUNDLE` in `.env`.

---

## Security notes

- **Never commit `.env`** — it is gitignored. Use `.env.example` as a template.
- Do not use `NODE_TLS_REJECT_UNAUTHORIZED=0` in production.
- API keys are read from environment variables only; no secrets are stored in source code.

---

## License

MIT
