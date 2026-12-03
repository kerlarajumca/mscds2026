from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
 
key = b"8bytekey"       
message = b"Vaagdevi by DES"
 
cipher = DES.new(key, DES.MODE_ECB)
encrypted = cipher.encrypt(pad(message, DES.block_size))
decrypted = unpad(
    DES.new(key, DES.MODE_ECB).decrypt(encrypted),
    DES.block_size
)
print("Plaintext :", message.decode())
print("Ciphertext:", encrypted.hex())
print("Decrypted :", decrypted.decode())
