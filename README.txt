FastAPI WebSocket backend for Signal Trading App
-----------------------------------------------
Files:
- ws_server.py : FastAPI app with WebSocket endpoint /ws/signals and /signal/simulate to broadcast test signals.
- requirements.txt : minimal requirements to run the server.
- simulate_sender.py : optional script to POST test signals every 10 seconds.

Run server:
1. python3 -m venv venv
2. source venv/bin/activate
3. pip install -r requirements.txt
4. uvicorn ws_server:app --reload --port 8000

Test:
- Connect Android client to ws://10.0.2.2:8000/ws/signals (emulator) or ws://127.0.0.1:8000/ws/signals for local clients.
- Use simulate_sender.py to send signals to /signal/simulate which will be broadcast via WebSocket.
