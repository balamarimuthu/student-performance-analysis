import unittest
import sys
import os

# Add the parent directory to the sys.path to allow imports from the 'school_system' module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from school_system import Student

class TestStudent(unittest.TestCase):

    def test_calculate_grade(self):
        # Test case for "Excellent" grade
        student1 = Student("Bala", {"Maths": 95, "Science": 90, "English": 92, "Tamil": 98, "Social": 89})
        self.assertEqual(student1.calculate_grade(), "Excellent")

        # Test case for "Good" grade
        student2 = Student("Alex", {"Maths": 80, "Science": 75, "English": 85, "Tamil": 78, "Social": 79})
        self.assertEqual(student2.calculate_grade(), "Good")

        # Test case for "Average" grade
        student3 = Student("John", {"Maths": 60, "Science": 55, "English": 65, "Tamil": 58, "Social": 59})
        self.assertEqual(student3.calculate_grade(), "Average")

        # Test case for "Poor" grade
        student4 = Student("Doe", {"Maths": 40, "Science": 35, "English": 45, "Tamil": 38, "Social": 39})
        self.assertEqual(student4.calculate_grade(), "Poor")

        # Test case for "Fail" grade
        student5 = Student("Jane", {"Maths": 30, "Science": 25, "English": 34, "Tamil": 28, "Social": 29})
        self.assertEqual(student5.calculate_grade(), "Fail")

if __name__ == '__main__':
    unittest.main()
