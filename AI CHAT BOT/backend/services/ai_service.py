import openai
from dotenv import load_dotenv
from backend.models.schemas import ChatRequest
from backend.config import Settings


load_dotenv()
settings = Settings()
openai.api_key = settings.openai_api_key

async def get_chat_response(request: ChatRequest) -> str:
    messages = []
    if request.history:
        for item in request.history:
            if isinstance(item, dict):
                role = item.get("role", "user")
                content = item.get("content")
            else:
                role = getattr(item, "role", "user")
                content = getattr(item, "content", None)

            if role and content:
                messages.append({"role": role, "content": content})

    messages.append({"role": "user", "content": request.prompt})

    if not settings.openai_api_key:
        # Fallback local simple echo
        return f"Echo (local): {request.prompt}"

    # Support both OpenAI v1 and legacy client interfaces
    try:
        response = openai.ChatCompletion.create(
            model=settings.model,
            messages=messages,
            temperature=settings.temperature,
            max_tokens=settings.max_tokens,
        )
    except AttributeError:
        client = openai.OpenAI(api_key=settings.openai_api_key)
        response = client.chat.completions.create(
            model=settings.model,
            messages=messages,
            temperature=settings.temperature,
            max_tokens=settings.max_tokens,
        )

    if hasattr(response, "choices"):
        choices = response.choices
        if not choices or not getattr(choices[0], "message", None):
            raise RuntimeError("No response from OpenAI")
        return choices[0].message.content.strip()

    choices = response.get("choices")
    if not choices or not choices[0].get("message"):
        raise RuntimeError("No response from OpenAI")

    return choices[0]["message"]["content"].strip()
