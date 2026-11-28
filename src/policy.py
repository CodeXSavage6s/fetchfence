from .inspector import inspect_ip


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