from .resolver import resolve
from .policy import evaluate_address


def inspect_hostname(hostname, port=443):
    try:
        addresses = resolve(hostname, port)
    except OSError as exc:
        return {
            "hostname": hostname,
            "allowed": False,
            "reason": f"DNS resolution failed: {exc}",
            "addresses": []
        }

    if not addresses:
        return {
            "hostname": hostname,
            "allowed": False,
            "reason": "No IP addresses found",
            "addresses": []
        }

    evaluations = [
        evaluate_address(address)
        for address in addresses
    ]

    allowed = all(
        result["allowed"]
        for result in evaluations
    )

    return {
        "hostname": hostname,
        "allowed": allowed,
        "reason": (
            "All addresses passed policy"
            if allowed
            else "One or more addresses were blocked"
        ),
        "addresses": evaluations
    }