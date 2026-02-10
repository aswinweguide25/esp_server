from flask import Flask, render_template, request, jsonify
from mqtt_client import client
from state import devices, ensure_device

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/devices")
def get_devices():
    return jsonify(devices)

@app.route("/api/led", methods=["POST"])
def control_led():
    try:
        data = request.get_json(force=True)
        esp = str(data.get("esp"))
        led = str(data.get("led"))
        state = data.get("state")

        if not esp or not led or state not in ["ON", "OFF"]:
            return jsonify({"error": "Invalid payload"}), 400

        ensure_device(esp)

        topic = f"esp32/{esp}/led/{led}"
        client.publish(topic, state)
        devices[esp]["leds"][led] = state

        return jsonify({"success": True})
    except Exception as e:
        print("LED API error:", e)
        return jsonify({"error": "Server error"}), 500

# ✅ ADD ESP (OPTION A)
@app.route("/api/add-esp", methods=["POST"])
def add_esp():
    try:
        data = request.get_json(force=True)
        esp = str(data.get("esp"))

        if not esp:
            return jsonify({"error": "Invalid ESP ID"}), 400

        ensure_device(esp)
        return jsonify({"success": True})
    except Exception as e:
        print("Add ESP error:", e)
        return jsonify({"error": "Server error"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
