F = GF(9739)
EC = EllipticCurve(F, [497, 1768])

G, Qa, nb = EC(1804, 5368), EC(815, 3190), 1829

R = nb * Qa

from hashlib import sha1
print(sha1(str(R[0]).encode()).hexdigest())
