from typing import List
from src.services import CalculatorService


def register_tools(mcp):
    """Register MCP tools for calculator operations."""

    @mcp.tool()
    def add(numbers: List[float]) -> float:
        """
        Add a list of numbers together.

        Args:
            numbers: List of numbers to sum

        Returns:
            Sum of all numbers
        """
        return CalculatorService.add(numbers)
