F = GF(9739)
 

EC = EllipticCurve(F, [497, 1768])
print(EC)

X = EC(5274, 2841)
Y = EC(8669, 740)

P, Q, R = EC(493, 5564), EC(1539, 4742), EC(4403, 5202)
S = P + P + Q + R
print(S)
