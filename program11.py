from Crypto.PublicKey import RSA
 
key = RSA.generate(2048)
private_pem = key.export_key()
public_pem = key.publickey().export_key()
 
with open("private_key.pem", "wb") as f:
    f.write(private_pem)
with open("public_key.pem", "wb") as f:
    f.write(public_pem)
 
print("Key pair generated.")
print("Private key saved in private_key.pem")
print("Public key saved in public_key.pem")
