import httpx

from urllib.parse import urljoin, urlsplit
from .inspect import inspect_hostname


REDIRECT_CODES = {301, 302, 303, 307, 308}


def follow_redirects(url, max_hops=5, timeout=5):
    visited = set()
    history = []

    try:
        with httpx.Client(
            follow_redirects=False,
            timeout=timeout,
            trust_env=False
        ) as client:

            for hop in range(max_hops + 1):

                parsed = urlsplit(url)

                if (
                    parsed.scheme not in ("http", "https")
                    or not parsed.hostname
                    or parsed.username is not None
                    or parsed.password is not None
                ):
                    return {
                        "allowed": False,
                        "reason": "Invalid or unsupported URL",
                        "history": history
                    }

                if url in visited:
                    return {
                        "allowed": False,
                        "reason": "Redirect loop detected",
                        "history": history
                    }

                visited.add(url)

                hostname = parsed.hostname
                port = parsed.port or (
                    443 if parsed.scheme == "https" else 80
                )

                inspection = inspect_hostname(hostname, port)

                if not inspection["allowed"]:
                    return {
                        "allowed": False,
                        "reason": "Redirect destination blocked",
                        "inspection": inspection,
                        "history": history
                    }

                response = client.get(url)

                if response.status_code not in REDIRECT_CODES:
                    return {
                        "allowed": True,
                        "final_url": url,
                        "status_code": response.status_code,
                        "history": history
                    }

                location = response.headers.get("location")

                if not location:
                    return {
                        "allowed": False,
                        "reason": "Redirect missing Location header",
                        "history": history
                    }

                next_url = urljoin(url, location)

                history.append({
                    "from": url,
                    "status_code": response.status_code,
                    "to": next_url
                })

                if hop == max_hops:
                    return {
                        "allowed": False,
                        "reason": "Maximum redirect limit reached",
                        "history": history
                    }

                url = next_url

    except httpx.RequestError as exc:
        return {
            "allowed": False,
            "reason": str(exc),
            "history": history
        }