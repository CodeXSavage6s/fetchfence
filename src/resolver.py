import socket

def current():
  current = socket.gethostname()
  currip =  socket.gethostbyname(current)
  return currip

def resolve(domain="example.com", port=443):
  results =  socket.getaddrinfo(domain, port, type=socket.SOCK_STREAM)

  addrs = set()
  for result in results:
    addrs.add(result[4][0])
  return list(addrs)


print("current", current())
print("ips", resolve())