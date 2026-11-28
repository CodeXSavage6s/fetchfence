from src.policy import evaluate_address

print(evaluate_address("8.8.8.8"))
print(evaluate_address("127.0.0.1"))
print(evaluate_address("192.168.1.1"))
print(evaluate_address("invalid-ip"))
print(evaluate_address("::1"))