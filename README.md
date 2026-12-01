# Antigravity Godmode

> Cloud-and-laptop-ready AI Efficiency & Self-Improvement Operating System for **Google Antigravity** (App, CLI, IDE) and **Claude Code**.

A complete, battle-tested collection of **24 cloud-native AI agent skills, 6 deterministic Python CLI engines, 4 deep subject expertise packages, 2 specialized subagents, 1 conditional rule, a reusable Master Prompt template, cross-platform 1-command installers, a zero-dependency repo retrofitter, and a GitHub Actions Agent Ops Gate**.

Built around one core principle: **separate 0-token deterministic infrastructure from LLM reasoning**—so agents acquire verified domain mastery, audit their own configs and git diffs, preserve authentic voice, and ship verified software without burning token quotas or cutting corners.

---

## 1-Command Install (Laptop & Cloud)

### Windows (PowerShell)
```powershell
irm https://raw.githubusercontent.com/jameswaldrepnolan-tech/antigravity-godmode/main/scripts/install.ps1 | iex
```

### macOS / Linux / Cloud (GitHub Codespaces, VMs, Containers)
```bash
curl -fsSL https://raw.githubusercontent.com/jameswaldrepnolan-tech/antigravity-godmode/main/scripts/install.sh | bash
```

Both installers automatically:
1. Clone (or fast-forward update) `antigravity-godmode` into `~/antigravity-godmode`.
2. Sync all skills and deterministic engines into `~/.gemini/config/skills/`.
3. Verify zero config errors and zero trigger collisions using `skill-studio`'s Config Doctor (`ag_doctor.py`).

### Retrofit Any Existing or New Repo (Windows, macOS, Linux)
```bash
# Preview changes safely without touching disk:
python ~/antigravity-godmode/scripts/bootstrap_repo.py --target /path/to/repo --dry-run --with-ci

# Apply AGENTS.md (<200 lines), flat .agents/rules/*.md, fail-open .agents/hooks.json, and GitHub Actions gate:
python ~/antigravity-godmode/scripts/bootstrap_repo.py --target /path/to/repo --with-ci
```

---

## 1. Core Meta-Tooling & Deterministic Engines (`skills/`)

| Skill | Bundled CLI | Purpose |
|---|---|---|
| **[`expertise-engine`](skills/expertise-engine/SKILL.md)** | `scripts/expertise_cli.py` | Acquire, structure, retrieve, evaluate, and evolve modular, evidence-backed subject expertise packages (`expert-*`). |
| **[`skill-studio`](skills/skill-studio/SKILL.md)** | `scripts/ag_doctor.py` | Antigravity Config Doctor & Skill Workbench: audits skills, rules, `AGENTS.md`, and hooks for silent failures, context bloat, and trigger collisions. |
| **[`proof-engine`](skills/proof-engine/SKILL.md)** | `scripts/proof_cli.py` | Deterministic pre-completion diff auditor (catches weakened assertions, skipped tests, swallowed errors, secrets, scope drift) + Proof Receipt generator. |
| **[`reflexion-engine`](skills/reflexion-engine/SKILL.md)** | `scripts/debrief_cli.py` | Post-task session debrief & self-improvement router that turns verified failure modes into durable rules/learnings with provenance. |
| **[`repo-cortex`](skills/repo-cortex/SKILL.md)** | `scripts/cortex_cli.py` | Lightweight repository memory, architectural decisions, and crash-safe cross-session handoffs. |
| **[`human-writer`](skills/human-writer/SKILL.md)** | `scripts/humanize_audit.py`, `voice_profiler.py` | Voice-calibrated human writing & anti-AI-slop auditor with stylometric profiling (includes 9 unit tests and an anonymized profile template). |

## 2. Expertise Engine Command Wrappers (7)

Lightweight slash-command triggers for `expertise-engine`:
- [`expert`](skills/expert/SKILL.md) (`/expert`), [`expert-learn`](skills/expert-learn/SKILL.md), [`expert-apply`](skills/expert-apply/SKILL.md), [`expert-eval`](skills/expert-eval/SKILL.md), [`expert-update`](skills/expert-update/SKILL.md), [`expert-status`](skills/expert-status/SKILL.md), [`expert-help`](skills/expert-help/SKILL.md)

## 3. Deep Subject Expertise Packages (4)

| Package | Benchmarked / Verified | Domain |
|---|---|---|
| **[`expert-agent-ops-reliability`](skills/expert-agent-ops-reliability/SKILL.md)** | `12-point audit + evals` | Automatic Antigravity reliability engineering: Config Doctor, mechanical proof-carrying hooks, anti-bloat reflexion loops, and zero-pollution `repo-cortex`. |
| **[`expert-agent-self-improvement`](skills/expert-agent-self-improvement/SKILL.md)** | `100% vs 43% baseline` | Coding-agent session post-mortems, trajectory mining, failure taxonomy, and safe self-improvement loops. |
| **[`expert-antigravity-prompting`](skills/expert-antigravity-prompting/SKILL.md)** | `100% vs 33% baseline` | High-precision Antigravity prompts, rules, skills, verification loops, and multi-agent orchestration. |
| **[`expert-ai-detection-humanization`](skills/expert-ai-detection-humanization/SKILL.md)** | `5 references + workflow` | Statistical/neural AI detection mechanics, stylometry, voice matching, and humanization anti-patterns. |

## 4. Autonomous Engineering, Design & Growth Workflows (7)

| Skill | Command | Purpose |
|---|---|---|
| **[`webappautomationexpert`](skills/webappautomationexpert/SKILL.md)** | `/webappautomationexpert` | Playbook for `$0`-infrastructure autonomous web app engineering: hybrid cloud planes, 5h + 7d quota budgeting, model routing, quality gates, circuit breakers, and retros. |
| **[`reelgrowthautomationexpert`](skills/reelgrowthautomationexpert/SKILL.md)** | `/reelgrowthautomationexpert` | Playbook for autonomous cloud Instagram Reels growth: 2026 algorithm mechanics, 1.3s fixation window, cohort rotation, 0-token cloud Remotion QA, loop breakers, and analytics calibration. |
| **[`gameplan-autopilot`](skills/gameplan-autopilot/SKILL.md)** | `/gameplan-autopilot` | Bounded, crash-safe autonomous development loop (`sync -> discover -> prioritize -> plan -> implement -> verify -> 390px visual QA -> fresh review -> PR-first CI ship -> retro`). |
| **[`idea`](skills/idea/SKILL.md)** | `/idea` | Ultra-low-token intake that splits, deduplicates, policy-checks, and structures raw product/bug/content ideas into agent-ready GitHub Issues (with quota-aware `build now` escalation). |
| **[`frontend-design`](skills/frontend-design/SKILL.md)** | `/frontend-design` | Studio-grade visual design + anti-slop calibration + mobile-first `390px` engineering floor + 6-state UI matrix + WCAG AA + mandatory Playwright screenshot visual QA. |
| **[`reel`](skills/reel/SKILL.md)** | `/reel` | End-to-end `1080×1920` Remotion vertical video production pipeline (trend scouting, viral gate, Kokoro/ElevenLabs/recorded voice + Whisper timestamps, storyboard approval, `-14 LUFS` audio, deterministic QA). |
| **[`next`](skills/next/SKILL.md)** | `/next` | Zero-waste, crash-safe, quota-aware session resume skill for picking up interrupted work or claiming the next highest-ROI queued task in a fresh chat. |

## 5. Prompts, Installers, CI Gate, Subagents & Rules

- **[`prompts/MONEY_OS_MASTER_PROMPT.md`](prompts/MONEY_OS_MASTER_PROMPT.md)** — Public-safe, copy-paste master operating prompt combining Explore -> Plan -> Execute, exact verification loops, `proof-engine`, `repo-cortex`, and `reflexion-engine`.
- **[`scripts/install.ps1`](scripts/install.ps1)** & **[`scripts/install.sh`](scripts/install.sh)** — Cross-platform 1-command installers for Windows, macOS, Linux, and cloud environments.
- **[`scripts/bootstrap_repo.py`](scripts/bootstrap_repo.py)** — Zero-dependency Python repo retrofitter (`--target`, `--dry-run`, `--force`, `--with-ci`).
- **[`.github/workflows/agent-ops-gate.yml`](.github/workflows/agent-ops-gate.yml)** — Zero-cost GitHub Actions gate validating `AGENTS.md` (<200 lines), `.agents/rules/*.md` snake_case triggers & quoted globs, `.agents/hooks.json` schema, and secret patterns on every push/PR.
- **[`agents/reviewer.md`](agents/reviewer.md)** — Fresh-context read-only Adversarial Reviewer (`pro` tier) auditing correctness, security/PII, policy compliance, test integrity, and `390px` visual QA screenshots.
- **[`agents/scout.md`](agents/scout.md)** — Read-only Product & Codebase Intelligence Scout (`flash` tier) returning `<= 25`-line evidence-backed findings.
- **[`rules/reel-style.md`](rules/reel-style.md)** — Conditional brand typography, palette, safe-zone, pacing, and `-14 LUFS` loudness standards for vertical video.

---

## Manual / Repo-Level Install Alternatives

### Google Antigravity (Repo-Level for Cloud Remote Agents)
```bash
mkdir -p .agents/skills .agents/agents .agents/rules
cp -r skills/* .agents/skills/
cp -r agents/* .agents/agents/
cp -r rules/* .agents/rules/
```

### Claude Code
```bash
mkdir -p .claude/skills
cp -r skills/* .claude/skills/
```

---

## Reference Conventions

Several autonomous workflow skills reference `.gameplan-engine/` (`engine.mjs`, `verify.mjs`, `visual-qa.mjs`, `ship.mjs`, `retro.mjs`) and `product-brief.md` / `style.md` as reference 0-token CLI and doc conventions. Swap those paths for your own deterministic scripts or fall back to standard `gh` / `npm test` / Playwright commands.

---

## License

MIT — see [LICENSE](LICENSE).
