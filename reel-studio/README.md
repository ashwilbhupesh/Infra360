# Ashwillpower Reel Studio: an AI agent company that makes your reels

You give it a phone recording (or just a topic). A team of AI agents gives you back a finished Instagram reel:
watermark removed, pauses cut, motion graphics synced to your words, sources credited, plus a normal and a
1.1× version.

## How to use it

In a Claude Code session on this repo, upload your recording and type:

```
/reel Zameen lene se pehle 10 checks — checklist format
```

That's it. The Coordinator runs the team and sends you both videos.

- **Feedback:** reply in plain words, for example "Asli maalik pe screen khaali hai". The feedback loop fixes
  it and the Memory agent remembers it for every future reel.
- **Progress:** ask "status?" and the Coordinator shows you the live dashboard (`bus.py status <run>`).
- **No recording yet:** say `/reel <topic>` and you get a script plus a text-only preview to record against.

## The org chart

```mermaid
flowchart TB
  IN["INPUT<br/>recording + goal"] --> CO
  CO["SWARM COORDINATOR<br/>/reel skill: routes, delegates,<br/>tracks state, talks to you"]
  CO -- task delegation --> PL & RE & ED & DE & VA & ME
  subgraph TEAM["AGENTS (.claude/agents/)"]
    PL["PLANNER<br/>hook, points,<br/>graphic per line,<br/>punchlines"]
    RE["RESEARCHER<br/>fact-check, licensed<br/>images, CREDITS"]
    ED["EDITOR<br/>watermark, first frame,<br/>transcript, cut pauses"]
    DE["DESIGNER<br/>motion graphics,<br/>word-synced build"]
    VA["VALIDATOR<br/>quality gate vs<br/>brand rules + QA"]
    ME["MEMORY<br/>learns your feedback,<br/>reel log"]
  end
  PL & RE & ED & DE & VA & ME <-. events .-> BUS
  BUS["MESSAGE BUS<br/>runs/&lt;run&gt;/events.jsonl (append-only)"]
  BUS <-. read/write .-> SH
  subgraph SH["SHARED CONTEXT / MEMORY"]
    S1["state.json<br/>shared state"]
    S2["rec/ transcript +<br/>phrases (timings)"]
    S3["memory/brand.md<br/>memory/tech-notes.md"]
    S4["artifacts<br/>plan, build.py, mp4s"]
  end
  SH --> OUT["OUTPUT<br/>video/&lt;slug&gt;/ FINAL + 1.1x<br/>SCRIPT, CREDITS"]
  CO -. telemetry .-> OBS["OBSERVABILITY<br/>bus.py status: agents,<br/>metrics, events, alerts"]
  DE & ED & RE --> EXT["EXTERNAL TOOLS<br/>ffmpeg, Whisper (offline),<br/>HyperFrames + GSAP,<br/>Openverse / Commons"]
```

| Role in the diagram | Here | What it does |
|---|---|---|
| Swarm Coordinator | `.claude/skills/reel/SKILL.md` | Intake, routing, gates, render, delivery, the feedback loop |
| Routing | Routing table in the Coordinator | Sends each problem to the right agent |
| Planner | `.claude/agents/reel-planner.md` | Edit plan: hook, one literal graphic per spoken line, punchlines, CTA |
| Research | `.claude/agents/reel-researcher.md` | Fact-checks, finds commercially licensed images, writes CREDITS |
| Execution (footage) | `.claude/agents/reel-editor.md` | Removes the watermark, picks an eyes-open first frame, transcribes, cuts pauses and dropped lines |
| Execution (graphics) | `.claude/agents/reel-designer.md` | Writes `build.py` and animates on your words; previews with snapshots |
| Validator | `.claude/agents/reel-validator.md` | Checks against brand rules + automatic QA; returns PASS or routed fixes |
| Memory | `.claude/agents/reel-memory.md` + `memory/` | Turns your feedback into permanent rules; keeps the reel log |
| Message bus | `tools/bus.py` → `events.jsonl` | Every agent posts task and status events |
| Shared state | `runs/<run>/state.json`, `rec/`, `plan.md` | One workspace per reel |
| Observability | `bus.py status <run>` | Agent states, metrics, last events, alerts |

## Tools (`tools/`)

| Tool | Purpose |
|---|---|
| `setup.sh` | One-time: ffmpeg, the offline Whisper model (~1 GB), Python deps |
| `newrun.py` | Creates a run workspace from a template and the recording |
| `footage.py` | `corners` (find the watermark), `frames` (pick the first frame), `clean`, `split`, `tighten` (cut pauses), `cut` (drop a line). Timings are remapped automatically |
| `transcribe.py` | Offline Hinglish transcription aligned to pauses; `group` builds the line timings |
| `render.py` | `--snap` previews, or a full render to FINAL + 1.1× at -14 LUFS |
| `qa.py` | Automatic checks (sync, dead air, loudness, black frames, duration) plus frame sheets to review |
| `bus.py` | Message bus, shared state, dashboard |

## Folders

- `memory/`
  - `brand.md`: house style + every lesson learned from your feedback.
  - `tech-notes.md`: technical fixes.
  - `reel-log.md`: past reels.
- `templates/`
  - `checklist/`: board + #N + punchlines, from the Zameen 10 checks reel.
  - `versus/`: invest / don't invest columns.
  - `assets/`: fonts, GSAP, music bed, Pixabay SFX.
- `runs/`: per-reel workspaces (gitignored: recordings and renders are big).
- Deliverables go to `../video/<slug>/`.
