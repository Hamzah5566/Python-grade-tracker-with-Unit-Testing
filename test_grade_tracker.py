"""Unit tests for the weighted grade calculation.

Run with:
    python -m unittest test_grade_tracker -v
"""

import unittest

from grade_tracker import myStudent, calculate_grades


class TestGradeCalculation(unittest.TestCase):
    """The assessment weights are Quiz 10%, Project 20%, Practical 20%, Final Exam 50%."""

    def setUp(self):
        # Quiz 85, Project 90, Final 78, Practical 82
        self.student = myStudent("Programming", 85.0, 90.0, 78.0, 82.0)

    def test_quiz_contributes_ten_percent(self):
        self.assertAlmostEqual(self.student.quizPercentage(), 8.5)

    def test_project_contributes_twenty_percent(self):
        self.assertAlmostEqual(self.student.projectPercentage(), 18.0)

    def test_practical_contributes_twenty_percent(self):
        self.assertAlmostEqual(self.student.practicalPercentage(), 16.4)

    def test_final_exam_contributes_fifty_percent(self):
        self.assertAlmostEqual(self.student.finalExamPercentage(), 39.0)

    def test_final_mark_is_the_sum_of_the_weighted_parts(self):
        # 8.5 + 18.0 + 16.4 + 39.0
        self.assertAlmostEqual(self.student.calculate_Final_mark(), 81.9)

    def test_full_marks_give_one_hundred(self):
        # The weights must add up to exactly 100%.
        perfect = myStudent("Programming", 100.0, 100.0, 100.0, 100.0)
        self.assertAlmostEqual(perfect.calculate_Final_mark(), 100.0)

    def test_zero_marks_give_zero(self):
        empty = myStudent("Programming", 0.0, 0.0, 0.0, 0.0)
        self.assertAlmostEqual(empty.calculate_Final_mark(), 0.0)


class TestCalculateGrades(unittest.TestCase):

    def test_returns_a_final_mark_per_module(self):
        students = [
            myStudent("Programming", 85.0, 90.0, 78.0, 82.0),
            myStudent("Databases", 100.0, 100.0, 100.0, 100.0),
        ]

        grades = calculate_grades(students)

        self.assertEqual(set(grades), {"Programming", "Databases"})
        self.assertAlmostEqual(grades["Programming"], 81.9)
        self.assertAlmostEqual(grades["Databases"], 100.0)

    def test_an_empty_list_produces_no_grades(self):
        self.assertEqual(calculate_grades([]), {})


if __name__ == "__main__":
    unittest.main()
