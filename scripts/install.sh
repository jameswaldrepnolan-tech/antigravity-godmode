#!/usr/bin/env bash
# One-command Linux / macOS / Cloud (Codespaces, VMs, CI) installer for Antigravity Godmode.
# Usage:
#   curl -fsSL https://raw.githubusercontent.com/jameswaldrepnolan-tech/antigravity-godmode/main/scripts/install.sh | bash
# Optional env vars:
#   GODMODE_REPO_URL      (default: https://github.com/jameswaldrepnolan-tech/antigravity-godmode.git)
#   GODMODE_INSTALL_DIR   (default: $HOME/antigravity-godmode)
#   GODMODE_SKILLS_DIR    (default: $HOME/.gemini/config/skills)
#   GODMODE_SKIP_DOCTOR   (set to 1 to skip ag_doctor.py verification)

set -euo pipefail

REPO_URL="${GODMODE_REPO_URL:-https://github.com/jameswaldrepnolan-tech/antigravity-godmode.git}"
INSTALL_DIR="${GODMODE_INSTALL_DIR:-$HOME/antigravity-godmode}"
SKILLS_DIR="${GODMODE_SKILLS_DIR:-$HOME/.gemini/config/skills}"
SKIP_DOCTOR="${GODMODE_SKIP_DOCTOR:-0}"

step() {
  printf '\n==> %s\n' "$1"
}

echo "Antigravity Godmode Installer (Unix / Cloud)"
echo "  Repo:       $REPO_URL"
echo "  InstallDir: $INSTALL_DIR"
echo "  SkillsDir:  $SKILLS_DIR"

if ! command -v git >/dev/null 2>&1; then
  echo "ERROR: git is required but was not found on PATH." >&2
  exit 1
fi

if [ -d "$INSTALL_DIR/.git" ]; then
  step "Updating existing repository in $INSTALL_DIR"
  git -C "$INSTALL_DIR" pull --ff-only
elif [ -e "$INSTALL_DIR" ]; then
  echo "ERROR: '$INSTALL_DIR' already exists and is not a git repository. Set GODMODE_INSTALL_DIR or remove it." >&2
  exit 1
else
  step "Cloning repository into $INSTALL_DIR"
  git clone --depth 1 "$REPO_URL" "$INSTALL_DIR"
fi

SOURCE_SKILLS="$INSTALL_DIR/skills"
if [ ! -d "$SOURCE_SKILLS" ]; then
  echo "ERROR: Expected skills directory not found at $SOURCE_SKILLS" >&2
  exit 1
fi

step "Syncing skills into $SKILLS_DIR"
mkdir -p "$SKILLS_DIR"

SYNCED_COUNT=0
for dir in "$SOURCE_SKILLS"/*; do
  [ -d "$dir" ] || continue
  name="$(basename "$dir")"
  rm -rf "$SKILLS_DIR/$name"
  cp -R "$dir" "$SKILLS_DIR/$name"
  SYNCED_COUNT=$((SYNCED_COUNT + 1))
done
echo "  Synced $SYNCED_COUNT skills to $SKILLS_DIR"

if [ "$SKIP_DOCTOR" != "1" ]; then
  PYTHON_BIN=""
  if command -v python3 >/dev/null 2>&1; then
    PYTHON_BIN="python3"
  elif command -v python >/dev/null 2>&1; then
    PYTHON_BIN="python"
  fi

  DOCTOR="$SKILLS_DIR/skill-studio/scripts/ag_doctor.py"
  if [ -n "$PYTHON_BIN" ] && [ -f "$DOCTOR" ]; then
    step "Running Config Doctor verification"
    "$PYTHON_BIN" "$DOCTOR" audit --skills-root "$SKILLS_DIR"
    "$PYTHON_BIN" "$DOCTOR" collisions --skills-root "$SKILLS_DIR"
  else
    echo "WARN: Skipping Config Doctor (python3/python or ag_doctor.py not found)." >&2
  fi
fi

echo ""
echo "Antigravity Godmode installed successfully!"
echo "Next step — retrofit any repo with AGENTS.md, rules, hooks, and optional CI:"
echo "  python3 \"$INSTALL_DIR/scripts/bootstrap_repo.py\" --target <path-to-repo> --with-ci"
