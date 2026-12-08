"""Offline checks for representative bundled workflows and localized outputs."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[1] / "skills"


class ScriptExamplesTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.workspace = Path(temp.name)

    def run_script(self, skill, script, *args, exit_code=0):
        result = subprocess.run(
            [sys.executable, str(SKILLS / skill / "scripts" / script), *args],
            cwd=self.workspace, capture_output=True, encoding="utf-8", timeout=10,
        )
        self.assertEqual(result.returncode, exit_code, result.stderr)
        return result

    def test_campaign_marks_pending_acts_without_losing_localized_zone_names(self):
        result = self.run_script("poe2-campaign-speedrun", "campaign_checklist.py",
                                 "--level", "28", "--json")
        route = json.loads(result.stdout)
        self.assertTrue(route["next_zones"])
        self.assertEqual(route["next_zones"][0]["name_zh"], "戴斯哈")
        self.assertEqual([act["status"] for act in route["pending_acts"]],
                         ["PENDING_GGPK", "PENDING_GGPK"])

    def test_formula_example_ranks_candidates(self):
        result = self.run_script("poe2-dps-max", "dps_calc.py", "--example", "--json")
        values = [row["dps"] for row in json.loads(result.stdout)["top"]]
        self.assertGreater(len(values), 1)
        self.assertLessEqual(len(values), 10)
        self.assertEqual(values, sorted(values, reverse=True))

    def test_regex_is_paste_ready_and_fails_if_over_limit(self):
        skill = "poe2-filter-regex"
        filename = "regex_build.py"
        result = self.run_script(skill, filename)
        regex = result.stdout.splitlines()[1]
        self.assertIn("大生|[力全]", regex)
        self.assertIn("品質", regex)
        self.assertLessEqual(len(regex), 250)
        too_long = self.run_script(skill, filename, "--limit", "1", exit_code=2)
        self.assertIn(regex, too_long.stdout)
        self.assertTrue(too_long.stderr)

    def test_pob_xml_fallback_does_not_claim_simulation(self):
        source = self.workspace / "build.xml"
        source.write_text(
            '<PathOfBuilding2><Build level="28"><PlayerStat stat="CombinedDPS" value="99" />'
            '</Build></PathOfBuilding2>', encoding="utf-8",
        )
        result = self.run_script("poe2-pob-verify", "pob_verify.py",
                                 "--source", str(source), "--no-pob2", "--json")
        output = json.loads(result.stdout)
        self.assertEqual(output["mode"], "basic_parse")
        self.assertEqual(output["label"], "[PoB2未模拟]")
        self.assertEqual(output["embedded_stats_author_stored"]["CombinedDPS"], 99)

    def test_trade_payload_preserves_localized_lookup_value(self):
        result = self.run_script("poe2-trade-helper", "trade_search.py",
                                 "--name", "神聖石", "--league", "Standard", "--print-url")
        output = json.loads(result.stdout)
        self.assertEqual(output["payload"]["query"]["name"], "神聖石")
        self.assertTrue(output["trade2_url"].endswith("/Standard"))

    def test_wealth_tracker_writes_local_state(self):
        result = self.run_script("poe2-wealth-fastest", "wealth_tracker.py",
                                 "--target", "20", "--have", "12")
        self.assertEqual(json.loads(result.stdout)["remaining_divine"], 8)
        self.assertTrue((self.workspace / "wealth-state.json").is_file())


if __name__ == "__main__":
    unittest.main()
