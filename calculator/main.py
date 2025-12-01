#!/usr/bin/env python3
"""
Calculator CLI Application

A command-line interface for evaluating mathematical expressions.
Supports basic arithmetic operations (+, -, *, /) with proper operator precedence.

Usage:
    python main.py "<expression>"

Examples:
    python main.py "3*2+5"      # Returns: 11
    python main.py "10/2-1"     # Returns: 4.0
    python main.py "2+3*4"      # Returns: 14
"""

import sys
from pkg.calculator import Calculator


def main():
    """
    Main entry point for the calculator CLI application.
    
    Parses command-line arguments, evaluates the mathematical expression,
    and prints the result or error message.
    """
    # Check if an expression argument was provided
    if len(sys.argv) < 2:
        print("Usage: python main.py \"<expression>\"")
        print("Example: python main.py \"3*2+5\"")
        sys.exit(1)

    # Get the expression from command-line arguments
    expression = sys.argv[1]

    # Create a Calculator instance
    calc = Calculator()

    try:
        # Evaluate the expression and print the result
        result = calc.evaluate(expression)
        print(f"Result: {result}")
    except ValueError as e:
        # Handle errors (invalid expressions or division by zero)
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
