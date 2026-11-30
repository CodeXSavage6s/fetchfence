import socket


def check_connection(address, port, timeout=3):
    try:
        with socket.create_connection(
            (address, port),
            timeout=timeout
        ):
            return {
                "address": address,
                "port": port,
                "connected": True,
                "reason": "TCP connection successful"
            }

    except (OSError, TimeoutError) as exc:
        return {
            "address": address,
            "port": port,
            "connected": False,
            "reason": str(exc)
        }