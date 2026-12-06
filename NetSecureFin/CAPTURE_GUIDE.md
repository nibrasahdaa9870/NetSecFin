# NetSecureFin Pro — Lab Capture & Demonstration Guide

**Group Members:** Nibras Ahda, Galuh Valencia C, Wanda Ervina B  
**Course:** Network Security — President University  
**Live Testbed:** https://netsecurefin.netlify.app/

---

## 1. Ethical Scope & Safety Boundaries
All packet captures, protocol comparisons, and firewall simulations in this repository are strictly executed within an **isolated local loopback/private testbed** using synthetic credentials and payloads. No active scanning, packet sniffing, or traffic manipulation is performed against external networks or third-party infrastructure.

---

## 2. Step-by-Step Lab Demonstration

### Step 1: Wireless Device & ID Cataloging
Run the cataloging script to inspect active network interfaces and simulate wireless device inventory (MAC address, IPv4, vendor lookup, and RSSI signal levels):
```bash
python scripts/network_id_catalog.py