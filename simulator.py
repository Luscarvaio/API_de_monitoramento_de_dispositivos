from datetime import datetime
import random
import time
import requests

URL = "http://127.0.0.1:8000/devices/1/data"

while True:
    data = {
        "Voltage": round(random.uniform(3.0, 12), 2),
        "Current": round(random.uniform(0.5, 2.0), 2),
        "Timestamp": datetime.now().isoformat()
    }
    response = requests.post(URL, json=data)
    print(f"Sent data: {data}, Response: {response.status_code}")

    time.sleep(2)  # Wait for 2 seconds before sending the next data point