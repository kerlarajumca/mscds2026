import hmac, hashlib
key = b"mysecretkey"
message = b"Transfer amount: 5000"
tag = hmac.new(key, message, hashlib.sha256).hexdigest()
print("Message:", message.decode())
print("HMAC:", tag)
received_tag = tag
expected = hmac.new(key, message, hashlib.sha256).hexdigest()
print("MAC valid:", hmac.compare_digest(received_tag, expected))
