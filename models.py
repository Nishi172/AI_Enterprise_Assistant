from typing import Optional
from pydantic import BaseModel


class AskRequest(BaseModel):
    question: str


class LLMResponse(BaseModel):
    intent: str
    employee_id: Optional[str] = ""
    issue: Optional[str] = ""
    response: Optional[str] = ""