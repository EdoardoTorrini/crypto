import requests
from collections import defaultdict
from tqdm import tqdm

from Crypto.Cipher import ARC4

# https://en.wikipedia.org/wiki/Fluhrer,_Mantin_and_Shamir_attack
# https://kevinliu.me/posts/rc4/
# RC4 vulnerabilities - in WEP authentication

def xor(x: bytes, y: bytes) -> bytes:
    return bytes([ a^b for a, b in zip(x, y) ])

def send_cmd(ciphertext: str, nonce: str):
    url = "http://aes.cryptohack.org/oh_snap/send_cmd"
    req = requests.get(f"{url}/{ciphertext}/{nonce}")
    
    if req.status_code != 200:
        i = 0

    return req.json()

def main():
    flag = b""
    ct = b"\x00"
    A = 0

    while b"}" not in flag:

        results = []
        for x in tqdm(range(256)):
            iv = bytes( [A + 3, 255, x] ) 
            ret = send_cmd(ct.hex(), iv.hex())
            
            known_key = iv + flag
            S = [ k for k in range(256) ]
            j = 0
            
            for i in range(A + 3):
                j = (j + S[i] + known_key[i % len(known_key)]) % 256
                S[i], S[j] = S[j], S[i]
            
            i += 1
            # FSM formula
            reveal = bytes.fromhex(ret["error"].split(":")[1].strip())
            reveal = int.from_bytes(reveal)
            results.append((reveal - j - S[i]) % 256)
        
        next_byte = max(set(results), key = results.count)
        flag += bytes([ next_byte ])
        A += 1
        
        import os
        os.system("clear")
        
        print(f"{next_byte = }, {chr(next_byte) = } ")
        print(f"{flag = }")
            
    print(f"{flag = }")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("out")
