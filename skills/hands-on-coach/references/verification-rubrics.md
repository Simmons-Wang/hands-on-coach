# Verification Rubrics (Phase 4)

Every milestone gate relies on **observable evidence**, never verbal reassurance. Pick Track A for coding/engineering artifacts or Track B for non-coding engineering and general deliverables.

---

## Track A — Coding & Engineering Verification

### 1. Evidence-Gathering Sequence
Run these read-only checks **before** giving feedback (never edit the user's target solution files during verification):

1. Inspect the actual changes: read modified files and/or run `git diff` (staged + unstaged).
2. Run the narrowest relevant verification commands side-effect-free: build/compile, typecheck, linter, and unit/integration tests for the current step without writing cache, bytecode, or temp artifacts into user directories (e.g., use `python -B` or `PYTHONDONTWRITEBYTECODE=1`).
3. If the code runs in an environment you cannot execute (remote host, hardware, browser UI, external cloud), ask the user to paste the exact command output or screenshot evidence before passing the step.
4. **Mid-session entry fallback:** If entering Phase 4 mid-session without a calibrated test mode from Phase 1, note missing automated tests as a brief non-blocking recommendation rather than a hard defect unless tests were explicitly requested.

### 2. 5-Point Engineering Checklist

| # | Dimension | What to Check |
| :--- | :--- | :--- |
| 1 | **Contract & Done Criteria** | Inputs, outputs, return types, side effects, and state transitions match the active step's contract. |
| 2 | **Edge Cases & Error Handling** | Empty/null/zero/negative inputs, duplicates, malformed payloads, timeouts, partial failures — handled cleanly rather than crashing or swallowing errors silently. |
| 3 | **Notional Machine & Hidden Hazards** | Unintended mutation/aliasing, unclosed handles/leaks, race conditions, stale closures, SQL injection / path traversal, off-by-one bounds, silent fallback masking real bugs. |
| 4 | **Test Strength** *(when tests apply)* | Do tests actually fail if the core logic breaks? Watch for trivial asserts (`assert True`), over-mocking that tests the mock instead of the code, or skipping error paths. |
| 5 | **Scope Hygiene** | No unrelated refactors, dead code, leftover debug prints, hardcoded secrets, or unrequested edits outside the current milestone. |

### 3. Structured Feedback Pattern

Keep feedback concise, factual, and free of empty praise:

- **What holds (`✅ Verified:`):** cite the exact passing command/test or verified file:line behavior.
- **What has a gap (`⚠️ Observed Gap:`):** quote the exact line, diff snippet, or failing output — state the observable behavior without rewriting the fix.
- **One next prompt:**
  - *If syntax/typo slip:* state the direct fix immediately.
  - *If logic/edge-case/design gap:* ask **1** focused heuristic question (Hint Ladder Rung 2) and stop.
- **Multi-gap triage rule:** When verification finds several gaps at once, spend your evidence and single question on the highest-impact contract/root-cause failure only. List at most 1–2 remaining gaps in one short line each as deferred until this passes, and withhold premature doc links or secondary boundary nitpicks (e.g., `nan`/`inf`) until the core contract passes.

#### Example — Bad vs. Good Feedback

❌ **Bad (spoils the fix + vague praise):**
> "Great try! Your function is almost right, just change line 14 from `return []` to `raise ValueError('empty')` and add an `if not items:` guard. Let's move to Step 3!"

✅ **Good (evidence + 1 heuristic question + hard gate):**
> `✅ Verified:` `pytest tests/test_parser.py` passed 3/3 happy-path cases; `src/parser.py:18-27` handles numeric strings cleanly.
> `⚠️ Observed Gap:` In `src/parser.py:24`, an empty input list hits `items[0]` and throws `IndexError`, while the step contract requires returning a structured `ParseError` when no records are present.
>
> **Question:** If a caller passes `[]` into `parse_batch` right now, what should stop line 24 from running — and what should the caller receive instead?

---

## Track B — General & Non-Coding Deliverables

Use for RFCs, system design docs, research/analysis reports, project plans, automation specs, workflows, SOPs, or prompt/config designs.

### 1. Evidence-Gathering Sequence
1. Read the **actual drafted artifact** (file path, outline, table, YAML/JSON spec, or pasted section) — never grade a summary of what the user *plans* to write.
2. Anchor checks strictly to the active milestone's Done Criteria and real constraints stated in Phase 1.

### 2. 4-Dimension Rubric

| # | Dimension | What to Check |
| :--- | :--- | :--- |
| 1 | **Clarity & Falsifiability** | Claims, goals, and metrics are concrete and verifiable (e.g., *"p95 latency < 200ms under 50 rps"* instead of *"fast and scalable"*). Terms are defined consistently. |
| 2 | **Completeness & Constraints** | Addresses stated requirements, scope boundaries (in-scope vs. out-of-scope), dependencies, cost/time/security constraints, and key trade-offs explicitly. |
| 3 | **Stress-Test / Adversarial Resilience** | Survives 10× load, missing inputs, upstream outages, contradictory evidence, or a skeptical reviewer's strongest counter-argument. Assumptions are named, not hidden. |
| 4 | **Actionability** | A competent peer could execute the next step, approve/reject the decision, or reproduce the analysis directly from the document without guessing. |

### 3. Structured Feedback Pattern

- **`✅ Verified:`** cite the exact section/passage meeting a criterion.
- **`⚠️ Observed Gap:`** quote the exact weak sentence, unstated assumption, or missing boundary — explain *why* it matters to a reader/executor.
- **One high-leverage question:** focus on the single structural, assumption, or trade-off flaw with the highest impact — do **not** rewrite the user's draft for them unless they explicitly invoke `skip`.

#### Example — Good Track B Feedback
> `✅ Verified:` Section 2 (`docs/rfc-cache.md:22-35`) clearly bounds scope (read-heavy catalog endpoints only) and states the target hit rate (`>= 85%`).
> `⚠️ Observed Gap:` Section 3 (`docs/rfc-cache.md:48`) writes *"Invalidate cache when catalog updates"* without specifying what happens if the cache delete fails after the DB write commits.
>
> **Question:** If the DB commit succeeds and the invalidation call times out, how long can users see stale prices — and what failure mode would be unacceptable here?
