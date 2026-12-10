#!/usr/bin/python3
import itertools

key = None
cipher = "0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104"
cipher = bytes.fromhex(cipher)

guess = "c"
key = ord(guess) ^ cipher[0]

print(chr(ord("c") ^ cipher[0]))
print(chr(ord("r") ^ cipher[1]))
print(chr(ord("y") ^ cipher[2]))
print(chr(ord("p") ^ cipher[3]))
print(chr(ord("t") ^ cipher[4]))
print(chr(ord("o") ^ cipher[5]))
print(chr(ord("{") ^ cipher[6]))
print(chr(ord("}") ^ cipher[len(cipher) - 1]))

key = "myXORkey".encode().hex()
key = bytes.fromhex(key)

for i in range(len(cipher)):
    y = i % len(key)
    print(chr(key[y] ^ cipher[i]), end="")

print()
