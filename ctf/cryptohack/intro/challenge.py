# byte to char

flag = [99, 114, 121, 112, 116, 111, 123, 65, 83, 67, 73, 73, 95, 112, 114, 49, 110, 116, 52, 98, 108, 51, 125]

for alpha in flag:
    print(f"{chr(alpha)}", end="")

print()


# hex to char
flag = "63727970746f7b596f755f77696c6c5f62655f776f726b696e675f776974685f6865785f737472696e67735f615f6c6f747d"

print(f"{bytes.fromhex(flag)}")


# base64 to char
import base64
flag = "72bca9b68fc16ac7beeb8f849dca1d8a783e8acf9679bf9269f7bf"

print(f"{base64.b64encode(bytes.fromhex(flag))}")

# long to bytes
from Crypto.Util.number import long_to_bytes
flag = 11515195063862318899931685488813747395775516287289682636499965282714637259206269

print(f"{long_to_bytes(flag)}")

# xor between each char of a string and a number
flag = "label"

print("crypto{", end="")
for alpha in flag:
    print(f"{chr(ord(alpha) ^ 13)}", end="")

print("}")

# some property of the xor
# commutative: A ^ B = B ^ A
# associative: A ^ (B ^ C) = (A ^ B) ^ C
# identity: A ^ 0 = A
# self-inverse: A ^ A = 0

key_1 = int("a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313", 16)
key_2 = key_1 ^ int("37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e", 16)
key_3 = key_2 ^ int("c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1", 16)
flag = key_1 ^ key_2 ^ key_3 ^ int("04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf", 16)

print(f"{long_to_bytes(flag)}")





