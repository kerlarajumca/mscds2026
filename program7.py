from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
 
key = RSA.generate(2048)
public_key = key.publickey()
message = b"MCA - CNS"
 
ciphertext = PKCS1_OAEP.new(public_key).encrypt(message)
plaintext = PKCS1_OAEP.new(key).decrypt(ciphertext)
 
print("RSA public/private keys generated.")
print("Ciphertext:", ciphertext.hex())
print("Decrypted :", plaintext.decode())
