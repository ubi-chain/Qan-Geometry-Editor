import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "generate_synthetic_tasks.py"
spec = importlib.util.spec_from_file_location("synthetic_generator", SCRIPT)
generator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generator)


class SyntheticGeneratorTests(unittest.TestCase):
    def test_same_seed_produces_same_rows(self):
        self.assertEqual(generator.make_rows(50, 123), generator.make_rows(50, 123))

    def test_different_seed_changes_rows(self):
        self.assertNotEqual(generator.make_rows(50, 123), generator.make_rows(50, 456))

    def test_schema_and_label_range(self):
        rows = generator.make_rows(100, 42)
        self.assertEqual(len(rows), 100)
        for row in rows:
            self.assertEqual(len(row), len(generator.FIELDS))
            self.assertIn(row[-1], (0, 1, 2))
            self.assertGreaterEqual(row[4], 0.25)
            self.assertLessEqual(row[4], 1.0)


if __name__ == "__main__":
    unittest.main()
