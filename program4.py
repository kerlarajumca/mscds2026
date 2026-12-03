import string
 
plain = string.ascii_uppercase
coded = "QWERTYUIOPASDFGHJKLZXCVBNM"
def encrypt(text):
    table = str.maketrans(plain + plain.lower(),coded + coded.lower())
    return text.translate(table)
 
def decrypt(text):
    table = str.maketrans(coded + coded.lower(),plain + plain.lower())
    return text.translate(table)
 
msg = "Hello Vaagdevi"
cipher = encrypt(msg)
print("Original :", msg)
print("Encrypted:", cipher)
print("Decrypted:", decrypt(cipher))

