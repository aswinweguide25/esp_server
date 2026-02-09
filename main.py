from flask import Flask, render_template, request, jsonify
from mqtt_client import client
from state import devices

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/devices")
def get_devices():
    return jsonify(devices)

@app.route("/api/led", methods=["POST"])
def control_led():
    data = request.json
    esp = data["esp"]
    led = data["led"]
    state = data["state"]

    topic = f"esp32/{esp}/led/{led}"
    client.publish(topic, state)

    devices[esp]["leds"][led] = state
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
