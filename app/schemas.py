from datetime import date
from enum import Enum
from typing import List, Optional

from pydantic import BaseModel, Field


class Priority(str, Enum):
    high = "high"
    medium = "medium"
    low = "low"


class ActionItem(BaseModel):
    title: str = Field(..., description="Short action title")
    owner: Optional[str] = Field(
        default=None, description="Owner name if available in notes"
    )
    priority: Priority = Field(
        default=Priority.medium, description="Estimated task priority"
    )
    deadline: Optional[date] = Field(
        default=None, description="Task deadline as YYYY-MM-DD if inferred"
    )
    notes: Optional[str] = Field(
        default=None, description="Reasoning or extra context for the task"
    )


class MeetingInput(BaseModel):
    meeting_notes: str = Field(..., min_length=20)


class DecomposedMeeting(BaseModel):
    summary: str = Field(..., description="One-paragraph meeting summary")
    decisions: List[str] = Field(default_factory=list)
    commitments: List[str] = Field(default_factory=list)
    follow_ups: List[str] = Field(default_factory=list)


class ActionExtraction(BaseModel):
    action_items: List[ActionItem] = Field(default_factory=list)


class MeetingActionResponse(BaseModel):
    summary: str
    action_items: List[ActionItem]
