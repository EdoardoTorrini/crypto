from sage.all import *
from pwn import *
from Crypto.Util.number import *
from Crypto.Util.Padding import pad, unpad
from Crypto.Cipher import AES

import hashlib
import json

import random

IP, PORT = "socket.cryptohack.org", 13373
client = connect(IP, PORT)

try:
    
    roba = client.recvuntil(b"Bob connects to you, send him some parameters: ").decode()
    param_alice = json.loads(roba.split("\n")[0].split("Intercepted from Alice: ")[1].strip())
    param_bob = json.loads(roba.split("\n")[1].split("Intercepted from Bob: ")[1].strip())
    enc_alice = json.loads(roba.split("\n")[2].split("Intercepted from Alice: ")[1].strip())
    iv, enc_flag = bytes.fromhex(enc_alice.get("iv")), bytes.fromhex(enc_alice.get("encrypted"))
    
    p, A = int(param_alice.get("p"), 16), int(param_alice.get("A"), 16)

    # in questo modo Bob calcola A^b mod p -> secret
    my_data = {
        "p": hex(p),
        "g": hex(A),
        "A": "0x01"
    }

    client.sendline(json.dumps(my_data).encode())
    roba = client.recvall().decode()
    B = int(json.loads(roba.split("\n")[0].split("Bob says to you: ")[1].strip()).get("B"), 16)
    enc_bob = json.loads(roba.split("\n")[1].split("Bob says to you: ")[1].strip())
    print(f"{B = }")
    
    secret = B

    sha1 = hashlib.sha1()
    sha1.update(str(secret).encode())
    key = sha1.digest()[:16]
    
    cipher = AES.new(key, AES.MODE_CBC, iv)
    flag = cipher.decrypt(enc_flag)
    print(f"{flag = }")


except KeyboardInterrupt:
    print(f"[+] closing connection")

except AssertionError:
    print(f"[+] assertion error")

except Exception as err:
    print(f"[-] error msg: {err}")

client.close()
