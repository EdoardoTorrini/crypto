import requests

def xor(a: bytearray, b: bytearray) -> bytearray:
    assert len(a) == len(b)
    return bytearray(x ^ y for x, y in zip(a, b))

URL = "http://aes.cryptohack.org/ecbcbcwtf"
DECRYPT, ENCRYPT = f"{URL}/decrypt", f"{URL}/encrypt_flag/"

BLOCK_SIZE = 16
flag = b""

REQ = requests.get(ENCRYPT)
iv, enc_flag = bytes.fromhex(REQ.json()["ciphertext"])[:BLOCK_SIZE], bytes.fromhex(REQ.json()["ciphertext"])[BLOCK_SIZE:]

# print(f"{iv.hex() = }", f"{len(iv) = }")
# print(f"{enc_flag.hex() = }", f"{len(enc_flag) = }")

REQ = requests.get(f"{DECRYPT}/{enc_flag[:BLOCK_SIZE].hex()}")

tmp = bytes.fromhex(REQ.json()["plaintext"])
flag += xor(tmp, iv)

REQ = requests.get(f"{DECRYPT}/{enc_flag[BLOCK_SIZE:].hex()}")
flag += xor(enc_flag[:BLOCK_SIZE], bytes.fromhex(REQ.json()["plaintext"]))

print(f"{flag = }")
