#!/usr/bin/python3

num = 8146798528947
print(f"{num} = x mod 6 -> {num % 17}")

num = 11
print(f"{num} = x mod 6 -> {num % 6}")

# Il piccolo teorema di Fermat dice che se p è un numero primo, allora per ogni intero a:
# pow(a, p) = a mod p -> pow(a, p - 1) = 1 mod p
# if we work into a finite field Fp, adding multiplying elements, and always obtain another element in the field.
# for all element in g in the field, there exists a unique integer d such that g * d = 1 mod p

p, n = 3, 13

# to find the value of d that satisfies the congruence 3 * d = 1 mod 13
d = pow(p, -1, n)
print(f"[ D ]: {d}")

# now we take a look on the root square into a multiplicative group Zp*
# think about a search a square root of 18

p = 29
a, b = set(), []
print(f"\n[ P ]: {p}")
for i in range(1, p - 1):
    x = pow(i, 2, p)
    a.add(x)
    b.append(x)

print(f"[ SET ]: {a}")
print(f"[ LIST ]: {b}")

# we can see not every element has a square root into a multiplicative group Zp*
# we say that an integer x is Quadratic Residue if there exists an a such that a^2 = x mod p
# if there is no solution then the integer is a Quadratic Non-Residue

from sage.all import *

ints, p = [14, 6, 11], 29
for square in ints:
    if square in a:
        root = mod(primitive_root(square), p)
        break

print(f"[ ROOT ]: {root}, [ SQUARE ]: {square}\n")

# quadratic residue * quadratic residue = quadratic residue
# quadratic residue * quadratic non-residue = quadratic non-residue
# quadratic non-residue * quadratic residue = quadratic non-residue
# quadratic non-residue * quadratic non-residue = quadratic residue

# we can assume that quadrati residue = +1 and quadratic non-residue = -1
# https://en.wikipedia.org/wiki/Legendre_symbol
# the Legendre Symbol gives an efficient way to determine whether an integer is a quadratic residue modulo an odd prime p
# ( a / p) = a ^ ((p - 1) / 2) mod p

from legendre_siymbol import *

for elem in ints:

# if check == 1 -> a is quadratic residue modulo p and a != 0 (mod p)
# if check == -1 -> a is quadratic non-residue modulo p
# if check == 0 -> a = 0 mod p
    check = pow(elem, (p - 1) // 2, p)

    if check == 1:
# if p = 3 mod 4 then: ((p + 1) / 4) + ((p + 1) / 4) = (((p - 1) + 2) / 2) gives us that:
# a = x ^ ((p + 1) / 4) is the square root of the quadratic residue x [ https://en.wikipedia.org/wiki/Legendre_symbol ]
        res = pow(elem, (p + 1) // 4, p)

        print(f"[ ROOT ]: {res}\n[ NUMBER ]. {elem}\n[ CHECK ]: {check}")

from tonelli_shanks_out import *

# all the prime that aren't 2 are on the form: p = 1 mod 4 or p = 3 mod 4 
# tonelli-shanks doesn't work for composite [ non prime ] moduli. finding square roots modulo composite is computionally equivalent
# to integer factorization - that is an hard problem 
