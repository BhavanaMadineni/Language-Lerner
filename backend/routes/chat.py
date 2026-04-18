from fastapi import APIRouter
from models.chat_models import ChatRequest, ChatResponse
from services.llm_service import get_ai_response, build_message
from services.memory_service import get_history, add_message, trim_history
import json

router = APIRouter()

@router.post("/chat", response_model= ChatResponse)
def chat(req: ChatRequest):
    conversation_id = req.conversation_id
    history = get_history(conversation_id)
    history = trim_history(history)
    try:
        messages = build_message(
            history,
            req.message,
            req.language,
            req.level,
            req.scenario,
            req.character
        )

        ai_output = get_ai_response(messages)

        add_message(conversation_id, "user", req.message)
        add_message(conversation_id, "assistant", json.dumps(ai_output))
        # print(messages)
        updated_history = get_history(conversation_id)
        print(updated_history)

        return ChatResponse(
            reply=ai_output["reply"],
            correction=ai_output["correction"],
            tips=ai_output["tips"]
        )
    except Exception as e:
        return ChatResponse(
            reply="Sorry, something went wrong. Please try again.",
            correction=req.message,
            tips=["Try using a simpler sentence"]
        )