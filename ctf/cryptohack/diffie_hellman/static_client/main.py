from sage.all import *
from pwn import *

from Crypto.Util.number import *
from Crypto.Cipher import AES

import random
import hashlib
import json

def smooth_prime(n: int) -> int:
    old, prime = Integer(1), 1
    P = Primes()
    while not isPrime(prime + 1) or ((prime + 1).bit_length() <= n):
        old = P.next(old)
        prime *= old
    return (prime + 1)

def smooth_p(n: int) -> int:
    mul = 1
    i = 1
    while 1:
        mul *= i
        if (mul + 1).bit_length() >= n and isPrime(mul + 1):
            return mul + 1
        i += 1

# if u want to solve static_client set PORT=13373
# instead, if u wanto to solve static_client_2 set PORT=13378
IP, PORT = "socket.cryptohack.org", 13378
client = connect(IP, PORT)

alice = json.loads(client.recvline().decode().split("Intercepted from Alice: ")[1])
bob = json.loads(client.recvline().decode().split("Intercepted from Bob: ")[1])
alice.update(json.loads(client.recvline().decode().split("Intercepted from Alice: ")[1]))

n_bits = int(alice.get("p"), 16).bit_length()
print(f"{n_bits = }")
smooth = smooth_p(n_bits)
data = {"p": hex(smooth), "g": alice.get("g"), "A": alice.get("A")}

client.sendline(json.dumps(data).encode())
new_bob = json.loads(client.recvline().decode().split("Bob says to you: ")[1])
new_bob.update(json.loads(client.recvline().decode().split("Bob says to you: ")[1]))

b = discrete_log(
    Mod(
        int(new_bob.get("B"), 16),
        smooth
    ),
    Mod(
        int(alice.get("g"), 16),
        smooth
    ),
    smooth - 1
)

if pow(int(alice.get("g"), 16), b, int(alice.get("p"), 16)) != int(bob.get("B"), 16):
    print("Bob's secret is not correct")

secret = pow(int(alice.get("A"), 16), b, int(alice.get("p"), 16))

sha1 = hashlib.sha1()
sha1.update(str(secret).encode())
key = sha1.digest()[:16]

cipher = AES.new(key, AES.MODE_CBC, bytes.fromhex(alice.get("iv")))
flag = cipher.decrypt(bytes.fromhex(alice.get("encrypted")))
print(f"{flag = }")

client.close()
