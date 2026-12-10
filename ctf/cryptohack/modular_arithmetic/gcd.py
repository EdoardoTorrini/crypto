#!/usr/bin/python3


# if a = 12, b = 8, we can calculate the divisor for each number:
# a = {1, 2, 3, 4, 6, 12}, b = {1, 2, 4, 8}, we can see that gcd(a, b) = 4

# if we assign a = 11 and b = 17 the gcd(a, b) = 1 that it means that they are coprime integers
# if a and b are prime, they are also coprime. if a is prime and b < a then a and b are coprime.

# if a is prime and b > a the a and b are not necessarily coprime

from Crypto.Util.number import GCD

a, b = 66528, 52920

x = GCD(a, b)
print(x)
