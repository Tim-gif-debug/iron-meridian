#!/usr/bin/env python3
# Makes the same RSA signing key on every build, worked out from the App Store Connect key.
# Because the key never changes, Codemagic finds the distribution certificate it made the
# first time and reuses it, so a failed build never uses up another certificate slot.
# Prints a PEM key, or nothing if the App Store Connect key is not available.
import hashlib, hmac, os, sys, base64

secret = (os.environ.get('APP_STORE_CONNECT_PRIVATE_KEY', '') + os.environ.get('APP_STORE_CONNECT_KEY_IDENTIFIER', '')).strip()
if len(secret) < 40:
    sys.exit(0)

class Drbg:
    def __init__(self, seed):
        self.k = hashlib.sha256(b'meridian-dist-key-v1' + seed).digest()
        self.n = 0
    def bytes(self, count):
        out = b''
        while len(out) < count:
            self.n += 1
            out += hmac.new(self.k, self.n.to_bytes(8, 'big'), hashlib.sha256).digest()
        return out[:count]
    def int(self, bits):
        return int.from_bytes(self.bytes((bits + 7) // 8), 'big') >> (((bits + 7) // 8) * 8 - bits)

SMALL = [p for p in range(3, 2000) if all(p % d for d in range(2, int(p ** 0.5) + 1))]

def probable_prime(n, rng):
    for p in SMALL:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for _ in range(40):
        a = 2 + rng.int(n.bit_length()) % (n - 3)
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def prime(rng, e):
    while True:
        c = rng.int(1024) | (3 << 1022) | 1
        if (c - 1) % e and probable_prime(c, rng):
            return c

rng = Drbg(secret.encode())
e = 65537
p = prime(rng, e)
q = prime(rng, e)
while q == p:
    q = prime(rng, e)
if p < q:
    p, q = q, p
n = p * q
d = pow(e, -1, (p - 1) * (q - 1))

def der_len(k):
    if k < 128:
        return bytes([k])
    b = k.to_bytes((k.bit_length() + 7) // 8, 'big')
    return bytes([0x80 | len(b)]) + b

def der_int(v):
    b = v.to_bytes(max(1, (v.bit_length() + 7) // 8), 'big')
    if b[0] & 0x80:
        b = b'\x00' + b
    return b'\x02' + der_len(len(b)) + b

body = b''.join(der_int(v) for v in (0, n, e, d, p, q, d % (p - 1), d % (q - 1), pow(q, -1, p)))
der = b'\x30' + der_len(len(body)) + body
b64 = base64.b64encode(der).decode()
print('-----BEGIN RSA PRIVATE KEY-----')
for i in range(0, len(b64), 64):
    print(b64[i:i + 64])
print('-----END RSA PRIVATE KEY-----')
