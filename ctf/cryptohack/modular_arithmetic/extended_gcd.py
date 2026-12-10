#!/usr/bin/python3

from sage.all import *

p, q = 26513, 32321

x, u, v = xgcd(p, q)
print(f"[ X ]: {x}, [ U ]: {u}, [ V ]: {v}")

