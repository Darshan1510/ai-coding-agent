"""
Unit tests for the Calculator class.

This module contains comprehensive test cases for all calculator operations,
including basic arithmetic and expression evaluation functionality.
"""

import unittest
from calculator import Calculator


class TestCalculator(unittest.TestCase):
    """Test suite for the Calculator class."""

    def setUp(self):
        """Set up test fixtures - create a Calculator instance before each test."""
        self.calc = Calculator()

    def test_add(self):
        """Test the addition operation with positive, negative, and zero values."""
        self.assertEqual(self.calc.add(2, 3), 5)
        self.assertEqual(self.calc.add(-1, 1), 0)
        self.assertEqual(self.calc.add(0, 0), 0)

    def test_subtract(self):
        """Test the subtraction operation with various scenarios."""
        self.assertEqual(self.calc.subtract(5, 3), 2)
        self.assertEqual(self.calc.subtract(1, 1), 0)
        self.assertEqual(self.calc.subtract(0, 5), -5)

    def test_multiply(self):
        """Test the multiplication operation including edge cases with zero and negative numbers."""
        self.assertEqual(self.calc.multiply(2, 3), 6)
        self.assertEqual(self.calc.multiply(-1, 1), -1)
        self.assertEqual(self.calc.multiply(0, 5), 0)

    def test_divide(self):
        """Test the division operation including decimal results and division by zero error."""
        self.assertEqual(self.calc.divide(6, 3), 2)
        self.assertEqual(self.calc.divide(5, 2), 2.5)
        # Test that division by zero raises ValueError
        with self.assertRaises(ValueError):
            self.calc.divide(5, 0)

    def test_evaluate(self):
        """
        Test complex expression evaluation with proper operator precedence.
        
        Tests include:
        - Mixed operations with correct precedence (multiplication before addition)
        - Division and subtraction
        - Multiple operations in sequence
        - Error handling for division by zero
        - Error handling for invalid expressions
        """
        # Test multiplication takes precedence over addition: 3*2 = 6, then 6+5 = 11
        self.assertEqual(self.calc.evaluate("3*2+5"), 11)
        
        # Test division and subtraction: 10/2 = 5, then 5-1 = 4
        self.assertEqual(self.calc.evaluate("10/2-1"), 4)
        
        # Test multiplication precedence: 3*4 = 12, then 2+12 = 14
        self.assertEqual(self.calc.evaluate("2+3*4"), 14)
        
        # Test left-to-right evaluation for same precedence: 8/2 = 4, then 4*3 = 12
        self.assertEqual(self.calc.evaluate("8/2*3"), 12)
        
        # Test division by zero in expression
        with self.assertRaises(ValueError):
            self.calc.evaluate("5/0")
        
        # Test invalid expression
        with self.assertRaises(ValueError):
            self.calc.evaluate("invalid")


if __name__ == "__main__":
    unittest.main()
