text = "Hello world"
result = "".join(chr(ord(ch) ^ 0) for ch in text)
print("Original:", text)
print("Result  :", result)
print("Values  :", [ord(ch) ^ 0 for ch in text])
