import csv
import os

CSV_FILE = "scada_dataset.csv"

# Create file with headers if not exists
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "device", "ptype", "length", "attack"])

def log_packet(timestamp, device, ptype, length, attack):
    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, device, ptype, length, attack])
