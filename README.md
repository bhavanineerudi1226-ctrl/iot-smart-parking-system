# IoT-Based Smart Parking System

A Flask dashboard that tracks parking-slot occupancy, accepts sensor updates through a REST endpoint, and simulates ultrasonic/IR sensor activity. An ESP32/HC-SR04 Arduino sketch is included as a hardware starting point.

## Features
- Live availability and occupancy dashboard
- REST endpoint to update individual sensor states
- Sensor simulation for testing without hardware
- ESP32 ultrasonic sensor firmware example
- Unit tests for parking occupancy logic

## Tech stack
Python, Flask, JavaScript, HTML/CSS, Embedded C/C++ (Arduino), pytest.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000.

## API
- `GET /api/slots` — returns all slot states
- `POST /api/sensor` — JSON: `{"slot_id": 1, "occupied": true}`
- `POST /api/simulate` — generates sample occupancy

## Hardware
Open `firmware/esp32_ultrasonic.ino` in Arduino IDE, select your ESP32 board, set the correct pins, and connect an HC-SR04. This sketch prints JSON-like sensor data to Serial; it does not automatically send data over Wi-Fi to Flask. Add Wi-Fi/MQTT or an HTTP client for a real deployment. Check voltage compatibility and use a divider on the HC-SR04 Echo pin before connecting it to a 3.3V ESP32 input.

## Tests
```bash
pytest
```

## Limitations
The default app stores state in memory and resets when restarted. It is a portfolio demo, not a production parking system. Add persistent storage, authentication, hardware messaging, and deployment security before real use.
