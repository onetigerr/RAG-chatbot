from typing import List, Optional

from pydantic import BaseModel, Field


class AnswerRequest(BaseModel):
    user_id: Optional[str] = Field(default=None, description="Channel-specific user id")
    channel: Optional[str] = Field(default="http", description="Source channel, e.g., telegram|http")
    text: str = Field(description="User question text")
    lang: Optional[str] = Field(default=None, description="ISO language code")


class Citation(BaseModel):
    title: str
    url: str


class AnswerResponse(BaseModel):
    answer: str
    confidence: float
    citations: List[Citation]
    fallback: bool

