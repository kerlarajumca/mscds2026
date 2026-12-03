text = "Hello world"
mask = 127
print("Char | ASCII(CH) | MASK | AND | OR  | XOR")
for ch in text:
    n = ord(ch)
    print(f"{ch:4} | {n:10}| {mask:4} | {n & mask:3} | {n | mask:3} | {n ^ mask:3}")


