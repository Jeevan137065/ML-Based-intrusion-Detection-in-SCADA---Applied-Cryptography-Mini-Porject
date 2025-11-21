import socket
import threading
import json
import time
import csv
import argparse
import os
from datetime import datetime
import joblib
import numpy as np
from crypto_util import get_cipher


CSV_FILE = "dataset.csv"
HOST = "127.0.0.1"
PORT = 10000


# ---------- CSV Utilities ----------
def ensure_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp", "src", "dst", "length", "payload_type", "value", "is_attack"])


def log_row(row):
    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(row)


# ---------- Real-Time IDS ----------
class RealtimeIDS:
    def __init__(self):
        print("🔍 Loading IDS Model + Encoders...")

        self.model = joblib.load("model.joblib")
        self.enc_src = joblib.load("enc_src.pkl")
        self.enc_type = joblib.load("enc_type.pkl")

        print("✅ IDS Loaded Successfully")

    def safe_encode(self, encoder, value):
        try:
            return encoder.transform([value])[0]
        except:
            return -1  # unknown value

    def predict(self, packet):
        src_enc = self.safe_encode(self.enc_src, packet["src"])
        type_enc = self.safe_encode(self.enc_type, packet["payload_type"])
        plen = packet["length"]

        X = [[plen, src_enc, type_enc]]
        return int(self.model.predict(X)[0])


# ---------- Client Handler ----------
def handle_client(conn, addr, cipher, predictor):
    try:
        raw = conn.recv(8192)
        if not raw:
            return

        # Try decrypt else consider plaintext
        try:
            payload = cipher.decrypt(raw)
        except:
            payload = raw

        text = payload.decode(errors="ignore")

        try:
            obj = json.loads(text)
        except:
            obj = {"raw": text}

        timestamp = datetime.utcnow().isoformat()
        src = obj.get("src", addr[0])
        dst = "controller"
        plen = len(raw)
        ptype = obj.get("payload_type", "unknown")
        val = obj.get("value", None)
        is_attack = int(obj.get("is_attack", 0))

        log_row([timestamp, src, dst, plen, ptype, val, is_attack])

        print(f"[{timestamp}] From {src} type={ptype} len={plen} attack={is_attack}")

        # ---------- REAL-TIME IDS DETECTION ----------
        if predictor:
            packet = {"src": src, "payload_type": ptype, "length": plen}
            pred = predictor.predict(packet)

            if pred == 1:
                print(f"🚨 IDS ALERT: Attack detected from {src} !!!")
            else:
                print(f"✔ Normal traffic from {src}")

    finally:
        conn.close()


# ---------- Server ----------
def start_server(realtime):
    ensure_csv()
    cipher = get_cipher()

    predictor = None
    if realtime:
        if os.path.exists("model.joblib"):
            predictor = RealtimeIDS()
        else:
            print("❌ realtime requested but model.joblib not found.")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen(5)
        print(f"Controller listening on {HOST}:{PORT}")

        while True:
            conn, addr = s.accept()
            t = threading.Thread(target=handle_client,
                                 args=(conn, addr, cipher, predictor))
            t.daemon = True
            t.start()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--realtime", action="store_true", help="Enable IDS real-time predictions")
    args = parser.parse_args()

    start_server(args.realtime)
