import time
from datetime import datetime

# Sample traffic packets
traffic_data = [
    {"source": "192.168.1.1", "destination": "10.0.0.1", "port": "22", "payload": "india", "protocol": "TCP"},
    {"source": "10.0.0.2", "destination": "192.168.1.1", "port": "20", "payload": "choti", "protocol": "TCP"},
    {"source": "10.0.0.3", "destination": "192.168.1.1", "port": "443", "payload": "unknowrai", "protocol": "TCP"}
]

# Function to check if packet is suspicious
def is_suspicious(packet):
    suspicious_sources = ["unknowrai", "192.168.1.1"]  # list of bad IPs or payloads
    suspicious_ports = ["21", "80", "23"]              # list of risky ports as strings

    # Return True if source or port matches suspicious pattern
    return (
        packet["source"] in suspicious_sources
        or packet["payload"] in suspicious_sources
        or packet["port"] in suspicious_ports
    )

# Function to generate alert message
def generate_alert(packet, suspicious):
    status = "SUSPICIOUS" if suspicious else "NON-SUSPICIOUS"
    msg = f"\n[{status}] Packet detected!\n"
    msg += f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    for key, value in packet.items():
        msg += f"{key}: {value}\n"
    return msg

# Function to log alerts into file
def alert_log(msg):
    with open("alerts.log", "a") as f:
        f.write(msg + "\n")

# Main packet inspection loop
for packet in traffic_data:
    suspicious = is_suspicious(packet)
    alert_msg = generate_alert(packet, suspicious)
    print(alert_msg)
    alert_log(alert_msg)
