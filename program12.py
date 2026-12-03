from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
 
key = RSA.generate(2048)
message = b"Important examination notice"
 
signature = pkcs1_15.new(key).sign(SHA256.new(message))
print("Message:", message.decode())
print("Signature (hex):", signature.hex())
 
try:
    pkcs1_15.new(key.publickey()).verify(SHA256.new(message),signature)
    print("Signature is valid")
except (ValueError, TypeError):
    print("Signature is invalid")
