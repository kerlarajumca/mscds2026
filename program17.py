from Crypto.Cipher import DES
from Crypto.Util.Padding import pad
import hmac
 
K1 = b"key-one!"
K2 = b"key-two!"
 
def two_key_mac(message):
    blocks = pad(message, 8)
    # CBC encryption using K1 and an all-zero IV
    encrypted = DES.new(K1, DES.MODE_CBC, iv=b"\x00"*8).encrypt(blocks)
    last = encrypted[-8:]
    # Final transformation: decrypt with K2, then encrypt with K1
    middle = DES.new(K2, DES.MODE_ECB).decrypt(last)
    return DES.new(K1, DES.MODE_ECB).encrypt(middle)
 
message = b"Payment amount 5000"
tag = two_key_mac(message)
print("Message:", message.decode())
print("Two-key MAC:", tag.hex())
print("Valid MAC:", hmac.compare_digest(tag, two_key_mac(message)))
