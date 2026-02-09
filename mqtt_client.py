import paho.mqtt.client as mqtt
from state import devices

BROKER = "broker.hivemq.com"

def on_connect(client, userdata, flags, rc):
    print("✅ MQTT connected")
    client.subscribe("esp32/+/status")
    client.subscribe("esp32/+/led/+")

def on_message(client, userdata, msg):
    topic = msg.topic
    payload = msg.payload.decode()

    parts = topic.split("/")
    esp_id = int(parts[1])

    if parts[2] == "status":
        devices[esp_id]["online"] = (payload == "ONLINE")

    elif parts[2] == "led":
        led = int(parts[3])
        devices[esp_id]["leds"][led] = payload

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, 1883, 60)
client.loop_start()
