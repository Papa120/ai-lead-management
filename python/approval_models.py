
from typing import Literal

from pydantic import BaseModel, Field


class ReviewDecision(BaseModel):
    decision: Literal["APPROVED", "REJECTED"]

    final_reply: str | None = Field(
        default=None,
        max_length=5000
    )

    reviewer: str = Field(
        min_length=2,
        max_length=100
    )
