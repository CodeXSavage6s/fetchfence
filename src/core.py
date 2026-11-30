from .inspect import inspect_hostname
from .connect import check_connection

def core(hostname, port):
    result = inspect_hostname(hostname, port)
    
    # Only attempt connections if the policy allowed the hostname
    if not result["allowed"]:
        return {
            "result": result,
            "check": []
        }

    checks = [
        check_connection(item["address"], port)
        for item in result["addresses"]
    ]

    return {
        "result": result,
        "check": checks
    }

if __name__ == "__main__":
    print(core("example.com", 443))
