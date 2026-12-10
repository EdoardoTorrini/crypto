import requests
import os
import string
import random

from Crypto.Cipher import DES3

url = f"http://aes.cryptohack.org/triple_des"

def xor(a, b):
    return bytes(x ^ y for x,y in zip(a, b * (1 + len(a) // len(b))))

def encrypt(key: str, plain: str) -> bytes:
    req = requests.get(f"{url}/encrypt/{key}/{plain}")
    return bytes.fromhex(req.json()["ciphertext"])

def encrypt_flag(key: str) -> bytes:
    req = requests.get(f"{url}/encrypt_flag/{key}")
    return bytes.fromhex(req.json()["ciphertext"])

key = b"\x00" * 8 + b"\xff" * 8 + b"\x00" * 8

# the problem in this challenge is the possibility of choose the key use to encrypt the flag
# if we use the weak key - DES - is possibile to remove the use of the "^ iv" and the correct working of the encrypt function
# it is important to use the above syntax because if we use b"\x00" * 24 the pycryptodome lib return an error of:
# Triple DES key degenerates to single DES, but it is necessary to use only the [full] weak key (all 0 or all 1)
# using the above notation we have at the and eDes(\x00 * 8, eDes(\xff * 8, eDes(\x00 * 8, eDes(\x00 * 8, eDes(\xff * 8, eDes(\x00 * 8))))))
# is possible to simplify at first the two center DES, and continue with the couple in the center

flag = encrypt(key.hex(), encrypt_flag(key.hex()).hex())
print(f"{flag = }")
