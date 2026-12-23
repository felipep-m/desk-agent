from typing import Literal
from pydantic import BaseModel, Field

AgentState = Literal["idle", "listening", "thinking", "responding", "error"]
LedEffect = Literal["solid", "blink", "pulse", "off"]


class LedCommand(BaseModel):
    color: str = Field(default="#00FF88", description="Cor hexadecimal RGB para o WS2812B")
    effect: LedEffect = "solid"


class AgentRequest(BaseModel):
    device_id: str = "esp32-s3-01"
    prompt: str


class AgentResponse(BaseModel):
    reply: str
    state: AgentState = "responding"
    led: LedCommand = Field(default_factory=LedCommand)