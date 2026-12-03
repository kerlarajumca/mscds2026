import hmac, hashlib
key = b"college-shared-key"
message = b"Student ID=101, Marks=95"
tag = hmac.new(key, message, hashlib.sha256).digest()
print("Message:", message.decode())
print("Hash-based MAC:", tag.hex())
check = hmac.new(key, message, hashlib.sha256).digest()
print("Valid MAC:", hmac.compare_digest(tag, check))

