# Simple simulator to POST signals to the backend /signal/simulate endpoint.
# Usage: python3 simulate_sender.py
import requests, time, json

URL = "http://127.0.0.1:8000/signal/simulate"

example_signal = {
  "symbol": "BTCUSDT",
  "side": "SELL",
  "confidence": 0.85,
  "targetZone": {"priceMin": 56000.0, "priceMax": 56300.0, "center": 56150.0, "firstSeenIndex": 1000, "lastTouchedIndex": 1000},
  "timestamp": int(time.time())
}

if __name__ == '__main__':
    while True:
        resp = requests.post(URL, json=example_signal)
        print('Posted, status:', resp.status_code, 'resp:', resp.text)
        time.sleep(10)
