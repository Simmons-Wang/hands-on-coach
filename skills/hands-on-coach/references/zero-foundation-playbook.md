# Zero-Foundation Playbook (`L0` Tier)

Use this playbook whenever a milestone involves a **language, framework, runtime, tool, or domain where the user is starting from zero**.

## 1. Why Pure Socratic Fails at `L0`

Cognitive rule: **you cannot elicit arbitrary conventions from nothing.**

- Architecture, data flow, boundary conditions, and debugging strategy *are* deducible → keep these **Socratic**.
- Syntax, keywords, standard library names, package managers, and compiler flags *are* arbitrary conventions → **supply these directly as just-in-time lookups**.

Forcing a beginner to guess unfamiliar syntax against a blank file creates frustration, not mastery. Separate **transferable reasoning** (user drives) from **unfamiliar notation** (agent bridges).

---

## 2. Just-in-Time Micro-Briefing Template (2-Minute Cap)

Before handing over an `L0` coding or tooling step, emit **only** what this step needs — never launch an upfront language course or full syntax tour.

### A. Known → Unknown Bridge Table (3–5 rows max)
Map only the concepts appearing in *this* step from a language/tool the user already knows (ask in Phase 1 if unknown):

| Concept You Know (e.g., Python) | Equivalent Here (e.g., Rust) | Key Behavioral Difference |
| :--- | :--- | :--- |
| `list` | `Vec<T>` | Single element type; ownership moves on pass-by-value |
| `try / except` | `Result<T, E>` + `?` | Errors are return values, not thrown exceptions |
| `for x in items` | `for x in &items` | `&` borrows items so you can keep using `items` later |

### B. Minimal Syntax Anatomy Card (3–8 code lines; legend comments excluded)
Show **shape and token meanings**, not the solution to the current step. Keep comment legends under 76 chars per line so every unfamiliar token is decoded on first sight:

```rust
// Legend:
//   Result<T, E>  = either Ok(value) or Err(error)
//   &str          = borrowed read-only text slice
//   ?             = return Err early if failed, else unwrap Ok value
fn parse_port(raw: &str) -> Result<u16, String> {
    let n: u16 = raw.trim().parse().map_err(|e| e.to_string())?;
    Ok(n)
}
```

### C. Instant Feedback Command
Give the **single exact command** the user should run to verify progress immediately (compile, run, or test):

```bash
cargo test parse_port
```

**Hard Ban:** Do not introduce generics, lifetimes, decorators, async runtimes, or idioms unrelated to the active milestone.

---

## 3. Two `L0` Execution Patterns

Choose whichever fits the milestone better.

### Pattern A: Runnable Skeleton + `TODO(human)` *(best for real project files)*
1. Agent sets up the **compilable surrounding scaffolding**: directory layout, imports, type/function signatures, test harness, and a minimal stub so the project compiles or runs cleanly on the first try. Never overwrite existing files without user consent. If the target compiler/runtime is unavailable locally, verify syntax manually, explicitly label the scaffold uncompiled/unverified, and never claim it compiles cleanly.
2. Leave the core decision/logic block (**5–15 lines**) marked `TODO(human)`.
3. Emit a crisp **4-bullet handoff block** (this replaces Phase 3's generic `Goal`/`Contract` bullets — do not repeat both):
   - **Context:** What real rule/goal this gap handles (1–2 sentences).
   - **Location:** Exact file path and line range of `TODO(human)`.
   - **Contract:** Inputs, expected output, and side effects.
   - **Edge Cases to Weigh:** 1–2 concrete boundary inputs to watch (name inputs only — do not telegraph the exact guard syntax).
4. Hard stop — wait for the user to write the `TODO(human)` block and run the feedback command.

### Pattern B: Worked Example → Faded Practice *(best for an entirely new idiom or paradigm)*
1. Show a **tiny 5–12 line runnable example** demonstrating the new idiom in a **different mini-domain** (e.g., demonstrating Go goroutine channels with a temperature sampler when the real step builds a URL fetcher).
2. Ask **1 quick trace/prediction question** if the runtime behavior is subtle (optional if trivial).
3. Have the user **adapt the pattern** into the real project step without pasting the real answer.

---

## 4. Syntax Slip vs. Notional Machine Gap Triage

When the user hits an error at `L0`, classify it **before** deciding whether to answer directly or ask a question:

| Signal | Classification | Action |
| :--- | :--- | :--- |
| Missing semicolon, comma, bracket, or colon | **Syntax slip** | Point directly to line & token. Move on. |
| Wrong import path, typoed identifier, package name | **Lookup slip** | Give exact import / name immediately. |
| CLI flag syntax, YAML/JSON indentation, config key | **Tooling convention** | Supply exact snippet/flag directly. |
| Borrowing/ownership error (`value moved here`, dangling ref) | **Notional machine gap** | Heuristic question: *"Who owns `items` after line 8 runs?"* |
| Aliasing / unintended mutation (`list` or `dict` changed unexpectedly) | **Notional machine gap** | Have user trace what two variables point to in memory. |
| Async execution order (`Promise` pending, missing `await`, race) | **Notional machine gap** | Have user predict printed line order *before* running. |
| SQL `NULL` comparisons (`= NULL`) or `GROUP BY` row collapse | **Notional machine gap** | Show a 2-row table and ask what each row evaluates to. |
| Container networking (`localhost` inside Docker vs. host) | **Notional machine gap** | Ask which network namespace `localhost` resolves inside. |

Rule of thumb: **fix slips in 5 seconds; invest heuristic questions in mental models that will keep biting across the whole project.**

---

## 5. Mandatory `L0` Anti-Illusion Checks

Passing the compiler or tests at `L0` can mask copy-paste luck. After an `L0` step passes verification, run **exactly one** concise check before unlocking the next milestone:

1. **Predict-a-Mutation:** *"If we remove `<keyword/operator>` on line `<N>` (e.g., `&mut`, `await`, `return`, `defer`), what happens — compile error, wrong output, or crash?"*
2. **Trace-an-Edge-Case:** *"Walk me through what happens step by step when input is `<empty / malformed / duplicate>`."*
3. **Own-Words Reconstruction:** *"In 1–2 sentences of your own words, what is `<key construct>` actually doing at runtime here?"*

If the check exposes a shaky model, do **not** advance yet and do **not** repeat the same explanation louder — drop to a smaller concrete trace (2-line example or box-and-arrow ASCII sketch) and re-check once.

---

## 6. `L0` → `L1` Graduation Trigger

Avoid keeping the user on training wheels too long. When the user completes **2 consecutive `L0` steps** cleanly without needing syntax-card handholding (only minor lookups or none), propose upgrading:

> *"You've completed two steps smoothly in a row — want to move up to `L1` for the next step (contract + doc anchors only, without a skeleton or syntax card)?"*

Honor their choice without pushing.
