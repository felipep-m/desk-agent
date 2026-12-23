from fastapi import FastAPI, File, HTTPException, UploadFile
from app.schemas import AgentRequest, AgentResponse, AgentState, LedCommand
from app.services.agent import STATE_LED_MAP, ask_agent, ask_agent_audio

app = FastAPI(title="Desk-Agent API", version="0.3.0")


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.get("/api/v1/states", response_model=dict[AgentState, LedCommand])
async def get_led_states():
    """Retorna o mapa de cores e efeitos de LED para cada estado do agente."""
    return STATE_LED_MAP


@app.post("/api/v1/chat", response_model=AgentResponse)
async def chat_with_agent(payload: AgentRequest):
    reply, state, led = ask_agent(payload.prompt)
    return AgentResponse(reply=reply, state=state, led=led)


@app.post("/api/v1/audio", response_model=AgentResponse)
async def audio_with_agent(file: UploadFile = File(...)):
    """Recebe um arquivo .wav do ESP32-S3 e envia direto para o Gemini."""
    audio_bytes = await file.read()
    if not audio_bytes:
        raise HTTPException(status_code=400, detail="Arquivo de áudio vazio.")

    mime_type = file.content_type or "audio/wav"
    if not mime_type.startswith("audio/"):
        mime_type = "audio/wav"

    reply, state, led = ask_agent_audio(audio_bytes, mime_type=mime_type)
    return AgentResponse(reply=reply, state=state, led=led)