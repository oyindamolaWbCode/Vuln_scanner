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

    results = scan_ports(target, DEFAULT_PORTS)

    print("PORT\tSTATE\tSERVICE")
    print("-" * 40)

    for result in results:
        port = result["port"]
        state = result["state"]

        if state == "OPEN":
            service = identify_service(port)
        else:
            service = "-"

        print(f"{port}\t{state}\t{service}")
