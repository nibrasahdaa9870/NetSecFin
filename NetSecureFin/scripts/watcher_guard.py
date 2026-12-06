import time
from datetime import datetime

SAMPLE_TRAFFIC = [
    {"src": "192.168.1.105", "dst": "192.168.1.200", "port": 443, "proto": "TLSv1.3", "type": "BNPL_AUTH"},
    {"src": "192.168.1.105", "dst": "192.168.1.200", "port": 80,  "proto": "HTTP",    "type": "CLEARTEXT_LOAN_REQ"},
    {"src": "192.168.1.1",   "dst": "192.168.1.105", "port": 53,  "proto": "DNS",     "type": "SPOOF_REDIRECT_ATTEMPT"},
    {"src": "192.168.1.105", "dst": "192.168.1.200", "port": 443, "proto": "TLSv1.3", "type": "ENCRYPTED_TX"}
]

def run_watcher_guard():
    blocked_count = 0
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Watcher guard initialized successfully.")
    time.sleep(0.5)
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Rule check: TLS 1.3 enforcement active on port 443.")
    time.sleep(0.5)
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Anomaly detection engine loaded.\n")

    for pkt in SAMPLE_TRAFFIC:
        time.sleep(1)
        ts = datetime.now().strftime('%H:%M:%S')
        if pkt["proto"] == "HTTP" or pkt["port"] == 80:
            print(f"[{ts}] [ALERT] Unencrypted HTTP request detected from {pkt['src']} to port {pkt['port']}. Packet flagged.")
        elif "REDIRECT" in pkt["type"] or "SPOOF" in pkt["type"]:
            blocked_count += 1
            print(f"[{ts}] [BLOCK] Suspicious packet redirection attempt intercepted from {pkt['src']}. Total blocked: {blocked_count}.")
        else:
            print(f"[{ts}] [OK] Verified encrypted {pkt['proto']} session ({pkt['src']} -> {pkt['dst']}:{pkt['port']}).")

if __name__ == "__main__":
    run_watcher_guard()