---
name: gameplan-autopilot
description: Run a bounded, cloud-native autonomous software development loop (sync, discover, prioritize, plan, implement, verify, 390px visual QA, fresh review, PR-first CI ship, retro, and crash-safe checkpointing).
metadata:
    category: engineering-automation
    freshness: high
    last_verified: "2026-11-30"
license: MIT
---

# Autonomous Development Loop (`/gameplan-autopilot`)

Execute real, tested, high-leverage improvements autonomously in Antigravity Cloud without requiring founder approval for routine `$0` work.

Load `/webappautomationexpert` when making architectural, routing, or engine decisions. Load `/frontend-design` before reshaping any user-facing UI.

---

## Hard Constraints (Never Violate)

1. **Free Tier Mandatory:** Never paywall or weaken the core `$0` user experience.
2. **Strict Spend Freeze:** `$0.00` spend only. Block any spend idea unless explicitly justified + within policy cap -> hold and trigger an alert with exact dollar figures.
3. **Human-Approved Social Media:** Keep social/Reel publishing workflows in `approval` mode by default; never auto-post unless the owner explicitly enables opt-in `auto` mode with deterministic QA gates passing.
4. **PR-First Autonomous Shipping:** Never push untested feature/bug edits straight to `main`. Always ship via `ship.mjs` (feature branch -> PR -> green `ci.yml` -> autonomous squash-merge).
5. **Single-Writer Rule:** `MAX_CONCURRENT_WRITERS = 1`. Always pass `Workspace: "inherit"` to `invoke_subagent`. Reuse idle subagents via `send_message` and cap handoffs to `<= 25` lines.
6. **Quota Headroom (5h + 7d Weekly % Remaining):** Respect BOTH the rolling 5-hour cap AND the 7-day weekly **% remaining** meter (`100%` = fresh week, `25%` = 25% left). Pause routine autonomous sprints at **`<= 25%` remaining** (urgent/P0 hard-stops at `<= 10%` remaining). Cap tasks per sprint to `budget.maxTasksPerSprint` (`2` in `normal` `>50%` left, `1` in `conserve` `36–50%` left or `critical` `26–35%` left, `0` at `<=25%` left). Whenever the founder reports their meter, calibrate immediately via `node .gameplan-engine/engine.mjs quota --remaining-pct <N> [--resets-in-days <D>] [--bucket all|gemini|claude]`.
7. **Honesty:** Never fabricate analytics, tests, or visual inspection. Never weaken, skip, or delete a failing test to pass.

---

## Bounded Autonomous Execution Loop

### Step 1: Boot & Crash Recovery (0 LLM Tokens)
```bash
node .gameplan-engine/engine.mjs status
git status -sb
```
- If `active_task` is non-null (`phase !== "idle"`), **resume** from `handoff.json` and the existing branch rather than starting a new task.
- If the founder reported their Antigravity weekly meter (e.g., `25%` remaining), calibrate first before checking budget.

### Step 2: Sync Control Plane & 5h + Weekly Budget Gate
```bash
node .gameplan-engine/engine.mjs next
```
- Checks live `/api/health`, pulls admin inbox, quota calibration, durable 7d token ledger, & scrubbed errors, enforces 5h + 7d weekly % remaining + daily pacing gates, and ranks open `engine:queued` GitHub Issues.
- If `budget.allowed === false`: checkpoint state cleanly and stop.
- If `live_health.ok === false`: prioritize diagnosing the live outage immediately (or alert founder if infrastructure-level).

### Step 3: Evidence-Based Discovery (Only if Queue Empty & `budget.skipDiscovery === false`)
- If `budget.skipDiscovery === true` (`critical` mode, `26–35%` remaining): **skip speculative discovery** and only ship queued bugs, P0 overrides, or `>=65`-score tasks.
- Read `.gameplan-engine/state/baseline.json` (never rescan the whole repo).
- Only invoke read-only `scout` subagent (`Workspace: "inherit"`) if discovering across `> 3` unfamiliar files.
- Evaluate candidates strictly against the product's **3 North-Star Gates**:
  1. Zero-typing speed to core value (reject non-bug ideas that add required typing)
  2. Core daily loop usefulness
  3. Calm parent/stakeholder visibility & organic sharing
- When live telemetry is sparse, default strictly to: **(a)** verified bugs / runtime errors / test gaps, **(b)** mobile UX friction / speed / accessibility polish, **(c)** already-vetted `$0` roadmap items.
- Queue the top validated candidate: `node .gameplan-engine/engine.mjs add "<title>" --body "<concise evidence + acceptance criteria>" --feature|--bug`.

### Step 4: Claim & Route Model Tier (Weekly-Aware)
```bash
node .gameplan-engine/engine.mjs start --id GH-<N> --issue <N> --title "<title>" --model <fast|orchestrator|deep> --bucket <gemini|claude>
```
- Follow `routing.tier` & `budget.preferredBucket` (in `conserve`/`critical` mode standard tasks auto-downshift to `fast`; if Gemini drops to `<=25%` remaining while Claude has `>35%` remaining, `budget.mode === "failover_claude"` routes to the separate Claude 5.5 weekly bucket):
  - `fast`: execute directly with minimal turns; skip `scout`/`reviewer` for trivial 1-file test/doc/copy edits.
  - `orchestrator`: standard plan -> build -> verify -> fresh `reviewer` -> ship.
  - `deep`: write explicit design + risk checklist first; require adversarial `reviewer` audit before shipping.

### Step 5: Plan & Implement
- Locate exact files via `rg`; read only needed line ranges (`StartLine`/`EndLine`).
- Keep diffs surgical, cohesive, and free of speculative abstractions.
- Add or update unit/integration tests (`tests/`) covering happy path, edge cases, and regressions. For UI flows, ensure loading, empty, success, and error states work cleanly at `390px` with `>=44px` tap targets.

### Step 6: Verify & Circuit Breaker
- Iterate with narrow tests first:
  `node .gameplan-engine/verify.mjs --files tests/<target>.test.ts`
- Before shipping, run the full gate:
  `node .gameplan-engine/verify.mjs --full`
- **Circuit Breaker:** On any failure, record it via:
  `node .gameplan-engine/engine.mjs record-failure --id GH-<N> --issue <N> --hash <hash> --category <cat> --msg "<short root cause>"`
  - On 1st failure: fix root cause directly.
  - On 2nd failure (different hash): escalate reasoning depth; inspect full stack carefully.
  - If exit code `3` (2 identical failures OR 3 total attempts): **STOP**, revert dirty worktree if broken, leave task `engine:blocked` with diagnostic comment, and move to the next independent task.

### Step 7: Visual & Interactive Browser QA (Mandatory for ANY `web/` Change)
```bash
node .gameplan-engine/visual-qa.mjs
```
- Open the generated PNG screenshot(s) in `.gameplan-engine/artifacts/` using `view_file` and **visually inspect** layout, typography, spacing, contrast, mobile fit, and anti-slop polish. Fix anything that looks off before review.

### Step 8: Fresh-Context Adversarial Review (Non-Trivial Changes)
- Invoke the `reviewer` subagent (`Workspace: "inherit"`) to review `git diff` (and visual screenshots for UI work) with fresh context.
- Address every blocking security, privacy, policy, UX, or regression issue before shipping.

### Step 9: Autonomous PR-First Ship
```bash
node .gameplan-engine/ship.mjs --id GH-<N> --title "<title>" --issue <N> --area <area> --model <fast|orchestrator|deep> --retries <0..2>
```
- Runs full verify + visual QA -> pushes `autopilot/*` branch -> opens PR -> waits for green GitHub Actions `ci.yml` -> autonomously squash-merges to `main` -> updates `baseline.json`, `metrics.jsonl`, and `handoff.json`.

### Step 10: Self-Improvement Retro & Stop Condition
```bash
node .gameplan-engine/retro.mjs
```
- If `retroDue === true`, inspect recommendations and apply at most ONE small, test-verified engine improvement.
- If fewer than `budget.maxTasksPerSprint` tasks shipped this sprint AND `budget.allowed === true`, return to Step 2 for one more task; otherwise save clean `handoff.json` and end sprint cleanly.

---

## Definition of Done (Quick Audit Before Exiting)
- [ ] Full `verify.mjs --full` green (typecheck + tests + build)
- [ ] 390px visual QA PNGs inspected via `view_file` (if any UI touched)
- [ ] Fresh `reviewer` verdict = `APPROVE` (if non-trivial)
- [ ] PR squash-merged cleanly via `ship.mjs` + `handoff.json` updated
- [ ] Concise 3–5 line summary returned (no raw diff dumps)
