import json
import os
import re
import sys
import threading
import unittest
import urllib.request
from http.server import HTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from food_rescue.cli import make_handler
from food_rescue.core import demo_leftovers, plan, summary_json, tag_of
from food_rescue.grafico import chart_svg
from food_rescue.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo_totals(self):
        s = plan(demo_leftovers())
        self.assertEqual(s["rescued_grams"], 1840)
        self.assertEqual(s["urgent"], 3)
        self.assertEqual(s["discard"], 1)

    def test_urgency_order(self):
        s = plan(demo_leftovers())
        self.assertEqual(s["rows"][0]["name"], "Old fish")
        self.assertEqual(s["rows"][0]["tag"], "discard")
        self.assertEqual(s["rows"][1]["name"], "Wilting spinach")

    def test_recipe_assignment(self):
        s = plan(demo_leftovers())
        by_recipe = {r["name"]: r["items"] for r in s["recipes"]}
        self.assertIn("Roast chicken", by_recipe["Chicken fried rice"])
        self.assertIn("Cooked rice", by_recipe["Chicken fried rice"])
        self.assertIn("Herb stems", by_recipe["Herb pesto"])
        assigned = [i for items in by_recipe.values() for i in items]
        self.assertNotIn("Old fish", assigned)
        self.assertEqual(len(assigned), 6)

    def test_tags(self):
        self.assertEqual(tag_of({"days_left": -1}), "discard")
        self.assertEqual(tag_of({"days_left": 0}), "urgent")
        self.assertEqual(tag_of({"days_left": 5}), "ok_status")

    def test_validation(self):
        with self.assertRaises(ValueError):
            plan([])
        with self.assertRaises(ValueError):
            plan([{"name": "x", "kind": "unknown", "grams": 10, "days_left": 1}])
        with self.assertRaises(ValueError):
            plan([{"name": "x", "kind": "veg", "grams": 0, "days_left": 1}])

    def test_summary_kpis(self):
        self.assertEqual(summary_json(plan(demo_leftovers()))["kpis"], ["1840", "3", "1"])

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("Food Waste Rescue Planner", chart_svg())


def dict_keys(lang):
    marker = '"%s":{' % lang
    seg = PAGE[PAGE.index(marker) + len(marker):]
    ends = [x for x in (seg.find('},"'), seg.find("}};")) if x >= 0]
    if ends:
        seg = seg[:min(ends)]
    return sorted(re.findall(r'"([A-Za-z0-9_]+)":"', seg))


class TrilingualTest(unittest.TestCase):
    def test_page_selector_and_dicts(self):
        for want in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                     "localStorage", "ara1938-lang"):
            self.assertIn(want, PAGE)
        self.assertEqual(dict_keys("en"), dict_keys("pt"))
        self.assertEqual(dict_keys("en"), dict_keys("es"))
        self.assertGreaterEqual(len(dict_keys("en")), 13)

    def test_readmes_link_each_other(self):
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
            en = fh.read()
        with open(os.path.join(ROOT, "README.pt-BR.md"), encoding="utf-8") as fh:
            pt = fh.read()
        with open(os.path.join(ROOT, "README.es.md"), encoding="utf-8") as fh:
            es = fh.read()
        self.assertIn("README.pt-BR.md", en)
        self.assertIn("README.es.md", en)
        self.assertIn("README.md", pt)
        self.assertIn("README.md", es)


class ApiTest(unittest.TestCase):
    def test_health_demo_and_post(self):
        server = HTTPServer(("127.0.0.1", 0), make_handler())
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = "http://127.0.0.1:%d" % server.server_address[1]
            with urllib.request.urlopen(base + "/api/health") as resp:
                self.assertEqual(json.load(resp)["agente"], "ara1938")
            with urllib.request.urlopen(base + "/api/demo") as resp:
                self.assertEqual(json.load(resp)["kpis"], ["1840", "3", "1"])
            req = urllib.request.Request(
                base + "/api/rescue",
                data=json.dumps({"leftovers": demo_leftovers()}).encode(),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(req) as resp:
                self.assertEqual(json.load(resp)["kpis"][0], "1840")
        finally:
            server.shutdown()


if __name__ == "__main__":
    unittest.main()
