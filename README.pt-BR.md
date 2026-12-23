# Desk-Agent

Assistente físico de mesa ponta a ponta: **ESP32-S3 (Rust)** integrado a um backend conteinerizado em **Python (FastAPI + Docker)** e **Gemini API** com interação por voz e feedback visual em LED.

> 🇺🇸 [English Version](./README.md)

<!-- TODO (Dia 29): Substituir pelo GIF de 15s da placa na mesa -->
<!-- ![Desk-Agent Demo](./assets/demo.gif) -->

## Arquitetura

```text
[ ESP32-S3 (Rust) ]  --- Wi-Fi (HTTP POST) --->  [ FastAPI + Docker ]  --->  [ Gemini API ]
   INMP441 (Mic I2S)                                /api/v1/chat
   WS2812B (LED RGB) <--- { reply, state, led } --- /api/v1/audio
```

## Mapeamento de Estados do LED

| Estado | Cor | Efeito | Significado |
| :--- | :--- | :--- | :--- |
| `idle` | `#00AAFF` | `pulse` | Aguardando entrada |
| `listening` | `#00FF88` | `solid` | Capturando áudio |
| `thinking` | `#FFAA00` | `pulse` | Aguardando resposta do Gemini |
| `responding` | `#00FF00` | `solid` | Retornando/exibindo resposta |
| `error` | `#FF0000` | `blink` | Erro de requisição ou processamento |

## Como Rodar o Backend Localmente

1. Copie o modelo de variáveis de ambiente e adicione sua chave da API Gemini (configurado com `gemini-3.5-flash-lite` no `.env.example`):
   ```powershell
   Copy-Item .\backend\.env.example .\backend\.env
   ```
2. Suba a API com Docker Compose:
   ```powershell
   docker compose up --build
   ```
3. Acesse a documentação interativa (Swagger) em `http://localhost:8000/docs`.

## Endpoints

- `GET /health` — Verificação de saúde da API
- `GET /api/v1/states` — Retorna o mapa de estados e comandos de LED
- `POST /api/v1/chat` — Prompt de texto (`{ "device_id", "prompt" }`)
- `POST /api/v1/audio` — Upload de áudio multipart (`.wav`, `.mp3`, etc.)

## Roadmap (MVP)

- [x] Backend FastAPI conteinerizado com Docker
- [x] Integração com Gemini API (texto e áudio) e contrato de LED
- [x] Validação do endpoint `POST /api/v1/audio`
- [ ] Firmware ESP32-S3 em Rust (Wi-Fi + HTTP POST via USB)
- [ ] Integração de hardware (microfone `INMP441` + LED `WS2812B`)