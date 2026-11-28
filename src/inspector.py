import ipaddress 
from .resolver import current

def inspect_ip(address):
    try:
        ip = ipaddress.ip_address(address)
    except ValueError as exc:
        raise ValueError(f"Invalid IP address: {address}") from exc

    return {
        "address": str(ip),
        "version": ip.version,
        "is_global": ip.is_global,
        "is_private": ip.is_private,
        "is_loopback": ip.is_loopback,
        "is_link_local": ip.is_link_local,
        "is_reserved": ip.is_reserved,
        "is_multicast": ip.is_multicast,
        "is_unspecified": ip.is_unspecified,
    }

print(inspect_ip("127.0.0.1"))
print(inspect_ip(current()))