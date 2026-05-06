import pydantic
from typing import List, Optional, Dict, Any


class ChatHistoryItem(pydantic.BaseModel):
    role: str
    content: str


class ChatRequest(pydantic.BaseModel):
    prompt: str
    history: Optional[List[ChatHistoryItem]] = None


class ChatResponse(pydantic.BaseModel):
    reply: str
