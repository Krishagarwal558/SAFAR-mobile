# 🚍 SAFAR Server // Transit API & Mobile Backend

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Active_Prototype-orange?style=flat-square)](#)
[![Client](https://img.shields.io/badge/Frontend-SAFAR--web-blue?style=flat-square)](https://github.com/Krishagarwal558/SAFAR-web)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

> Backend REST API server and mobile endpoints powering the SAFAR transit, routing, and passenger monitoring system. Works alongside the [SAFAR-web](https://github.com/Krishagarwal558/SAFAR-web) client interface.

> [!NOTE]
> **Development Note:** This repository was published after the initial development phase. The GitHub commit history therefore does not represent the complete development timeline.

---

### ✨ Overview

- **RESTful Endpoints:** Serves live transit schedules, vehicle telemetry, route tracking, and user session management.
- **Client Integration:** Powers the companion web interface ([SAFAR-web](https://github.com/Krishagarwal558/SAFAR-web)) and mobile client endpoints.
- **Lightweight Architecture:** Modular Python architecture designed for fast response times and low-overhead local server hosting.

---

### ⚡ Quick Start

```powershell
# Clone the repository
git clone https://github.com/Krishagarwal558/SAFAR-mobile.git
cd SAFAR-mobile

# Set up virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Start the server
python run_server.py
```

---

### 📄 License

This project is licensed under the MIT License.
