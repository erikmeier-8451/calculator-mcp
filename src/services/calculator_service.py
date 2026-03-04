from typing import List


class CalculatorService:
    """Core calculation logic shared by REST and MCP interfaces."""

    @staticmethod
    def add(numbers: List[float]) -> float:
        """
        Add a list of numbers together.

        Args:
            numbers: List of numbers to sum

        Returns:
            Sum of all numbers

        Raises:
            ValueError: If the list is empty
        """
        if not numbers:
            raise ValueError("Cannot add empty list of numbers")

        return sum(numbers)
