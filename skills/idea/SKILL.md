---
name: idea
description: Ultra-low-token, high-signal intake for capturing, deduplicating, structuring, and queueing product ideas, bug reports, engine upgrades, or content ideas into GitHub Issues and the autonomous build queue.
metadata:
    category: workflow-intake
    freshness: medium
    last_verified: "2026-11-30"
license: MIT
---

# Quick Idea Capture & Triage (`/idea`)

Fast, zero-friction intake that turns raw founder thoughts into **agent-ready, policy-checked, deduplicated GitHub Issues** without wasting tokens scanning the repository.

---

## Hard Rules (Token & Policy Discipline)

1. **Zero Repo Scanning:** NEVER list directories, read source files, or run `sync` during simple idea capture. Only use deterministic CLI commands (`engine.mjs`, `gh issue`).
2. **Atomic Splitting:** If the user sends multiple ideas (bullets, numbers, or distinct sentences), split them into separate atomic issues so each ships cleanly in one PR.
3. **Anti-Duplication Gate:** Before creating an issue, ALWAYS run a 0-token open-issue check (`gh issue list --state open --limit 30 --json number,title`) so matching ideas are commented on / merged rather than duplicated (`engine.mjs add` validates policy and creates issues but does not deduplicate).
4. **Policy Enforcement:** Enforce the `$0` free-tier preservation and spend-freeze guardrails automatically via `engine.mjs add`. Never silently drop a blocked idea—explain the policy block in one plain-English sentence.
5. **Minimal Output:** Confirmations must be concise (2–5 lines total): title, classification, issue link, and next action.

---

## Intake Workflow

### Step 1: Empty `/idea` Prompt
If `/idea` is sent with no idea text yet, reply in 2 lines max:
> Ready — drop your idea(s) below and I'll queue them right away.
> *(Optional prefixes: `bug:`, `urgent:`, `reel:`, `engine:`, or `build now:`.)*

### Step 2: Classify, Deduplicate & Structure Each Idea

Route every item to the right repository and label:

| Signal in User Input | Target Repo | Flags / Labels |
|---|---|---|
| Instagram/TikTok Reels, hooks, captions, video clips | Content/Reels repo (e.g., `Claude-tools`) | `--label "enhancement"` |
| `bug`, `broken`, `crash`, `error`, `fix`, `doesn't work` | App repo (`engine.mjs add`) | `--bug` |
| Autonomous engine, CI, skills, quotas, agent workflow | App repo (`engine.mjs add`) | `--engine` |
| Product feature, UX polish, flow improvement (default) | App repo (`engine.mjs add`) | `--feature` |
| `urgent`, `asap`, `p0`, `top priority`, `broken in prod` | Add to any above | `--urgent` |

**Agent-Ready Issue Body Template (Keep <= 10 lines):**
Enrich raw shorthand into an actionable spec *without inventing unrequested scope*:
```markdown
**Founder Input:** <verbatim user idea>
**Goal:** <1-line user outcome>
**Area:** <web | server | shared | engine | reels>
**Acceptance Criteria:**
- [ ] <observable, testable behavior>
- [ ] Zero regressions; mobile 390px clean (if UI)
```

### Step 3: Execute 0-Token Queue Command

- **App / Engine / Bug item (default):**
  ```bash
  node .gameplan-engine/engine.mjs add "<concise title <=100 chars>" \
    --body "<structured body>" \
    [--feature|--bug|--engine] [--urgent]
  ```
- **Reel / Content item:**
  ```bash
  gh issue create --repo <owner>/<reels-repo> \
    --title "<concise title <=100 chars>" \
    --label "enhancement" \
    --body "<structured body>"
  ```
- **Duplicate Detected:** If a matching open issue already exists, append the founder's new detail as a comment (`gh issue comment <N> --body "..."`) and report the existing issue link instead of creating noise.
- **Policy Blocked (`[POLICY BLOCKED]`):** Explain why in 1 plain-English sentence (e.g., spend freeze or free-tier impact) and ask whether to adjust scope to `$0` or hold for founder review.

### Step 4: Confirm Cleanly
Return a compact bullet list with title, tag (`feature`/`bug`/`engine`/`reel`/`urgent`), and clickable GitHub Issue URL. End with:
> *Drop another idea, or say **build now** to ship it.*

---

## Immediate Execution (`build now` / `ship now` / `do this now`)

When the user explicitly requests immediate implementation:
1. **Queue first** via Step 3 so the work has a tracked issue number and passes policy gates.
2. **Quota safety check (0 tokens):** Run `node .gameplan-engine/engine.mjs status`.
   - If weekly quota is at `<= 25%` remaining (and the item is NOT `--urgent` / P0), warn the founder in 1 line that weekly reserve is low and ask whether to proceed anyway or keep it queued.
   - Otherwise, load `/gameplan-autopilot` and execute the full bounded loop (plan -> implement -> `verify.mjs --full` -> 390px `visual-qa.mjs` -> fresh `reviewer` -> PR-first `ship.mjs`).
