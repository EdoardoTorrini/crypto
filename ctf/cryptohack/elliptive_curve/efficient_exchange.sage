from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from hashlib import sha1

F = GF(9739)
EC = EllipticCurve(F, [497, 1768])

G, nb = EC(1804, 5368), 6534

Qax = F(4726)
rhs = Qax ** 3 + EC.a4() * Qax + EC.a6()

# non è necessario inviare tutte e due le coordinate, in quanto una è simmetrica rispetto alle x
Qas = [ EC(Qax, y) for y in rhs.sqrt(all=True) ]

iv, enc_flag = bytes.fromhex("cd9da9f1c60925922377ea952afc212c"), bytes.fromhex("febcbe3a3414a730b125931dccf912d2239f3e969c4334d95ed0ec86f6449ad8")

for Qa in Qas:
  R = nb * Qa
  key = sha1(str(R[0]).encode()).digest()[:16]

  cipher = AES.new(key, AES.MODE_CBC, iv)
  print(cipher.decrypt(enc_flag))
