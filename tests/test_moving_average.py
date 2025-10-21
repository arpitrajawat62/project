# Import the unittest module (Python's built-in testing framework)
import unittest

# Import the function we want to test
from app.utils import calculate_moving_average

# Create a class to group our tests. It should inherit from unittest.TestCase
class TestMovingAverage(unittest.TestCase):

    # Test case 1: Normal case with enough data
    def test_moving_average_normal(self):
        data = [1, 2, 3, 4, 5]  # Our input data
        window = 3  # Moving average window size
        result = calculate_moving_average(data, window)
        expected = [2.0, 3.0, 4.0]  # What we expect as output
        self.assertEqual(result, expected)  # Check if result matches expectation

    # Test case 2: Not enough data for the window size
    def test_moving_average_not_enough_data(self):
        data = [1, 2]  # Only 2 data points
        window = 3  # Window size is larger than data length
        result = calculate_moving_average(data, window)
        expected = []  # Should return an empty list
        self.assertEqual(result, expected)

# This allows us to run the tests directly by executing the file
if __name__ == "__main__":
    unittest.main()
