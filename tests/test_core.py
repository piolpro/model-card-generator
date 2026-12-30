import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from model_card_generator.core import benchmark_rows, comparison_table, render_model_card

class CardTests(unittest.TestCase):
    def report(self):
        return {"name":"q4", "summary":{"ttft_p50":0.2,"tokens_per_second_mean":42,"runs":3}}

    def test_rows_and_table(self):
        rows = benchmark_rows([self.report()])
        self.assertEqual(rows[0]["name"], "q4")
        self.assertIn("42.00", comparison_table(rows))

    def test_card_contains_evidence(self):
        card = render_model_card("model", [self.report()], ["bench.json"])
        self.assertIn("# Model card: model", card)
        self.assertIn("bench.json", card)
        self.assertIn("Limitations", card)

    def test_missing_is_not_zero(self):
        table = comparison_table(benchmark_rows([{"name":"partial","summary":{"ttft_p50":0}}]))
        self.assertIn("| partial | 0.000 | N/A | N/A |", table)

if __name__ == "__main__":
    unittest.main()
