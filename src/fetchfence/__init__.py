from .connect import check_connection
from .inspect import inspect_hostname
from .redirects import follow_redirects
from .resolver import resolve

__all__ = [
    "connect",
    "inspect_hostname",
]