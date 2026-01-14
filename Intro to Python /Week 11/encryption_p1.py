def make_keys():
    # Take two primes 
    a = 7391
    b = 9331
    # Calculate the product of primes
    c = a * b
    # Public exponent
    d = 13
    # Compute phi(n)
    phi = (a - 1) * (b - 1)
    # Compute modular inverse of d modulo phi to get private exponent e
    e = pow(d, -1, phi)
    # The `pow(base, exp, mod)` function computes the modular multiplicative inverse
    # when using a negative exponent (Python 3.8+ supports pow(x, -1, mod)).
    print(f"The calculated private exponent e: {e}")
    # return public and private keys as (public_key, private_key), each a tuple (exponent, modulus)
    return (d, c), (e, c)

def encrypt(msg, public_key):
    d, c = public_key
    return pow(msg, d, c)

def decrypt(msg, private_key):
    e, c = private_key
    return pow(msg, e, c)

msg = 6658794

# The make_keys function returns a tuple of (public_key, private_key)
public_key, private_key = make_keys()
print(f"Public key: {public_key}")
print(f"Private key: {private_key}")

ciphertext = encrypt(msg, public_key)
plaintext = decrypt(ciphertext, private_key)

print(f"\nOriginal: {msg}")
print(f"Ciphertext: {ciphertext}")
print(f"Decrypted: {plaintext}")

