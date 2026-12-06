# NetSecureFin: Controlled Network Security Study for Digital Lending & BNPL

**Live Interactive Testbed:** [https://fintechpoo.netlify.app/](https://fintechpoo.netlify.app/)  
**Class:** Informatics 7 — Network Security  
**Group Members:**
- Nibras Ahda
- Galuh Valencia C
- Wanda Ervina B

---

## Overview
**NetSecureFin** is a controlled laboratory demonstration and web testbed examining data-in-transit protection for online lending (*pinjol*) and Buy Now, Pay Later (BNPL) applications used by Generation Z. The project demonstrates:
1. **Plain HTTP vs. HTTPS/TLS 1.3 Payload Inspection** using Wireshark.
2. **Local Wireless Network ID Cataloging** (IP, MAC address, and vendor identification).
3. **Watcher & Guard Firewall Layer** for anomaly monitoring and unencrypted traffic flagging.

---

## Repository Structure
```text
NetSecureFin/
├── README.md                  # Project overview, setup guide, and evaluation summary
├── scripts/
│   ├── http_https_server.py   # Local synthetic HTTP/HTTPS test server
│   ├── network_id_catalog.py  # Local ARP/network device ID cataloging script
│   └── watcher_guard.py       # Simulated Watcher & Guard firewall engine
├── web-testbed/               # Frontend source code deployed to Netlify
└── docs/
    ├── NS Assigment 4 (2).pdf # Revised Project Proposal
    └── Assigment 5 (1).pdf    # Implementation & Execution Report