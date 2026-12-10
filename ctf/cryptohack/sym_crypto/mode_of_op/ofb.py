import requests
import string

flag = "crypto{"

URL = "http://aes.cryptohack.org/symmetry"
ENCRYPT, ENCRYPT_FLAG = f"{URL}/encrypt", f"{URL}/encrypt_flag"

BLOCK_SIZE = 16

REQ = requests.get(ENCRYPT_FLAG)
cipher = bytes.fromhex(REQ.json()["ciphertext"])

iv, enc_flag = cipher[:BLOCK_SIZE], cipher[BLOCK_SIZE:]
print(f"iv: {iv.hex()}, flag: {enc_flag.hex()}")

while 1:
    for alpha in string.printable:

        tmp = flag + alpha
        REQ = requests.get(f"{ENCRYPT}/{tmp.encode().hex()}/{iv.hex()}")
    
        try:
            enc = REQ.json()["ciphertext"]

        except: pass

        length = len(enc)
        if enc == enc_flag.hex()[:length]:
            print(f"[+] find alpha: {alpha}")
            flag += alpha; break
    else:
        break

print(f"flag: {flag}")
