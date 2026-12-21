from pydantic import BaseModel

class LedCommand(BaseModel):
    color: str = "#00FF00"   # hex pronto para o ESP32-S3 parsear
    effect: str = "solid"    # solid | blink | pulse | off

class AgentRequest(BaseModel):
    device_id: str = "esp32-s3-01"
    prompt: str

class AgentResponse(BaseModel):
    reply: str
    state: str = "idle"      # listening | thinking | responding | error
    led: LedCommand = LedCommand()