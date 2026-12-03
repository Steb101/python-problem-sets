import unittest
import io
import sys
from printing import print_values_in_range, print_reversed_list

class Test_values_in_range(unittest.TestCase):
    def setUp(self):
        self.output = io.StringIO()
        sys.stdout = self.output

    def test_normal_range(self):
        print_values_in_range(0, 5, 1)
        self.assertEqual(self.output.getvalue().strip(), "0\n1\n2\n3\n4")

    def test_large_step(self):
        print_values_in_range(0, 10, 5)
        self.assertEqual(self.output.getvalue().strip(), "0\n5")

    def test_no_output(self):
        print_values_in_range(5, 0, 1)
        self.assertEqual(self.output.getvalue().strip(), "")



class Test_print_reversed_list(unittest.TestCase):
    def setUp(self):
        self.output = io.StringIO()
        sys.stdout = self.output

    def test_empty_list(self):
        print_reversed_list([])
        self.assertEqual(self.output.getvalue().strip(), "")

    def test_single_element(self):
        print_reversed_list(["hello"])
        self.assertEqual(self.output.getvalue().strip(), "olleh")

    def test_multiple_elements(self):
        print_reversed_list(["hello", "world"])
        self.assertEqual(self.output.getvalue().strip(), "olleh\ndlrow")

    def test_numerical_list(self):
        print_reversed_list(["123", "456"])
        self.assertEqual(self.output.getvalue().strip(), "321\n654")






if __name__ == '__main__':
    unittest.main()