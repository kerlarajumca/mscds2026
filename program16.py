from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import hmac
 
key = b"0123456789abcdef"  # 16-byte AES key
message = b"Pay 5000 to account 1234"
 
def cbc_mac(key, data):
    cipher = AES.new(key, AES.MODE_CBC, iv=b"\x00" * 16)
    encrypted = cipher.encrypt(pad(data, 16))
    return encrypted[-16:]
 
tag = cbc_mac(key, message)
print("Message:", message.decode())
print("CBC-MAC:", tag.hex())
print("Valid MAC:", hmac.compare_digest(tag, cbc_mac(key, message)))
