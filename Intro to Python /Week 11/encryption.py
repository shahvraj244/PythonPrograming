def generate_keys():
    # Take 2 prime numbers
    p = 3461
    q = 3557

    # Calculate the product of 2 primes
    n = p * q
    
    # Public exponent
    e = 17

    # Private exponent
    phi = (p-1) * (q-1)
    d = pow(e, -1, phi)
    
    # The `pow(base, exp, mod)` function correctly computes the modular multiplicative inverse
    # for positive exponents. For a negative exponent, it does the modular inverse.
    # d = pow(e, -1, phi) is the correct way to calculate d in Python 3.8+.
    
    print(f"Calculated private exponent (d): {d}")

    return (e, n), (d,n) #(public), (private)

def encrypt(msg, public_key):
    e, n = public_key
    return pow(msg, e, n)

def decrypt(msg, private_key):
    d, n = private_key
    return pow(msg, d, n)

msg = 6658794

# The generate_keys function returns a tuple of (public_key, private_key)
public_key, private_key = generate_keys()

# Use the variables returned by generate_keys()
print(f"Public key: {public_key}")
print(f"Private key: {private_key}")

ciphertext = encrypt(msg, public_key)
plaintext = decrypt(ciphertext, private_key)

print(f"\nOriginal: {msg}")
print(f"Ciphertext: {ciphertext}")
print(f"Decrypted: {plaintext}")

