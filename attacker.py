import socket
import json
import time
from crypto_util import get_cipher

HOST = "127.0.0.1"
PORT = 10000

cipher = get_cipher()

while True:
    packet = {
        "src": "attacker",
        "dst": "CONTROLLER",
        "payload_type": "malicious",
        "value": "bad_data",
        "is_attack": 1
    }

    json_data = json.dumps(packet)
    packet["length"] = len(json_data.encode())
    final = json.dumps(packet)

    encrypted = cipher.encrypt(final.encode())

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((HOST, PORT))
    s.sendall(encrypted)
    s.close()

    print("ATTACK SENT")
    time.sleep(3)
