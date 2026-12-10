#!/usr/bin/python3

from Crypto.Util.number import long_to_bytes
from Crypto.Util.strxor import strxor

keys = [i for i in range(256)]
cipher = "73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d"

for key in keys:
    flag = ""
    for digit in bytes.fromhex(cipher):
        flag += chr(digit ^ key)

    if flag.find("crypto") > -1:
        print(flag)
