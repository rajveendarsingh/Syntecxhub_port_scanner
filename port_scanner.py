#!/usr/bin/env python3

import socket
import argparse
import threading
import queue
import logging
from datetime import datetime

logging.basicConfig(
    filename="scan_results.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
)

def scan_port(host: str, port: int, timeout: float = 1.0) -> str:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        result = sock.connect_ex((host, port))
        if result == 0:
            return "open"
        else:
            return "closed"
    except socket.timeout:
        return "timeout"
    except socket.error as e:
        return f"error: {e}"
    finally:
        sock.close()

def worker(host: str, port_queue: "queue.Queue", timeout: float, open_ports: list, lock: threading.Lock):
    while True:
        try:
            port = port_queue.get_nowait()
        except queue.Empty:
            return

        status = scan_port(host, port, timeout)

        with lock:
            if status == "open":
                print(f"[OPEN]    Port {port}")
                open_ports.append(port)
                logging.info(f"Port {port}: OPEN")
            elif status == "timeout":
                logging.info(f"Port {port}: TIMEOUT")
            elif status == "closed":
                logging.info(f"Port {port}: closed")
            else:
                logging.info(f"Port {port}: {status}")

        port_queue.task_done()

def resolve_host(host: str) -> str:
    try:
        return socket.gethostbyname(host)
    except socket.gaierror:
        raise SystemExit(f"[!] Could not resolve host: {host}")

def run_scan(host: str, start_port: int, end_port: int, num_threads: int = 50, timeout: float = 1.0):
    ip = resolve_host(host)

    print(f"\nScanning target: {host} ({ip})")
    print(f"Port range: {start_port}-{end_port}")
    print(f"Threads: {num_threads}")
    print(f"Started at: {datetime.now()}\n")
    logging.info(f"--- Scan started for {host} ({ip}), ports {start_port}-{end_port} ---")

    port_queue: "queue.Queue" = queue.Queue()
    for port in range(start_port, end_port + 1):
        port_queue.put(port)

    open_ports: list = []
    lock = threading.Lock()
    threads = []

    for _ in range(num_threads):
        t = threading.Thread(target=worker, args=(ip, port_queue, timeout, open_ports, lock))
        t.daemon = True
        t.start()
        threads.append(t)

    port_queue.join()

    print(f"\nScan completed at: {datetime.now()}")
    if open_ports:
        print(f"Open ports found: {sorted(open_ports)}")
    else:
        print("No open ports found.")
    logging.info(f"--- Scan finished. Open ports: {sorted(open_ports)} ---\n")

def main():
    parser = argparse.ArgumentParser(description="Simple multithreaded TCP port scanner")
    parser.add_argument("host", help="Target hostname or IP address (e.g. 127.0.0.1 or example.com)")
    parser.add_argument("--start", type=int, default=1, help="Start port (default: 1)")
    parser.add_argument("--end", type=int, default=1024, help="End port (default: 1024)")
    parser.add_argument("--threads", type=int, default=50, help="Number of threads (default: 50)")
    parser.add_argument("--timeout", type=float, default=1.0, help="Socket timeout in seconds (default: 1.0)")

    args = parser.parse_args()

    if args.start < 1 or args.end > 65535 or args.start > args.end:
        raise SystemExit("[!] Invalid port range. Must be between 1-65535 and start <= end.")

    try:
        run_scan(args.host, args.start, args.end, args.threads, args.timeout)
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user.")
    except Exception as e:
        print(f"[!] Unexpected error: {e}")

if __name__ == "__main__":
    main()