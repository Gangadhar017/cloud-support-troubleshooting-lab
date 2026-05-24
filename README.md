# 🛠️ Enterprise Cloud & Systems Troubleshooting Lab

Welcome to the **Enterprise Cloud & Systems Troubleshooting Lab**! This repository is a professional, interactive sandbox designed to simulate the day-to-day operations, incident resolution, and diagnostics performed by **Cloud Support Engineers** at scale.

This project is tailored to demonstrate robust proficiency in:
* **Operating Systems & Linux Diagnostics** (log analysis, process monitoring, system resource troubleshooting).
* **Database Operations** (SQL query writing, diagnosing connection bottlenecks, active process inspection).
* **Cloud Architecture & Networks** (network troubleshooting, HTTP status code diagnosis).
* **Incident Management & Communication** (solving mock service tickets with structured methodologies).

---

## 🚀 Interactive CLI Lab Simulator (`troubleshoot_lab.py`)

This repository features an interactive Python terminal application that acts as a **Troubleshooting Simulator**. It presents real-world support ticket scenarios where you play the role of the Cloud Support Engineer. You can run mock shell and database commands to diagnose and solve outages!

### Included Scenarios:
1. **Scenario A: The Frozen API Gateway (CPU/Memory Exhaustion)**
   - *Symptom:* System slow-down and client timeouts.
   - *Learning:* Using diagnostics commands (`top`, `ps`, `free`) to identify memory-leaking processes and terminating them safely.
2. **Scenario B: The Mysterious 502 Bad Gateway**
   - *Symptom:* Nginx returning `502 Bad Gateway` to users.
   - *Learning:* Parsing web server logs (`cat`, `grep`, `tail`) to trace upstream connection failures to an un-run backend service.
3. **Scenario C: Relational Database Deadlock Incident**
   - *Symptom:* Transactions failing and checkout page hanging.
   - *Learning:* Writing diagnostics queries on system tables (like `pg_stat_activity`) to locate blocked sessions and resolve database congestion.

---

## 💻 How to Run the Lab

No external dependencies are required! You only need a standard Python 3.x installation to run this interactive terminal lab.

1. Open your terminal in this directory.
2. Run the application:
   ```bash
   python troubleshoot_lab.py
   ```
3. Follow the CLI menu to inspect tickets, run simulated terminal commands, and solve the incidents.

---

## 📂 Repository Structure

* **`troubleshoot_lab.py`**: The interactive Python-based troubleshooting simulator application.
* **`playbooks/`**: Technical runbooks for standard systems operations (e.g., Linux debugging commands, SQL diagnostics cheat sheets, Nginx status codes).
* **`README.md`**: This guide.

---

## 🏆 Key Skills Demonstrated by this Repository

### 1. Operating Systems & Shell Expertise
Demonstrates knowledge of key commands like `top` (process monitoring), `df -h` (disk space diagnostics), `free -m` (memory allocation check), and pipeline filters like `grep` and `awk` for high-volume log parsing.

### 2. Database Diagnostics
Demonstrates SQL query knowledge for database systems administration, including indexing, analyzing slow queries, and diagnosing connection leaks using metadata tables.

### 3. Cloud Networking Fundamentals
Demonstrates understanding of high-level cloud protocols (TCP/IP, DNS), web servers (Nginx/Apache), load balancers, and how to logically isolate routing bottlenecks.

### 4. Ticket Lifecycle & Customer Communication
Emphasizes structured support engineering: gathering symptoms, isolating the failure domain, verifying resolutions, and drafting clear communication updates for users/stakeholders.
