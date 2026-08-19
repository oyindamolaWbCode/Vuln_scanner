import socket
from typing import List


def scan_port(target: str, port: int, timeout: float = 1.0) -> bool:
    """
    Check whether a TCP port is accepting connections.

    Returns:
        True  -> port is open
        False -> port is closed or unreachable
    """

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)

            result = sock.connect_ex((target, port))

            return result == 0

    except socket.error:
        return False


def scan_ports(
    target: str,
    ports: List[int],
    timeout: float = 1.0
) -> List[int]:
    """
    Scan multiple TCP ports and return the open ports.
    """

    open_ports = []

    for port in ports:
        if scan_port(target, port, timeout):
            open_ports.append(port)

    return open_ports
