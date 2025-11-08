from typing import Optional

from pydantic import BaseModel, Field


class TaskEstimateRequest(BaseModel):
    task_description: str = Field(
        ..., min_length=10, description="What needs to be built or delivered"
    )
    complexity: str = Field(
        "standard",
        description="optional tag such as prototype, enhancement, or refactor",
    )
    stack: Optional[str] = Field(None, description="Tech stack context (e.g., React + Node)")


class TaskEstimateResponse(BaseModel):
    estimate_range: str
    confidence: str
    summary: str
    assumptions: str
