# Desk-Agent

End-to-end AI desk assistant bridging embedded **Rust (ESP32-S3)** with a containerized **Python (FastAPI)** backend and **Gemini API** for real-time voice interaction and LED feedback.

> 🇧🇷 [Versão em Português](./README.pt-BR.md)

<!-- TODO (Day 29): Replace with 15s demo GIF -->
<!-- ![Desk-Agent Demo](./assets/demo.gif) -->

## Architecture

```text
[ ESP32-S3 (Rust) ]  --- Wi-Fi (HTTP POST) --->  [ FastAPI + Docker ]  --->  [ Gemini API ]
   INMP441 (I2S Mic)                                /api/v1/chat
   WS2812B (RGB LED) <--- { reply, state, led } --- /api/v1/audio
```

## LED State Mapping

| State | Color | Effect | Meaning |
| :--- | :--- | :--- | :--- |
| `idle` | `#00AAFF` | `pulse` | Waiting for input |
| `listening` | `#00FF88` | `solid` | Capturing audio |
| `thinking` | `#FFAA00` | `pulse` | Waiting for Gemini response |
| `responding` | `#00FF00` | `solid` | Returning/displaying reply |
| `error` | `#FF0000` | `blink` | Request or processing error |

## Running the Backend Locally

1. Copy the environment template and add your Gemini API key (configured with `gemini-3.5-flash-lite` by default in `.env.example`):
   ```powershell
   Copy-Item .\backend\.env.example .\backend\.env
   ```
2. Start the API with Docker Compose:
   ```powershell
   docker compose up --build
   ```
3. Open the interactive Swagger docs at `http://localhost:8000/docs`.

## Endpoints

- `GET /health` — Health check
- `GET /api/v1/states` — Returns the state-to-LED command map
- `POST /api/v1/chat` — Text prompt (`{ "device_id", "prompt" }`)
- `POST /api/v1/audio` — Multipart audio upload (`.wav`, `.mp3`, etc.)

## Roadmap (MVP)

- [x] FastAPI backend containerized with Docker
- [x] Gemini API integration (text & audio) with LED state contract
- [x] `POST /api/v1/audio` verification
- [ ] ESP32-S3 firmware in Rust (Wi-Fi + HTTP POST via USB)
- [ ] Hardware integration (`INMP441` mic + `WS2812B` LED)