from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware

from rag import RagService


app = FastAPI(title="RAG Backend API", version="1.0.0")

# If you have an H5/admin frontend, CORS is useful.
# WeChat mini-program requests are usually not blocked by browser CORS,
# but keeping this enabled helps with local debugging.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


rag_service = RagService()


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=1, description="User question")
    session_id: str = Field(default="user_001", min_length=1, description="Conversation session id")


class ChatResponse(BaseModel):
    answer: str


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest) -> ChatResponse:
    try:
        session_config = {
            "configurable": {
                "session_id": req.session_id
            }
        }
        answer = rag_service.chain.invoke({"input": req.question}, session_config)
        return ChatResponse(answer=answer)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"chat failed: {exc}") from exc
