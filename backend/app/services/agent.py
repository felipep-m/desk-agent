from google import genai
from google.genai import types
from app.config import settings
from app.schemas import AgentState, LedCommand

SYSTEM_PROMPT = (
    "Você é o Desk-Agent, um assistente de mesa físico movido por um ESP32-S3. "
    "Responda em português do Brasil de forma amigável, direta e curta "
    "(no máximo 2 frases), sem usar Markdown, negrito ou emojis, pois sua "
    "resposta será exibida em uma pequena tela ou lida em voz alta."
)

# Mapa padrão de estados -> comando de LED (pronto para WS2812B)
STATE_LED_MAP: dict[AgentState, LedCommand] = {
    "idle": LedCommand(color="#00AAFF", effect="pulse"),       # azul suave
    "listening": LedCommand(color="#00FF88", effect="solid"),  # verde fixo
    "thinking": LedCommand(color="#FFAA00", effect="pulse"),   # âmbar pulsando
    "responding": LedCommand(color="#00FF00", effect="solid"), # verde brilhante
    "error": LedCommand(color="#FF0000", effect="blink"),      # vermelho piscando
}

client = genai.Client(api_key=settings.gemini_api_key)


def get_led_for_state(state: AgentState) -> LedCommand:
    return STATE_LED_MAP.get(state, STATE_LED_MAP["idle"])


def ask_agent(prompt: str) -> tuple[str, AgentState, LedCommand]:
    """
    Envia o prompt do usuário para o Gemini e retorna (resposta, estado, comando_led).
    """
    try:
        response = client.models.generate_content(
            model=settings.gemini_model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.7,
                max_output_tokens=120,
            ),
        )
        reply = (response.text or "").strip()
        if not reply:
            state: AgentState = "idle"
            return "Não entendi muito bem. Pode repetir?", state, get_led_for_state(state)

        state = "responding"
        return reply, state, get_led_for_state(state)
    except Exception as exc:
        print(f"[Desk-Agent Error] {exc}")
        state = "error"
        return "Tive um problema ao falar com meu cérebro agora.", state, get_led_for_state(state)

def ask_agent_audio(
    audio_bytes: bytes, mime_type: str = "audio/wav"
) -> tuple[str, AgentState, LedCommand]:
        
    try:
        audio_part = types.Part.from_bytes(
            data=audio_bytes,
            mime_type=mime_type,
        )
        response = client.models.generate_content(
            model=settings.gemini_model,
            contents=[
                "Ouça o áudio do usuário e responda diretamente ao pedido dele.",
                audio_part,
            ],
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.7,
                max_output_tokens=120,
            ),
        )
        reply = (response.text or "").strip()
        if not reply:
            state: AgentState = "idle"
            return "Não consegui entender o áudio. Pode repetir?", state, get_led_for_state(state)

        state = "responding"
        return reply, state, get_led_for_state(state)
    except Exception as exc:
        print(f"[Desk-Agent Audio Error] {exc}")
        state = "error"
        return "Tive um problema ao processar o áudio agora.", state, get_led_for_state(state)