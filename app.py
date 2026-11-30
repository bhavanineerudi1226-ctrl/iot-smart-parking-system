from flask import Flask, jsonify, render_template, request
from parking import ParkingLot
import os

app = Flask(__name__)
lot = ParkingLot(slot_count=int(os.getenv("PARKING_SLOTS", "8")))

@app.get("/")
def index():
    return render_template("index.html", slots=lot.snapshot())

@app.get("/api/slots")
def slots():
    return jsonify(lot.snapshot())

@app.post("/api/sensor")
def sensor_update():
    data = request.get_json(silent=True) or {}
    try:
        result = lot.update_slot(int(data["slot_id"]), bool(data["occupied"]))
        return jsonify(result)
    except (KeyError, ValueError, IndexError) as exc:
        return jsonify({"error": str(exc)}), 400

@app.post("/api/simulate")
def simulate():
    return jsonify(lot.simulate())

if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "false").lower() == "true")
