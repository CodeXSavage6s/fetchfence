# FetchFence

**Inspect. Evaluate. Connect.**

FetchFence is a Python library for inspecting network destinations before making outbound HTTP requests.

It is designed to help developers identify potentially unsafe destinations through hostname resolution, IP inspection, security policies, and connection checks.

## Features

- DNS resolution using Python's socket module.
- IPv4 and IPv6 address inspection.
- IP classification using Python's `ipaddress` module.
- Configurable destination evaluation.
- Rejection of private, loopback, link-local, and other non-global addresses.
- TCP connectivity checks.
- HTTP redirect inspection.
- Redirect hop limits and loop detection.

## Installation

```bash
pip install fetchfence
```

For development:

```bash
pip install -e ".[dev]"
```

## Usage

### Inspect a hostname

```python
from fetchfence.inspect import inspect_hostname

result = inspect_hostname("example.com", 443)

print(result)
```

The inspection resolves the hostname and evaluates its returned IP addresses against the configured policy.

### Evaluate an IP address

```python
from fetchfence.policy import evaluate_address

result = evaluate_address("8.8.8.8")

print(result)
```

### Check TCP connectivity

```python
from fetchfence.connect import check_connection

result = check_connection("8.8.8.8", 443)

print(result)
```

This checks whether a TCP connection can be established to the supplied address and port.

### Inspect redirects

```python
from fetchfence.redirects import follow_redirects

result = follow_redirects(
    "https://example.com",
    max_hops=5
)

print(result)
```

Redirects are inspected manually rather than followed automatically.

## How it works

FetchFence combines several stages:

1. **Resolution:** Resolve a hostname into IP addresses.
2. **Inspection:** Examine the properties of each IP.
3. **Policy:** Decide whether each address is allowed.
4. **Connection:** Check TCP connectivity where appropriate.
5. **Redirect handling:** Inspect subsequent destinations when redirects occur.

## Security limitations

FetchFence is currently an experimental project.

It is not yet a complete SSRF protection solution.

In particular:

- HTTP connections are not yet guaranteed to use the exact IP address that passed inspection.
- DNS rebinding and time-of-check-to-time-of-use issues are not fully addressed.
- TCP connectivity does not guarantee that an HTTP service is available.
- A successful policy evaluation does not guarantee that a request is safe in every application context.

Do not rely on the current implementation as your only protection when fetching URLs supplied by untrusted users.

## Testing

Run the test suite using:

```bash
pytest -v
```

## Project Status

FetchFence is an experimental security-focused Python project.

The goal is to develop a reliable destination-inspection component for applications that make outbound HTTP requests.

## License

MIT

