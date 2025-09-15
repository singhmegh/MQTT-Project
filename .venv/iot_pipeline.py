import json
import random
import time
from datetime import datetime
import paho.mqtt.client as mqtt

BROKER = "test.mosquitto.org"
PORT = 1883
TOPIC = "scitech/sensor"

OUTPUT_FILE = "sensor_data.json"

# ---------- Sensor Simulation ----------
def generate_sensor_data():
    return {
        "timestamp": datetime.utcnow().isoformat(),
        "temperature": round(random.uniform(20, 35), 2),
        "energy_usage": round(random.uniform(100, 500), 2)
    }

# ---------- MQTT Callbacks ----------
def on_connect(client, userdata, flags, rc):
    print("Connected with result code", rc)
    client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    payload = json.loads(msg.payload.decode())
    print("Received:", payload)
    store_data(payload)

# ---------- Store in JSON ----------
def store_data(data):
    try:
        with open(OUTPUT_FILE, "r") as f:
            existing = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        existing = []

    existing.append(data)
    with open(OUTPUT_FILE, "w") as f:
        json.dump(existing, f, indent=4)

# ---------- Publisher ----------
def start_publisher(client):
    while True:
        data = generate_sensor_data()
        client.publish(TOPIC, json.dumps(data))
        print("Published:", data)
        time.sleep(3)

# ---------- Main ----------
def main():
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(BROKER, PORT, 60)
    client.loop_start()     # run network loop in background

    try:
        start_publisher(client)
    except KeyboardInterrupt:
        print("\nStopping...")
    finally:
        client.loop_stop()
        client.disconnect()

if __name__ == "__main__":
    main()