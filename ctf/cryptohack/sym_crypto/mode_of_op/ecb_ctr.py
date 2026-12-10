import requests
import string

def xor(a: bytearray, b: bytearray) -> bytes:
    return bytes([x ^ y for x, y in zip(a, b)])

URL = "http://aes.cryptohack.org/bean_counter/encrypt/"
BLOCK_SIZE = 16
PNG_HEADER = bytes([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 0x00, 0x00, 0x00, 0x0d, 0x49, 0x48, 0x44, 0x52])

REQ = requests.get(URL)
img = bytes.fromhex(REQ.json()["encrypted"])

first_block = img[:BLOCK_SIZE]
key = xor(first_block, PNG_HEADER)
print(f"{key.hex() = }")

decrypted_data = xor(img, key * (len(img) // len(key)))
with open("out/out.png", "wb") as f:
    f.write(decrypted_data)
