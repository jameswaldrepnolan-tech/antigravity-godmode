import os, sys, unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "scripts"))
import ce_ideate
import domain_ownership_hook

class TestMasteryTools(unittest.TestCase):
    def test_01_ce_ideate_formula_and_tiers(self):
        res = ce_ideate.score_repo({
            "name": "sellthrough-audits",
            "cashflow": 10, "reliability": 8, "college": 0, "compounding": 6, "maintenance_drag": 1.5
        })
        self.assertEqual(res["score"], 55.0)
        self.assertEqual(res["tier"], "SHIP NOW")

    def test_02_ce_ideate_archive_tier(self):
        res = ce_ideate.score_repo({
            "name": "claude-cruise",
            "cashflow": 0, "reliability": 0, "college": 0, "compounding": 0, "maintenance_drag": 3
        })
        self.assertEqual(res["score"], -6.0)
        self.assertEqual(res["tier"], "FREEZE / ARCHIVE")

    def test_03_ce_ideate_sorting(self):
        ranked = ce_ideate.rank_repos([
            {"name": "low", "cashflow": 1},
            {"name": "high", "cashflow": 10, "reliability": 5},
        ])
        self.assertEqual(ranked[0]["name"], "high")

    def test_04_domain_ownership_allows_scoped_files(self):
        res = domain_ownership_hook.check_ownership(
            ["scripts/ce_ideate.py", "src/app.py"],
            allowed_globs=["scripts/*", "src/*"],
            forbidden_globs=["rules/*"],
        )
        self.assertTrue(res["ok"])
        self.assertEqual(res["violations"], [])

    def test_05_domain_ownership_blocks_forbidden_and_out_of_scope(self):
        res = domain_ownership_hook.check_ownership(
            ["rules/AGENTS.md", "docs/readme.md"],
            allowed_globs=["scripts/*"],
            forbidden_globs=["rules/*"],
        )
        self.assertFalse(res["ok"])
        self.assertEqual(len(res["violations"]), 2)

    def test_06_templates_exist(self):
        self.assertTrue(os.path.isfile(os.path.join(REPO, "templates", "agent-team.yaml")))
        self.assertTrue(os.path.isfile(os.path.join(REPO, "templates", "solution-doc.md")))

if __name__ == "__main__":
    unittest.main()
