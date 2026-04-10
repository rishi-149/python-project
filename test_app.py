import unittest

from app import add, subtract, max_of_two

class TestApp(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(5, 2), 3)

    def test_max_of_two(self):
        self.assertEqual(max_of_two(7, 4), 7)
        self.assertEqual(max_of_two(3, 9), 9)

if __name__ == '__main__':
    unittest.main()