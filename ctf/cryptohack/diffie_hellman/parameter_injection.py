from Crypto.Util.number import *
from Crypto.Cipher import AES
from pwn import *

import json
import hashlib

IP, PORT = "socket.cryptohack.org", 13371
client = connect(IP, PORT)

try:

    roba = client.recvuntil(b"Send to Bob: ").decode().split("\n")[0].split("Alice: ")
    alice_val = json.loads(roba[1])
    p, g, A = int(alice_val.get("p"), 16), int(alice_val.get("g"), 16), int(alice_val.get("A"), 16)

    # print(f"p: {p}\ng: {g}\nA: {A}")
    
    client.sendline(json.dumps(alice_val).encode())
    client.recvuntil(b"Send to Alice: ")
    
    # sovrascrivo B = p, Alice calcolerà il segreto condiviso come: pow(B, a, p)
    # ma siccome B = p -> secret = pow(p, a, p) -> pow(p, a) è un multiplo di p
    # allora secret = pow(p, a, p) = 0
    payload = {"B": alice_val["p"]}
    client.sendline(json.dumps(payload).encode())
    roba = client.recvuntil(b"\n").decode().split("Alice: ")
    alice_final = json.loads(roba[1])

    iv, flag = bytes.fromhex(alice_final.get("iv")), bytes.fromhex(alice_final.get("encrypted_flag"))
    
    # Derive AES key from shared secret
    sha1 = hashlib.sha1()
    sha1.update(str(0).encode('ascii'))
    key = sha1.digest()[:16]

    cipher = AES.new(key, AES.MODE_CBC, iv)
    print(cipher.decrypt(flag))

except KeyboardInterrupt:
    print(f"[+] closing connection")

except Exception as err:
    print(f"[-] error msg: {err}")

client.close()