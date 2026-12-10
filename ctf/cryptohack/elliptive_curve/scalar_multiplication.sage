F = GF(9739)
EC = EllipticCurve(F, [497, 1768])

X, n = EC(2339, 2213), 7863

Q, R = X, EC(0)
while n > 0:
  if (n % 2) == 1:
    R = R + Q

  Q, n = Q + Q, n // 2
 
print(R)
