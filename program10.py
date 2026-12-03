import sqlite3, os, hashlib, hmac
 
def make_hash(password, salt=None):
    if salt is None:
        salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256",password.encode(),salt,600000)
    return salt, digest
 
def verify(password, salt, saved_hash):
    _, candidate = make_hash(password, salt)
    return hmac.compare_digest(candidate, saved_hash)
 
db = sqlite3.connect("users.db")
cur = db.cursor()
cur.execute("""CREATE TABLE IF NOT EXISTS users(username TEXT PRIMARY KEY, salt BLOB, pw_hash BLOB)""")

username=input("Enter registration user name:")
password=input("Enter registrtaion password:");
salt, digest = make_hash(password)
cur.execute("INSERT OR REPLACE INTO users VALUES (?, ?, ?)",(username, salt, digest))
db.commit()
 
entered = input("Enter your password for login:")
cur.execute("SELECT salt, pw_hash FROM users WHERE username=?",(username,))
row = cur.fetchone()
 
if row and verify(entered, row[0], row[1]):
    print("Login successful")
else:
    print("Invalid username or password")
db.close()

