import hashlib

# Reuse RSA values from above
p = 17
q = 11
n = p * q
phi = (p - 1) * (q - 1)
e = 7

def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d

d = mod_inverse(e, phi)

# ---------- Hash Function ----------
def hash_message(message):
    return int(hashlib.sha256(message.encode()).hexdigest(), 16)

# ---------- Sign ----------
def sign(message, d, n):
    h = hash_message(message)
    signature = pow(h, d, n)
    return signature

# ---------- Verify ----------
def verify(message, signature, e, n):
    h = hash_message(message)
    h_from_sig = pow(signature, e, n)
    return h == h_from_sig


# ---------- TEST ----------
message = "Kashif"

signature = sign(message, d, n)

print("\nOriginal Message:", message)
print("Signature:", signature)

# Verify correct message
print("Verification:", verify(message, signature, e, n))

# Modify message
fake_message = "Kashif1"
print("Verification after change:", verify(fake_message, signature, e, n))