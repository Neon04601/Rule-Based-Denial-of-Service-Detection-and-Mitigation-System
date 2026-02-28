from flask import Flask, render_template
from scapy.all import sniff, IP
from threading import Thread

app = Flask(__name__)

# Global variables to store traffic data
traffic_data = []
logs = []

def packet_callback(packet):
    """Process each captured packet."""
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol = packet[IP].proto
        timestamp = packet.time
        traffic_data.append({
            "src_ip": src_ip,
            "dst_ip": dst_ip,
            "protocol": protocol,
            "timestamp": timestamp
        })
        # Keep only the last 10 entries for display
        if len(traffic_data) > 10:
            traffic_data.pop(0)

def start_sniffing():
    """Start capturing network traffic."""
    sniff(prn=packet_callback, store=False)

@app.route('/')
def home():
    """Render the dashboard with traffic data and logs."""
    return render_template('index.html', traffic_data=traffic_data, logs=logs)

if __name__ == '__main__':
    # Start packet capture in a separate thread
    sniff_thread = Thread(target=start_sniffing)
    sniff_thread.daemon = True
    sniff_thread.start()
    # Run the Flask app
    app.run(debug=True)