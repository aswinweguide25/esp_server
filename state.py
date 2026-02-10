devices = {}

def ensure_device(esp_id):
    esp_id = str(esp_id)
    if esp_id not in devices:
        devices[esp_id] = {
            "online": False,
            "leds": {
                "1": "OFF",
                "2": "OFF",
                "3": "OFF"
            }
        }
