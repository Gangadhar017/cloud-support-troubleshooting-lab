# 🐧 Linux Systems Troubleshooting Runbook

This runbook compiles standard CLI tools and workflows used by Cloud Support Engineers to diagnose system latency, resource exhaustion, and OS errors.

---

## 1. System Resource Diagnostics (CPU & RAM)

### `top` / `htop`
* **Purpose:** Monitor real-time processes, CPU threads, and memory allocations.
* **Troubleshooting Tip:** Look at load averages (`load average: 1.05, 2.50, 4.10`). If load averages are significantly higher than the number of CPU cores, the CPU is oversaturated. Type `Shift + M` to sort processes by Memory usage, or `Shift + P` to sort by CPU.

### `free -m`
* **Purpose:** Inspect system RAM and Swap utilization in Megabytes.
* **Troubleshooting Tip:** If `available` memory is close to 0, processes will begin to slow down, or the kernel's **OOM Killer** (Out-Of-Memory Killer) will start randomly terminating processes (usually heavy database or web service daemons).

---

## 2. Storage & Disk I/O Diagnostics

### `df -h`
* **Purpose:** Review disk space utilization on mounted filesystems.
* **Troubleshooting Tip:** Look for mounts reporting `100%` usage. If `/` or `/var` is full, applications cannot write logs or create temporary session files, resulting in crash loops or `500 Internal Server Errors`.

### `du -sh *`
* **Purpose:** Identify which directories or files are consuming the most space.
* **Troubleshooting Tip:** Run `du -sh /var/log/*` to identify bloated log files that need rotation.

---

## 3. Log Analysis (High-Volume Parsing)

### `tail -f /var/log/syslog`
* **Purpose:** Stream log outputs in real-time to watch crashes as they happen.

### `grep -i "error" /var/log/nginx/error.log`
* **Purpose:** Perform case-insensitive searches for error strings.
* **Troubleshooting Tip:** Combine filters with pipeline operators:
  ```bash
  cat application.log | grep "Exception" | awk '{print $1, $4}' | sort | uniq -c
  ```

---

## 4. Network Connections & Socket Troubleshooting

### `ss -tulpn` / `netstat -tulpn`
* **Purpose:** View all active sockets, listening ports, and the processes attached to them.
* **Troubleshooting Tip:** If an application fails to start with "Address already in use", run `ss -tulpn | grep :5000` to identify which PID is hogging the port and kill it.

### `curl -Iv http://localhost:5000`
* **Purpose:** Perform local HTTP request testing and inspect response headers, TLS negotiation, and connection states.
