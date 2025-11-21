# hmi.py
import socket, time, json, argparse
from crypto_util import get_cipher

HOST = "127.0.0.1"
PORT = 10000

COMMANDS = ["OPEN_VALVE", "CLOSE_VALVE", "SET_SPEED_1", "SET_SPEED_2"]

def send_commands(name="hmi1", interval=5.0, encrypt=True):
    cipher = get_cipher() if encrypt else None
    idx = 0
    while True:
        cmd = COMMANDS[idx % len(COMMANDS)]
        payload = {
            "src": name,
            "type": "hmi",
            "value": cmd,
            "is_attack": 0
        }
        b = json.dumps(payload).encode()
        if cipher:
            b = cipher.encrypt(b)
        try:
            with socket.create_connection((HOST, PORT), timeout=2) as s:
                s.sendall(b)
        except Exception as e:
            print("Send failed:", e)
        print(f"Sent HMI command {cmd}")
        time.sleep(interval)
        idx += 1

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", default="hmi1")
    parser.add_argument("--interval", type=float, default=5.0)
    parser.add_argument("--no-encrypt", action="store_true")
    args = parser.parse_args()
    send_commands(name=args.name, interval=args.interval, encrypt=not args.no_encrypt)
