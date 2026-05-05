import math

# ---------- GCD ----------
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

# ---------- Modular Inverse ----------
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    return None

# ---------- Key Generation ----------
p = 17
q = 11

n = p * q
phi = (p - 1) * (q - 1)

# choose e
e = 7
while gcd(e, phi) != 1:
    e += 1

d = mod_inverse(e, phi)

print("Public Key (e, n):", (e, n))
print("Private Key (d, n):", (d, n))

# ---------- Encryption ----------
def encrypt(message, e, n):
    cipher = []
    for char in message:
        m = ord(char)
        c = pow(m, e, n)
        cipher.append(c)
    return cipher

# ---------- Decryption ----------
def decrypt(cipher, d, n):
    message = ""
    for c in cipher:
        m = pow(c, d, n)
        message += chr(m)
    return message


# ---------- TEST ----------
msg = "KASHIF"

cipher = encrypt(msg, e, n)
print("\nEncrypted:", cipher)

decrypted = decrypt(cipher, d, n)
print("Decrypted:", decrypted)