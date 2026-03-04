from typing import List
from pydantic import BaseModel, Field


class AddRequest(BaseModel):
    """Request model for addition operation."""

    numbers: List[float] = Field(..., min_length=1, description="List of numbers to add")


class AddResponse(BaseModel):
    """Response model for addition operation."""

    result: float = Field(..., description="Sum of all numbers")
    count: int = Field(..., description="Count of numbers added")
