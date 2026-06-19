# TCP Port Scanner

A simple, fast, multithreaded TCP port scanner built in Python as part of the **Syntecxhub Cybersecurity Internship Program**.

## 📌 Overview

This tool scans a target host across a given range of ports and reports which ones are **open**, **closed**, or **timed out**. It uses Python's `socket` module for connections and `threading` for concurrency, allowing it to scan thousands of ports quickly instead of checking them one by one.

## ✨ Features

- Scan a single host across any custom port range
- Multithreaded scanning for speed (configurable thread count)
- Detects open, closed, and timeout states
- Logs all results with timestamps to `scan_results.log`
- Handles errors gracefully (invalid hosts, connection issues, keyboard interrupts)
- Simple command-line interface using `argparse`

## 🛠 Built With

- Python 3.13
- `socket` — for TCP connections
- `threading` + `queue` — for concurrent scanning
- `argparse` — for command-line arguments
- `logging` — for result logging

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR-USERNAME/Syntecxhub_Port_Scanner.git
cd Syntecxhub_Port_Scanner
```

### 2. Run the scanner
```bash
python port_scanner.py 127.0.0.1 --start 1 --end 1024
```

### Command-line options

| Option       | Description                          | Default |
|--------------|---------------------------------------|---------|
| `host`       | Target hostname or IP address         | required |
| `--start`    | Starting port number                  | 1       |
| `--end`      | Ending port number                    | 1024    |
| `--threads`  | Number of concurrent threads          | 50      |
| `--timeout`  | Socket timeout in seconds             | 1.0     |

### Example commands
```bash
# Scan your own machine
python port_scanner.py 127.0.0.1 --start 1 --end 1024

# Scan a small custom range
python port_scanner.py 127.0.0.1 --start 440 --end 450

# Scan with more threads (faster)
python port_scanner.py 127.0.0.1 --start 1 --end 65535 --threads 100

# Scan a legal public test server
python port_scanner.py scanme.nmap.org --start 1 --end 100
```
