import requests
import string
from itertools import permutations

url = "http://aes.cryptohack.org/ctrime/encrypt"

def encrypt(plain: str) -> bytes:
    uri = f"{url}/{plain}"
    req = requests.get(uri)
    assert req.status_code == 200

    cipher = req.json()["ciphertext"]
    return bytes.fromhex(cipher)

# https://www.acunetix.com/vulnerabilities/web/crime-ssl-tls-attack/
# in this case the problem is the comprension, that can leak some information about the plain text
# it compress everything before the encryption

flag = "crypto{"

# a little problem from crypto{CRIM to crypto{CRIME it does not work
# a little of guess and you can find your flag
flag = "crypto{CRIME"

alphabet = string.ascii_letters + string.digits + "{_}@!?"

cipher = encrypt(flag.encode().hex())
mi = len(cipher)

while True:
    for alpha in alphabet:
        cipher = encrypt((flag + alpha).encode().hex())
        if mi == len(cipher):
            flag += alpha
            print(f"{flag = }")
            break
    else:
        if flag[-1] == "}":
            print("all gud")
            print(f"flag: {flag}")
        break
