import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from analyzer import analyze_log


class TestAnalyzer(unittest.TestCase):
    def test_sample_log(self):
        report = analyze_log(Path("sample_logs/app_sample.log"))
        self.assertEqual(report["total_lines"], 7)
        self.assertEqual(
            report["log_levels"],
            {"INFO": 4, "WARNING": 1, "ERROR": 2}
        )

    def test_empty_log(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "empty.log"
            path.write_text("", encoding="utf-8")
            report = analyze_log(path)
            self.assertEqual(report["total_lines"], 0)


if __name__ == "__main__":
    unittest.main()
