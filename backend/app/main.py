from fastapi import FastAPI
from app.schemas import AgentRequest, AgentResponse
from app.services.agent import ask_agent

app = FastAPI(title="Desk-Agent API", version="0.1.0")


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/api/v1/chat", response_model=AgentResponse)
async def chat_with_agent(payload: AgentRequest):
    reply, status = ask_agent(payload.prompt)
    return AgentResponse(reply=reply, status=status)