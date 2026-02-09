import paho.mqtt.client as mqtt
from state import devices, ensure_device

BROKER = "broker.hivemq.com"
PORT = 1883

def on_connect(client, userdata, flags, rc):
    print("✅ MQTT connected with code", rc)
    client.subscribe("esp32/+/status")
    client.subscribe("esp32/+/led/+")

def on_message(client, userdata, msg):
    try:
        topic = msg.topic
        payload = msg.payload.decode().strip()

        parts = topic.split("/")

        # Minimum expected: esp32/<id>/<type>
        if len(parts) < 3:
            return

        if parts[0] != "esp32":
            return

        esp_id = parts[1]
        ensure_device(esp_id)

        if parts[2] == "status":
            devices[esp_id]["online"] = (payload == "ONLINE")

        elif parts[2] == "led" and len(parts) == 4:
            led_id = parts[3]
            if led_id in devices[esp_id]["leds"]:
                devices[esp_id]["leds"][led_id] = payload

    except Exception as e:
        # NEVER crash backend
        print("⚠️ MQTT message error:", e)

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)
client.loop_start()
