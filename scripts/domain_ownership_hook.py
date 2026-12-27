#!/usr/bin/env python3
"""Domain ownership enforcement hook for multi-agent teams."""
import argparse, fnmatch, json, sys

def check_ownership(changed_files: list, allowed_globs: list, forbidden_globs: list = None) -> dict:
    forbidden_globs = forbidden_globs or []
    violations = []
    for path in changed_files:
        norm = path.replace("\\", "/").lstrip("./")
        if any(fnmatch.fnmatch(norm, g) for g in forbidden_globs):
            violations.append({"file": norm, "reason": "matched forbidden glob"})
            continue
        if allowed_globs and not any(fnmatch.fnmatch(norm, g) for g in allowed_globs):
            violations.append({"file": norm, "reason": "outside allowed ownership globs"})
    return {"ok": len(violations) == 0, "violations": violations}

def main():
    p = argparse.ArgumentParser(description="Verify changed files respect agent domain ownership")
    p.add_argument("--allowed", nargs="*", default=[])
    p.add_argument("--forbidden", nargs="*", default=[])
    p.add_argument("--files", nargs="*", default=[])
    args = p.parse_args()
    res = check_ownership(args.files, args.allowed, args.forbidden)
    print(json.dumps(res, indent=2))
    sys.exit(0 if res["ok"] else 1)

if __name__ == "__main__":
    main()
