from fastapi import APIRouter, HTTPException
from backend.models.schemas import ChatRequest, ChatResponse
from backend.services.ai_service import get_chat_response

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        assistant_text = await get_chat_response(request)
        return ChatResponse(reply=assistant_text)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
