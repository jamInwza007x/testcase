import unittest
from solution import fizz_buzz, staircase, cat_and_mouse

class TestMyWork(unittest.TestCase):

    def test_fizz_buzz_cases(self):
        self.assertEqual(fizz_buzz(15), "FizzBuzz")
        self.assertEqual(fizz_buzz(3), "Fizz")
        self.assertEqual(fizz_buzz(5), "Buzz")
        self.assertEqual(fizz_buzz(2), "2")
        self.assertEqual(fizz_buzz(0), "FizzBuzz") 

    def test_staircase_cases(self):
        self.assertEqual(staircase(3, "#"), "  #\n ##\n###")
        self.assertEqual(staircase(1, "*"), "*")
        self.assertEqual(staircase(0, "#"), "")
        self.assertEqual(staircase(-1, "#"), "")

    def test_cat_mouse_cases(self):
        self.assertEqual(cat_and_mouse(1, 5, 2), "Cat A")
        self.assertEqual(cat_and_mouse(1, 5, 4), "Cat B")
        self.assertEqual(cat_and_mouse(1, 3, 2), "Mouse C")
        self.assertEqual(cat_and_mouse(10, 10, 10), "Mouse C")

if __name__ == '__main__':
    unittest.main()