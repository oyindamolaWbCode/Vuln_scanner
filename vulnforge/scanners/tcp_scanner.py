import socket
from concurrent.futures import ThreadPoolExecutor, as_completed


def scan_port(
    target: str,
    port: int,
    timeout: float = 1.0
) -> str:
    """
    Determine the state of a TCP port.

    Returns:
        OPEN
        CLOSED
        FILTERED
    """

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)

            result = sock.connect_ex((target, port))

            if result == 0:
                return "OPEN"

            return "CLOSED"

    except socket.timeout:
        return "FILTERED"

    except socket.error:
        return "CLOSED"


def scan_ports(
    target: str,
    ports: list[int],
    timeout: float = 1.0,
    max_workers: int = 100
) -> list[dict]:
    """
    Scan multiple TCP ports concurrently.
    """

    results = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:

        futures = {
            executor.submit(
                scan_port,
                target,
                port,
                timeout
            ): port
            for port in ports
        }

        for future in as_completed(futures):
            port = futures[future]

            try:
                state = future.result()

                results.append({
                    "port": port,
                    "state": state
                })

            except Exception:
                results.append({
                    "port": port,
                    "state": "ERROR"
                })

    return sorted(
        results,
        key=lambda result: result["port"]
    )
