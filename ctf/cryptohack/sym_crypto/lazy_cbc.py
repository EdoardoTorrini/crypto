import requests
import os, json

'''

# vuln: KEY as the IV
@scenario: a server implements a CBC scheme by using the KEY as the IV (fixed)
@scenario: you can ask the server to decrypt a message

@attack: send to the server a msg with 2 equal block BB
@attack: obtain P_1 = D(k, B) ^ IV
@attack: obtain P_2 = D(k, B) ^ B
@attack: KEY = IV = P_1 ^ P_2 ^ B

'''

def xor(a: bytes, b: bytes) -> bytes:
    assert len(a) == len(b)
    return bytes([x ^ y for x, y in zip(a, b)])

URL = "http://aes.cryptohack.org/lazy_cbc"
ENCRYPT, DECRYPT = f"{URL}/encrypt", f"{URL}/receive"
GET_FLAG = f"{URL}/get_flag"

BLOCK_SIZE = 16

data = "00000000000000000000000000000000"
REQ = requests.get(f"{ENCRYPT}/{data}")
cipher = json.loads(REQ.text)["ciphertext"]

REQ = requests.get(f"{DECRYPT}/{cipher}{cipher}")
decrypt = json.loads(REQ.text)["error"]

B = decrypt.split(": ")[1][BLOCK_SIZE * 2:]
key = xor(bytes.fromhex(cipher), bytes.fromhex(B))

REQ = requests.get(f"{GET_FLAG}/{key.hex()}")
plaintext = json.loads(REQ.text)["plaintext"]

print(f"[ FLAG ]: {bytes.fromhex(plaintext)}")
