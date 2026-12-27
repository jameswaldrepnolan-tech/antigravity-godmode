#!/usr/bin/env python3
"""Compound-Engineering Repo Triage & Focus Scorer (ce_ideate).

Formula: 3*cashflow + 2*reliability + 1.5*college + 2*compounding - 2*maintenance_drag
"""
import argparse, json, sys

def score_repo(item: dict) -> dict:
    cf = float(item.get("cashflow", 0))
    rel = float(item.get("reliability", 0))
    col = float(item.get("college", 0))
    comp = float(item.get("compounding", 0))
    drag = float(item.get("maintenance_drag", 0))
    score = round(3.0 * cf + 2.0 * rel + 1.5 * col + 2.0 * comp - 2.0 * drag, 2)
    tier = "SHIP NOW" if score >= 40 else ("MAINTAIN" if score >= 20 else "FREEZE / ARCHIVE")
    return {"name": item["name"], "score": score, "tier": tier}

def rank_repos(items: list) -> list:
    return sorted([score_repo(i) for i in items], key=lambda x: x["score"], reverse=True)

def main():
    p = argparse.ArgumentParser(description="Rank repos by compound-engineering ROI")
    p.add_argument("--input", required=True, help="JSON file with repo metric objects")
    p.add_argument("--json", action="store_true", help="Output JSON")
    args = p.parse_args()
    with open(args.input, encoding="utf-8") as f:
        data = json.load(f)
    ranked = rank_repos(data)
    if args.json:
        print(json.dumps(ranked, indent=2))
    else:
        for r in ranked:
            print(f"[{r['tier']:16}] {r['score']:6.2f}  {r['name']}")

if __name__ == "__main__":
    main()
