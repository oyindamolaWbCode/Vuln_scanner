from vulnforge.scanners.tcp_scanner import scan_ports
from vulnforge.scanners.services import identify_service


DEFAULT_PORTS = [
    21,
    22,
    23,
    25,
    53,
    80,
    110,
    135,
    139,
    143,
    443,
    445,
    3389,
    8080,
]


def run_scan(target: str):
    print(f"\nScanning target: {target}\n")

    open_ports = scan_ports(target, DEFAULT_PORTS)

    if not open_ports:
        print("No open ports found.")
        return

    print("PORT\tSERVICE")
    print("-" * 30)

    for port in open_ports:
        service = identify_service(port)
        print(f"{port}\t{service}")
