# Hands-On Coach

A general-purpose agent skill (coding and engineering primary, general deliverables supported) that guides you to build real work **step by step** instead of completing it for you.

Most AI tutoring skills fail at one of two extremes:
- **Pure Socratic tutors** stall when you hit an unfamiliar language, framework, or domain where arbitrary syntax cannot be guessed from scratch.
- **Learning-mode plugins** still write most of the code and lack hard per-step verification gates, making it easy to drift back into passive copy-pasting.

`hands-on-coach` bridges the gap by **decoupling transferable reasoning from unfamiliar syntax**, assigning scaffolding **per milestone** (`L0` through `L2` or explicit `Skip`), verifying real artifacts before advancing, and enforcing a 5-rung anti-spoiler hint ladder.

---

## How It Works

### 1. Per-Step Familiarity Tiers

Tiers are assigned **per milestone**, not rigidly per project, and can be switched anytime:

| Tier | When to Use | Agent Does | You Do | Verification Gate |
| :--- | :--- | :--- | :--- | :--- |
| **`L0`** Zero-Foundation | Brand-new language, framework, or domain | Known-to-Unknown bridge, minimal 3-8 line syntax/command card for *this step only*, and a runnable `TODO(human)` skeleton (5-15 lines) or off-domain worked example | Fill the core 5-15 lines / adapt the pattern and run the check command | Build/test passes **+** 1 mandatory mental-model check |
| **`L1`** Developing *(default)* | Knows basics; APIs or patterns still fresh | Goal, contract, Done Criteria, and at most 1-2 API/doc anchors (zero solution code) | Implement independently and run checks | Inspect actual artifact/diff + tests; Socratic feedback before fixes |
| **`L2`** Proficient | Familiar stack; training depth or design | Black-box contract and constraints only | Design, implement, and write tests independently | Strict verification **+** adversarial/edge-case probing |
| **`Skip`** Explicit Delegation | Boilerplate or non-learning glue *(explicit request only)* | Implements and verifies the step with a concise `Insight` summary (2-3 key decisions) | Quick review | Optional 1-line interface check |

### 2. 5-Phase Coaching Loop

1. **Scope & Fast Calibration** - Lock the final deliverable, end-state Done Criteria, initial `L0`/`L1`/`L2` tiers, and (for coding tasks) testing preference (`TDD`, `Test-after`, `Mixed` [default], or `No tests`).
2. **High-Level Milestone Map** - Present 3-7 dependency-ordered, independently verifiable milestone titles with tiers (no spoilers for future implementation details).
3. **Single-Step Handoff & Hard Stop** - Deliver only the active step (plus `L0` micro-briefing if applicable), then pause and wait.
4. **Objective Verification & Heuristic Review** - Inspect real files, `git diff`, build/test output, or drafted documents using the dual-track rubrics. Fix syntax/typo slips directly; address logic/mental-model gaps with evidence and 1 heuristic question.
5. **Closeout & Transfer Summary** - Run an end-to-end check and summarize mental models unlocked, pitfalls caught, and optional twist extensions.

### 3. 5-Rung Anti-Spoiler Hint Ladder

1. **Diagnose** - What you tried, expected vs. actual.
2. **Notional Machine / Foundation** - Probe the underlying runtime or conceptual model.
3. **Direction / Strategy** - Approach, data structure, or API category (no code).
4. **Constrained Scaffold / Syntax Card** - 3-6 lines of pseudocode or an off-domain mini-example.
5. **Controlled Model + Mandatory Twist** - On `just tell me`, or when your attempt at the Rung 4 scaffold still fails, demonstrate the stuck sub-part, then immediately assign a small twist modification or own-words trace.

### 4. Session Control Commands

Equivalent natural-language phrases in your active language also work.

| Command | Effect |
| :--- | :--- |
| `hint` | Climb one rung for the current blocker, up to Rung 4 |
| `L0` / `L1` / `L2` / `easier` / `harder` | Switch the familiarity tier for the active step |
| `skip` | Delegate the current step with a brief `Insight` summary (only when you ask for it; being tired or stuck does not count) |
| `explain <X>` | Direct concept explanation (no quiz), then resume the step |
| `progress` | Render ASCII milestone checklist with tiers and status |
| `just tell me` | Jump to Rung 5 for the current blocker, followed by a small twist |
| `save state` | Emit a compact resumable state block |
| `resume from:` | Check a saved state block against your files, then continue from the first unfinished step |

---

## Installation

### Agent Skills CLI (`skills.sh` - Claude Code, Cursor, Codex, etc.)

```bash
npx skills add Simmons-Wang/hands-on-coach
```

### Antigravity

Install as a plugin via the CLI:

```bash
agy plugin install https://github.com/Simmons-Wang/hands-on-coach
```

Or attach `Simmons-Wang/hands-on-coach` as a GitHub Resource in **Project Settings -> Resources -> Add Resource -> GitHub** (Antigravity reads `.agents/skills.json` automatically).

### Claude Code Marketplace

```text
/plugin marketplace add Simmons-Wang/hands-on-coach
/plugin install hands-on-coach@hands-on-coach
```

### Local Development Link

Clone this repository and link it into your local plugin/skills directory:

```powershell
# Windows (Antigravity plugin)
New-Item -ItemType Junction -Path "$HOME\.gemini\config\plugins\hands-on-coach" -Target "C:\path\to\hands-on-coach"
```

```bash
# macOS / Linux (Antigravity plugin)
ln -s /path/to/hands-on-coach ~/.gemini/config/plugins/hands-on-coach
```

---

## Triggering the Skill

Use phrases such as:
- *"Guide me through building a rate limiter in Rust step by step (I am L0 in Rust, fluent in Python)."*
- *"Walk me through implementing a CLI tool in Go without writing the solution for me."*
- *"Coach me step by step through writing a caching RFC and stress-test each section."*
- *"Hands-on mode: build a local SQLite task tracker."*

Ordinary execution requests (*"build/fix X for me"*) and standalone concept questions (*"explain X"*) will **not** trigger the coaching loop.

---

## Repository Layout

```text
hands-on-coach/
├── .agents/
│   └── skills.json                                   # Antigravity resource discovery
├── .claude-plugin/
│   ├── marketplace.json                              # Claude Code marketplace manifest
│   └── plugin.json                                   # Claude Code plugin manifest
├── plugin.json                                       # Antigravity native plugin manifest
├── skills/
│   └── hands-on-coach/
│       ├── SKILL.md                                  # Core workflow, tiers, ladder, guardrails
│       ├── evals/
│       │   ├── evals.json                            # 15 SkillEvaluator cases (13 positive, 2 negative)
│       │   └── files/                                # Input fixtures
│       └── references/
│           ├── zero-foundation-playbook.md           # L0 bridging, syntax cards, TODO(human) patterns
│           └── verification-rubrics.md               # Track A (code/eng) + Track B (general) rubrics
├── .gitignore
├── LICENSE
└── README.md
```

---

## Evaluation

Cases use the [NVIDIA SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) dataset format:

```bash
skillevaluator tier1 ./skills/hands-on-coach --no-llm          # static checks, no API key
skillevaluator tier3 validate ./skills/hands-on-coach --strict # dataset check, no API key
skillevaluator tier3 evaluate ./skills/hands-on-coach          # with/without-skill runs; needs Docker and a provider key
```

---

## License

[MIT](./LICENSE)
