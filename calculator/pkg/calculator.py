"""
Calculator module that provides basic arithmetic operations and expression evaluation.

This module uses Python's AST (Abstract Syntax Tree) to safely parse and evaluate
mathematical expressions with proper operator precedence.
"""

import ast


class Calculator:
    """
    A calculator class that performs basic arithmetic operations and evaluates
    mathematical expressions with proper operator precedence.
    """

    def add(self, a, b):
        """
        Add two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            The sum of a and b
        """
        return a + b

    def subtract(self, a, b):
        """
        Subtract the second number from the first.

        Args:
            a: Number to subtract from
            b: Number to subtract

        Returns:
            The difference of a and b
        """
        return a - b

    def multiply(self, a, b):
        """
        Multiply two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            The product of a and b
        """
        return a * b

    def divide(self, a, b):
        """
        Divide the first number by the second.

        Args:
            a: Numerator
            b: Denominator

        Returns:
            The quotient of a and b

        Raises:
            ValueError: If b is zero (division by zero)
        """
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    def evaluate(self, expression):
        """
        Evaluate a mathematical expression string with proper operator precedence.
        
        Supports +, -, *, / operators. Uses Python's AST for safe evaluation.
        Multiplication and division have higher precedence than addition and subtraction.

        Args:
            expression: A string containing a mathematical expression (e.g., "3*2+5")

        Returns:
            The numerical result of the evaluated expression

        Raises:
            ValueError: If the expression is invalid or contains unsupported operators

        Examples:
            >>> calc = Calculator()
            >>> calc.evaluate("3*2+5")
            11
            >>> calc.evaluate("10/2-1")
            4.0
        """
        try:
            # Parse the expression into an AST
            tree = ast.parse(expression, mode='eval')
            return self._eval_node(tree.body)
        except:
            raise ValueError("Invalid expression")

    def _eval_node(self, node):
        """
        Recursively evaluate an AST node.

        This private method traverses the AST tree and evaluates each node,
        handling binary operations and constants.

        Args:
            node: An AST node to evaluate

        Returns:
            The numerical result of evaluating the node

        Raises:
            ValueError: If the node type or operator is unsupported, or division by zero occurs
        """
        # Handle binary operations (e.g., a + b, a * b)
        if isinstance(node, ast.BinOp):
            # Recursively evaluate left and right operands
            left = self._eval_node(node.left)
            right = self._eval_node(node.right)
            
            # Determine the operation and apply it
            if isinstance(node.op, ast.Add):
                return left + right
            elif isinstance(node.op, ast.Sub):
                return left - right
            elif isinstance(node.op, ast.Mult):
                return left * right
            elif isinstance(node.op, ast.Div):
                if right == 0:
                    raise ValueError("Cannot divide by zero")
                return left / right
            else:
                raise ValueError("Unsupported operator")
        
        # Handle constant values (numbers)
        elif isinstance(node, ast.Constant):
            return node.value
        
        # Unsupported node type
        else:
            raise ValueError("Unsupported node")