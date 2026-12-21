from google import genai
from google.genai import types
from app.config import settings

SYSTEM_PROMPT = (
    "Você é o Desk-Agent, um assistente de mesa físico movido por um ESP32-S3. "
    "Responda em português do Brasil de forma amigável, direta e curta "
    "(no máximo 2 frases), sem usar Markdown, negrito ou emojis, pois sua "
    "resposta será exibida em uma pequena tela ou lida em voz alta."
)

client = genai.Client(api_key=settings.gemini_api_key)


def ask_agent(prompt: str) -> tuple[str, str]:
    """
    Envia o prompt do usuário para o Gemini e retorna (resposta, status).
    O status pode ser usado pelo ESP32-S3 para controlar LEDs ou expressões.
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
            return "Não entendi muito bem. Pode repetir?", "idle"
        return reply, "happy"
    except Exception as exc:
        print(f"[Desk-Agent Error] {exc}")
        return "Tive um problema ao falar com meu cérebro agora.", "error"