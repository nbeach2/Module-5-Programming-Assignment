import unittest
from my_sum import sum


class TestSum(unittest.TestCase):
    def test_list_int(self):
        data = [1, 2, 3]
        result = sum(data)
        self.assertEqual(result, 6)


if __name__ == "__main__":
    unittest.main()

# The test results show that the program passed the unit test. 
# This means the `sum()` function gave the correct output for the input. 
# The `.` means one test passed, `Ran 1 test` means one test was executed, and `OK` means there were no errors or failures. 