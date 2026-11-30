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


def evaluate_address(address):
    try:
        details = inspect_ip(address)
    except ValueError:
        return {
            "address": address,
            "allowed": False,
            "reason": "Invalid IP address"
        }

    blocked_rules = [
        ("is_loopback", "Loopback address"),
        ("is_private", "Private address"),
        ("is_link_local", "Link-local address"),
        ("is_multicast", "Multicast address"),
        ("is_unspecified", "Unspecified address"),
        ("is_reserved", "Reserved address"),
    ]

    for rule, reason in blocked_rules:
        if details[rule]:
            return {
                "address": details["address"],
                "allowed": False,
                "reason": reason
            }

    if not details["is_global"]:
        return {
            "address": details["address"],
            "allowed": False,
            "reason": "Non-global address"
        }

    return {
        "address": details["address"],
        "allowed": True,
        "reason": "Public global address"
    }