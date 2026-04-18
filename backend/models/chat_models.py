from pydantic import BaseModel
from typing import List, Optional

class ChatRequest(BaseModel):
    message: str
    language: str = "English"
    level: str = "Beginner"
    scenario: Optional[str] = "General"
    character: Optional[str] = "tutor"
    conversation_id: str

class ChatResponse(BaseModel):
    reply: str
    correction: str
    tips: List[str]