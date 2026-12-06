import subprocess
import re
from datetime import datetime

def scan_local_network_ids():
    print("=================================================================")
    print(" NETSECUREFIN - LOCAL NETWORK ID CATALOGING TOOL")
    print(f" Scan Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=================================================================")
    print(f"{'IP Address':<18} | {'MAC Address':<20} | {'Type / Status'}")
    print("-" * 65)

    try:
        output = subprocess.check_output("arp -a", shell=True).decode('utf-8', errors='ignore')
        lines = output.splitlines()
        
        pattern = re.compile(r"(\d+\.\d+\.\d+\.\d+)\s+([0-9a-fA-F:-]{17})\s+(\w+)")
        found = 0
        for line in lines:
            match = pattern.search(line)
            if match:
                ip_addr = match.group(1)
                mac_addr = match.group(2).replace("-", ":").upper()
                conn_type = match.group(3).capitalize()
                print(f"{ip_addr:<18} | {mac_addr:<20} | Active ({conn_type})")
                found += 1
        
        if found == 0:
            print("No dynamic ARP entries found. Try pinging your gateway first.")
    except Exception as e:
        print(f"Error scanning network interfaces: {e}")

if __name__ == "__main__":
    scan_local_network_ids()