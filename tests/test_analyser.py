# Test results:
# test_analyse_twice ... ok
# test_result_has_required_keys ... ok
# test_result_is_not_empty ... ok
# test_total_students ... ok
#
# Ran 4 tests
#
# OK

import unittest
from analytics.analyser import TopStudentsAnalyser

class TestAnalyser(unittest.TestCase):
    def setUp(self):
        self.sample = [
            {"student_id": "S1", "GPA": "3.9"},
            {"student_id": "S2", "GPA": "2.5"},
            {"student_id": "S3", "GPA": "4.0"},
            {"student_id": "S4", "GPA": "3.1"},
            {"student_id": "S5", "GPA": "3.8"}
        ]

    def test_result_is_not_empty(self):
        analyser = TopStudentsAnalyser(self.sample)
        analyser.analyse()
        self.assertNotEqual(analyser.result, {})

    def test_total_students(self):
        analyser = TopStudentsAnalyser(self.sample)
        analyser.analyse()
        self.assertEqual(analyser.result["total_students"], 5)

    def test_result_has_required_keys(self):
        analyser = TopStudentsAnalyser(self.sample)
        analyser.analyse()
        self.assertIn("top_10", analyser.result)

    def test_analyse_twice(self):
        analyser = TopStudentsAnalyser(self.sample)
        analyser.analyse()
        result1 = analyser.result.copy()
        analyser.analyse()
        self.assertEqual(analyser.result, result1)

if __name__ == "__main__":
    unittest.main()