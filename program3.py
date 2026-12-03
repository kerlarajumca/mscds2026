def encrypt(text, key):
    out = ""
    for ch in text:
        if ch>='A' and ch<='Z':
            out += chr((ord(ch)-65+key) % 26 + 65)
        elif  ch>='a' and ch<='z':
            out += chr((ord(ch)-97+key) % 26 + 97)
        else:
            out += ch
    return out
 
def decrypt(text, key):
    return encrypt(text, -key)
 
message, key = "Vaagdevi", 3
cipher = encrypt(message, key)
print("Original :", message)
print("Encrypted:", cipher)
print("Decrypted:", decrypt(cipher, key))
