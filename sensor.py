import socket
import json
import time
from crypto_util import get_cipher

HOST = "127.0.0.1"
PORT = 10000

cipher = get_cipher()

while True:
    packet = {
        "src": "SENSOR_1",
        "dst": "CONTROLLER",
        "payload_type": "sensor",
        "value": 45.6,
        "is_attack": 0
    }

    json_data = json.dumps(packet)
    packet["length"] = len(json_data.encode())

    final = json.dumps(packet)
    encrypted = cipher.encrypt(final.encode())

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((HOST, PORT))
    s.sendall(encrypted)
    s.close()

    print("Sent:", packet)
    time.sleep(2)
