from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import time
import random

app = FastAPI()

# CORS agar Expo bisa connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

clients = []

@app.websocket("/ws/signals")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    clients.append(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        clients.remove(websocket)

@app.get("/broadcast")
async def broadcast_signal():
    sample_signals = [
        {"symbol": "EURUSD", "side": "BUY"},
        {"symbol": "GBPUSD", "side": "SELL"},
        {"symbol": "USDJPY", "side": "BUY"},
        {"symbol": "XAUUSD", "side": "SELL"},
        {"symbol": "BTCUSD", "side": "BUY"},
    ]
    signal = random.choice(sample_signals)
    signal.update({
        "confidence": round(random.uniform(0.6, 0.9), 2),
        "targetZone": {"priceMin": 1.1000, "priceMax": 1.1200},
        "timestamp": time.time()
    })

    for ws in clients:
        await ws.send_json(signal)
    return {"status": "ok", "signal": signal}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
