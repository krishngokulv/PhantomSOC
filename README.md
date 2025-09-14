# PhantomSOC v1.0

## Overview
PhantomSOC is an interactive SOC dashboard designed to visualize network attacks in real-time. It shows attack propagation, compromised hosts, and event timelines in a format that is easy to interpret for SOC analysts. 

This project is ideal for demonstrating SOC skills, log analysis, and threat visualization for hiring managers and technical interviews.

---

## Features
- Attack Graph Visualization: Animated nodes and edges representing hosts and attacker activity.
- Node Color Coding: 
  - Red nodes = compromised hosts/attacker
  - Blue nodes = normal hosts
- Event Timeline Panel: Shows logs and attack progression.
- Compromise Statistics: Displays number of compromised hosts and active alerts.
- Modular Design: Easy to expand with Threat Intelligence, MITRE ATT&CK mapping, and automated reports.

---

## Folder Structure
- `screenshots/` → Dashboard images for portfolio and documentation.
- `notebooks/` → Jupyter notebook demonstrating attack simulation.
- `src/` → Python scripts for graph building, log parsing, and dashboard logic.
- `data/` → Sample log files for testing.
- `requirements.txt` → Python dependencies.

---

## How to Run

### Option 1: Using Jupyter Notebook
1. Clone the repository:
```bash
git clone https://github.com/YourUsername/PhantomSOC.git
cd PhantomSOC



FOLDER STRUCTURE

PhantomSOC/
├── README.md
├── screenshots/
│   ├── dashboard_attack1.png
│   ├── dashboard_attack2.png
│   └── timeline_event.png
├── notebooks/
│   └── PhantomSOC.ipynb
├── src/
│   ├── graph_builder.py
│   ├── log_parser.py
│   └── dashboard.py
├── data/
│   └── sample_logs.json
├── requirements.txt
└── .gitignore


Create a virtual environment:

python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows


Install dependencies:

pip install -r requirements.txt


Launch Jupyter:

jupyter notebook notebooks/PhantomSOC.ipynb

Option 2: Using Docker

Build Docker image:

docker build -t phantomsoc .


Run container:

docker run -p 8888:8888 phantomsoc


Open dashboard in browser at http://localhost:8888


Next Steps / Enhancements

Threat Intelligence Integration: Auto-enrich attacker IPs/domains with VirusTotal, GreyNoise, AbuseIPDB.

MITRE ATT&CK Mapping: Map attacks to MITRE techniques in real-time.

Automated Incident Reports: Generate Markdown/PDF reports with attack timeline and remediation steps.

Simulation Expansion: Add synthetic phishing, malware beaconing, and lateral movement scenarios.

Tech Stack

Python → Core logic

NetworkX → Graph/attack path visualization

Matplotlib / Plotly → Visualization

Jupyter Notebook → Interactive demos

Docker → Containerized deployment
