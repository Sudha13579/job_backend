from fastapi import APIRouter, Depends
from app.schemas import ChatRequest, ChatResponse
from app.auth import get_current_user
from app.rag.rag_engine import generate_answer

router = APIRouter(prefix="/chatbot", tags=["Interview Chatbot"])


@router.post("/ask", response_model=ChatResponse)
def ask_chatbot(payload: ChatRequest, user: dict = Depends(get_current_user)):
    result = generate_answer(payload.question, payload.role_target)
    return ChatResponse(answer=result["answer"], sources=result["sources"])