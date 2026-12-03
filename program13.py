import secrets
number = secrets.randbelow(100) + 1
token = secrets.token_hex(16)
random_bytes = secrets.token_bytes(8)
print("Random number (1-100):", number)
print("Random token:", token)
print("Random bytes:", random_bytes.hex())

