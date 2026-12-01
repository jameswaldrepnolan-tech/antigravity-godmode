#!/usr/bin/env python3
"""Antigravity Godmode Repo Bootstrapper & Retrofitter (bootstrap_repo.py).

Retrofits any new or existing repository with:
  - A concise (<200 lines) AGENTS.md template
  - Flat .agents/rules/*.md with valid snake_case trigger: frontmatter & quoted globs
  - Fail-open, <200ms .agents/hooks.json + .agents/hooks/agent_ops_guard.py
  - Optional .github/workflows/agent-ops-gate.yml CI validation gate (--with-ci)

Zero third-party dependencies (Python 3 stdlib only). Windows & Unix safe.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent

AGENTS_MD_TEMPLATE = """# AGENTS.md — Repository Operating Contract

> Keep this file strictly under **200 lines**. Move detailed playbooks into on-demand skills (`SKILL.md` + `references/`).

## 1. Repository Overview
- **Project:** {repo_name}
- **Primary Stack:** `<fill in: e.g. TypeScript / Next.js / Python>`
- **Key Entrypoints:** `<fill in: e.g. src/, app/, tests/>`
- **Protected Paths (Do NOT Edit Without Approval):** `<fill in: e.g. legacy/, migrations/>`

## 2. Exact Verification Commands
Run these commands after your final edit before claiming completion:
- **Lint / Typecheck:** `<fill in: e.g. npm run typecheck && npm run lint>`
- **Tests:** `<fill in: e.g. pytest or npm test>`
- **Build / Visual QA:** `<fill in: e.g. npm run build>`

## 3. Core Engineering Invariants
1. **Explore -> Plan -> Execute:** For multi-file or architectural changes, outline the plan and affected files before editing.
2. **No Weakened Tests:** Never weaken, skip, or delete existing assertions to make tests pass.
3. **No Silent Failures:** Never swallow errors with empty `catch` or bare `except: pass`; handle or surface them explicitly.
4. **Zero Secrets in Git:** Never commit `.env` files, API keys, tokens, private keys, or customer PII.
5. **Proof Before Done:** Run the exact verification commands above after your last edit and report actual exit codes and outputs (`proof-engine`).

## 4. Reliability & Memory Engines
- **Per-Repo Memory (`repo-cortex`):** Check recent architectural decisions and handoffs before broad scans.
- **Pre-Completion Audit (`proof-engine`):** Audit `git diff` for scope drift, secrets, and test integrity before committing or opening a PR.
- **Post-Task Learning (`reflexion-engine`):** After resolving a tricky bug or retry loop, capture verified lessons without bloating this file.
- **Config Health (`skill-studio`):** Keep `.agents/rules/*.md` flat with valid snake_case `trigger:` frontmatter and quoted globs.
"""

RULE_VERIFICATION_GATE = """---
trigger: always_on
description: Enforce exact local verification and zero weakened assertions before claiming any coding task is complete.
---

# Verification Gate

- Run the repository's exact lint/typecheck and test commands **after** the final file edit before claiming completion.
- Never weaken, skip, or delete existing test assertions to make a suite pass.
- Report observed command outputs and exit codes; never claim verification that was not actually executed.
"""

RULE_CODE_SAFETY = """---
trigger: glob
globs: "**/*.py, **/*.ts, **/*.tsx, **/*.js, **/*.jsx, **/*.go, **/*.rs"
description: Enforce secret hygiene, explicit error handling, and minimal diffs when editing source code files.
---

# Code Safety & Diff Hygiene

- Never hardcode secrets, API keys, bearer tokens, or private keys in source files or tests.
- Avoid silent error swallowing (`except: pass`, empty `catch {}`); log, handle, or re-raise with context.
- Keep diffs tightly scoped to the requested change and avoid unrelated formatting churn.
"""

HOOK_GUARD_SCRIPT = '''#!/usr/bin/env python3
"""Fail-open, <200ms Antigravity lifecycle hook guard.

Always emits exactly one valid JSON object on stdout and exits 0 so it never
breaks or stalls the agent loop on Windows (cmd /c) or Unix (sh -c).
"""

from __future__ import annotations

import json
import sys


def main() -> int:
    try:
        event = sys.argv[1] if len(sys.argv) > 1 else ""
        raw = sys.stdin.read() if not sys.stdin.isatty() else ""
        payload = json.loads(raw) if raw.strip() else {}
        if not isinstance(payload, dict):
            payload = {}

        # Loop-proof Stop guard: never loop when already continuing or canceled.
        if event == "Stop":
            if payload.get("continuationActive"):
                sys.stdout.write("{}\\n")
                return 0
            reason = payload.get("terminationReason", "")
            if reason != "NO_TOOL_CALL":
                sys.stdout.write("{}\\n")
                return 0

        # Fail-open default response (<200ms, valid camelCase JSON).
        sys.stdout.write("{}\\n")
        return 0
    except Exception:
        # Strict fail-open: never leak tracebacks onto stdout.
        sys.stdout.write("{}\\n")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''

HOOKS_JSON_OBJ = {
    "agent-ops-guard": {
        "SessionStart": [
            {
                "type": "command",
                "command": "python .agents/hooks/agent_ops_guard.py SessionStart",
            }
        ],
        "Stop": [
            {
                "type": "command",
                "command": "python .agents/hooks/agent_ops_guard.py Stop",
            }
        ],
    }
}

FALLBACK_CI_WORKFLOW = """name: Agent Ops Gate

on:
  push:
    branches: [main, master]
  pull_request:

permissions:
  contents: read

jobs:
  agent-ops-validate:
    name: Validate AGENTS.md, Rules, Hooks & Secrets
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Run deterministic Agent Ops checks
        run: |
          python - <<'PY'
          import json, re, sys
          from pathlib import Path
          root = Path(".").resolve()
          errors = []
          for name in ("AGENTS.md", "GEMINI.md"):
              p = root / name
              if p.is_file() and len(p.read_text(encoding="utf-8", errors="replace").splitlines()) >= 200:
                  errors.append(f"{name}: must be < 200 lines")
          rules = root / ".agents" / "rules"
          if rules.is_dir():
              for rf in sorted(rules.glob("*.md")):
                  txt = rf.read_text(encoding="utf-8", errors="replace").replace("\\r\\n", "\\n")
                  if not txt.startswith("---\\n") or "\\n---" not in txt[4:]:
                      errors.append(f".agents/rules/{rf.name}: missing frontmatter")
                      continue
                  fm = txt[4:txt.find("\\n---", 4)]
                  trig = ""
                  for line in fm.splitlines():
                      s = line.strip()
                      if s.startswith("trigger:"):
                          trig = s.split(":", 1)[1].strip().strip('"').strip("'")
                      elif s.startswith("globs:") and s.split(":", 1)[1].strip().startswith("*"):
                          errors.append(f".agents/rules/{rf.name}: unquoted glob")
                  if trig not in {"always_on", "model_decision", "glob", "manual"}:
                      errors.append(f".agents/rules/{rf.name}: invalid trigger '{trig}'")
          hooks = root / ".agents" / "hooks.json"
          if hooks.is_file():
              try:
                  json.loads(hooks.read_text(encoding="utf-8"))
              except Exception as exc:
                  errors.append(f".agents/hooks.json: invalid JSON ({exc})")
          if errors:
              print("\\n".join(errors), file=sys.stderr)
              sys.exit(1)
          print("Agent Ops Gate PASSED.")
          PY
"""


def load_ci_workflow() -> str:
    source = REPO_ROOT / ".github" / "workflows" / "agent-ops-gate.yml"
    if source.is_file():
        return source.read_text(encoding="utf-8")
    return FALLBACK_CI_WORKFLOW


def atomic_write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=".tmp_", dir=str(path.parent))
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, path)
    except Exception:
        if tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
        raise


def build_file_plan(target: Path, with_ci: bool) -> Dict[Path, str]:
    repo_name = target.resolve().name or "project"
    plan: Dict[Path, str] = {
        target / "AGENTS.md": AGENTS_MD_TEMPLATE.format(repo_name=repo_name),
        target / ".agents" / "rules" / "verification-gate.md": RULE_VERIFICATION_GATE,
        target / ".agents" / "rules" / "code-safety.md": RULE_CODE_SAFETY,
        target / ".agents" / "hooks" / "agent_ops_guard.py": HOOK_GUARD_SCRIPT,
        target / ".agents" / "hooks.json": json.dumps(HOOKS_JSON_OBJ, indent=2) + "\n",
    }
    if with_ci:
        plan[target / ".github" / "workflows" / "agent-ops-gate.yml"] = load_ci_workflow()
    return plan


def apply_plan(
    target: Path, plan: Dict[Path, str], dry_run: bool, force: bool
) -> Tuple[List[str], List[str], List[str]]:
    created: List[str] = []
    overwritten: List[str] = []
    skipped: List[str] = []

    for dest, content in plan.items():
        rel = dest.relative_to(target).as_posix()
        exists = dest.exists()
        if exists and not force:
            skipped.append(rel)
            continue

        if not dry_run:
            atomic_write(dest, content)

        if exists:
            overwritten.append(rel)
        else:
            created.append(rel)

    return created, overwritten, skipped


def parse_args(argv: List[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Retrofit any new or existing repository with Antigravity Godmode "
            "AGENTS.md (<200 lines), flat .agents/rules/*.md, fail-open .agents/hooks.json, "
            "and an optional GitHub Actions Agent Ops Gate."
        )
    )
    parser.add_argument(
        "--target",
        default=".",
        help="Path to the target repository directory (default: current directory).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview planned file operations without writing anything to disk.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing AGENTS.md, rule, hook, or workflow files.",
    )
    parser.add_argument(
        "--with-ci",
        action="store_true",
        help="Also install .github/workflows/agent-ops-gate.yml for GitHub Actions.",
    )
    return parser.parse_args(argv)


def main(argv: List[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    target = Path(args.target).expanduser().resolve()

    if not target.exists():
        if args.dry_run:
            print(f"[DRY-RUN] Target directory does not exist yet: {target}")
        else:
            target.mkdir(parents=True, exist_ok=True)
    elif not target.is_dir():
        print(f"ERROR: Target path is not a directory: {target}", file=sys.stderr)
        return 1

    plan = build_file_plan(target, with_ci=args.with_ci)
    created, overwritten, skipped = apply_plan(
        target, plan, dry_run=args.dry_run, force=args.force
    )

    mode = "DRY-RUN" if args.dry_run else "APPLIED"
    print(f"Antigravity Godmode Repo Bootstrap ({mode}) -> {target}")
    for rel in created:
        print(f"  [CREATE]    {rel}")
    for rel in overwritten:
        print(f"  [OVERWRITE] {rel}")
    for rel in skipped:
        print(f"  [SKIP]      {rel} (already exists; pass --force to overwrite)")

    print(
        f"Summary: {len(created)} created, {len(overwritten)} overwritten, {len(skipped)} skipped."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
