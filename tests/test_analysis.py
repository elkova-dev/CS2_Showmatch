import unittest
from analysis.analyze_case import model, validate_data, read, SCENARIOS

class ModelTests(unittest.TestCase):
    def setUp(self):
        self.rows = read("financial_model/scenario_assumptions.csv")
    def inputs(self, scenario):
        return {r["input"]: float(r[scenario]) for r in self.rows}
    def test_baseline(self):
        expected = [(-4700, 37125), (22100, 48625), (63400, 62000)]
        for scenario, (contribution, fee) in zip(SCENARIOS, expected):
            with self.subTest(scenario=scenario):
                out = model(self.inputs(scenario))
                self.assertEqual(out["contribution"], contribution)
                self.assertEqual(out["target_margin_fee"], fee)
    def test_target_identity(self):
        for scenario in SCENARIOS:
            v = self.inputs(scenario); out = model(v)
            rev = out["target_margin_fee"] + v["other_commercial_revenue"]
            self.assertAlmostEqual((rev-out["total_cost"])/rev, v["target_contribution_margin"])
    def test_zero_revenue(self):
        v = self.inputs("base"); v["sponsor_package_revenue"] = v["other_commercial_revenue"] = 0
        self.assertIsNone(model(v)["margin"])
    def test_invalid_target(self):
        v = self.inputs("base"); v["target_contribution_margin"] = 1
        with self.assertRaises(ValueError): model(v)
    def test_negative_cost(self):
        v = self.inputs("base"); v["creative_design_cost"] = -1
        with self.assertRaises(ValueError): model(v)
    def test_data_checks(self):
        self.assertTrue(all(validate_data().values()))

if __name__ == "__main__": unittest.main()
