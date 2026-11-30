---
name: next
description: Zero-waste, crash-safe, quota-aware session resume skill. Use when the user types /next or says "continue", "pick up where we left off", or opens a fresh chat with no specific task.
metadata:
    category: workflow-resume
    freshness: medium
    last_verified: "2026-11-30"
license: MIT
---

# Instant Session Resume (`/next`)

Resume work immediately in a fresh cloud or desktop chat with **zero wasted tokens**, crash-safe recovery, and strict quota/policy compliance.

---

## Hard Rules
- **No Broad Exploration:** Never scan directories or re-read files already summarized in `baseline.json` or `handoff.json`.
- **Single-Writer Invariant:** Always keep `MAX_CONCURRENT_WRITERS = 1` and pass `Workspace: "inherit"` to any subagent.
- **Autonomous `$0` Shipping:** Do not ask permission for routine `$0` bug fixes, polish, or queued roadmap items. Pause ONLY for real money (`> $0`), live billing/API keys, social posting, or destructive schema/infra changes.
- **Short Status Updates:** Close with a 3–5 line summary (what shipped/changed, verification status, and what's next).

---

## Resume Protocol (In Exact Order)

### 1. Instant State & Crash Check (0 LLM Tokens)
Run one compact status command:
```bash
node .gameplan-engine/engine.mjs status && git status -sb
```
Check in priority order:
1. **Uncommitted local edits or active `handoff.json` (`phase !== "idle"`):** Unfinished work from an interrupted session. Inspect `git diff --stat` and `handoff.json`, read only the touched hunks, and **finish + verify + PR-ship it first** before starting anything new.
2. **Active `autopilot/*` or `wip/*` remote branch** (if named in prompt or unmerged): Check it out, finish verification, open/merge PR, and clean up the branch.
3. **Clean working tree & idle handoff:** Proceed to Step 2.

### 2. Sync Queue & Enforce 5h + 7d Quota Gate (0 LLM Tokens)
```bash
node .gameplan-engine/engine.mjs next
```
- **If `budget.allowed === false`** (5h cap, 7d weekly `<= 25%` reserve floor, or 24h pacing cap): Report the exact budget status + reset window in 2 lines and stop cleanly (do not override without explicit user instruction).
- **If `live_health.ok === false`:** Prioritize diagnosing the production health failure immediately.
- **Otherwise:** Claim the top-ranked `engine:queued` issue (or founder override) using the recommended model tier (`fast` / `orchestrator` / `deep`) and bucket (`gemini` / `claude`).
  - *Fallback if the repo has no `.gameplan-engine/` yet:* Check the highest-priority open GitHub Issue (`gh issue list --state open --limit 10`), then `docs/PLAN.md` / `CURRENT_PROGRESS.md`.

### 3. Execute, Verify & Ship (PR-First)
1. Locate exact target lines with `rg`; read only needed line ranges (`StartLine`/`EndLine`).
2. Implement the minimal, cohesive fix or feature + unit/integration tests.
3. Verify deterministically:
   - Iterate: `node .gameplan-engine/verify.mjs --files tests/<target>.test.ts`
   - Final gate: `node .gameplan-engine/verify.mjs --full`
   - If any `web/` UI changed: run `node .gameplan-engine/visual-qa.mjs` and inspect PNG screenshots via `view_file`.
4. For non-trivial changes, run fresh-context `reviewer` subagent (`Workspace: "inherit"`) on `git diff`.
5. Ship via PR-first autonomous pipeline:
   ```bash
   node .gameplan-engine/ship.mjs --id GH-<N> --title "<title>" --issue <N> --area <area>
   ```
6. **Circuit Breaker:** If the same test/build failure repeats twice without progress, record failure, escalate once or mark `engine:blocked` with a concise root cause, revert broken edits, and stop cleanly.

### 4. Clean Checkpoint & Handoff
Ensure `.gameplan-engine/state/handoff.json` is saved cleanly (`phase: "idle"` if shipped, or exact `remaining_steps` + `next_command` if paused) so the next `/next` chat resumes in seconds.
