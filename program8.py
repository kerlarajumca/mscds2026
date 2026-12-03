from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
 
k1, k2 = b"key-one!", b"key-two!"
message = b"Vaagdevi"
 
first = DES.new(k1, DES.MODE_ECB).encrypt(pad(message, 8))
ciphertext = DES.new(k2, DES.MODE_ECB).encrypt(first)
 
step_back = DES.new(k2, DES.MODE_ECB).decrypt(ciphertext)
plaintext = unpad(DES.new(k1, DES.MODE_ECB).decrypt(step_back), 8)
 
print("Original :", message.decode())
print("Ciphertext:", ciphertext.hex())
print("Decrypted:", plaintext.decode())
