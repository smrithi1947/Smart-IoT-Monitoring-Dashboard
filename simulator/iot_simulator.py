import random
import time
import json
import urllib.request
import urllib.error
from datetime import datetime, timezone

API_URL = "https://6eos96xlwc.execute-api.us-east-2.amazonaws.com/sensor-data"


def generate_sensor_data():
    data = {
        "device_id": "MACHINE_001",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "temperature": round(random.uniform(25, 85), 2),
        "humidity": round(random.uniform(30, 90), 2),
        "gas_level": round(random.uniform(50, 500), 2),
        "vibration": round(random.uniform(1, 10), 2)
    }

    if (
        data["temperature"] > 70
        or data["gas_level"] > 350
        or data["vibration"] > 8
    ):
        data["status"] = "WARNING"
    else:
        data["status"] = "NORMAL"

    return data


def send_data(data):
    payload = json.dumps(data).encode("utf-8")

    request = urllib.request.Request(
        API_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            print("AWS Response:", response.status)
            print(response.read().decode("utf-8"))

    except urllib.error.HTTPError as error:
        print("HTTP Error:", error.code)
        print(error.read().decode("utf-8"))

    except Exception as error:
        print("Connection Error:", error)


while True:
    sensor_data = generate_sensor_data()

    print("\nSensor Reading:")
    print(json.dumps(sensor_data, indent=4))

    send_data(sensor_data)

    print("-" * 50)
    time.sleep(5)
