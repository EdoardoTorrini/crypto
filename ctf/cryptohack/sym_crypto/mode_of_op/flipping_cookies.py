import requests

def xor(a: bytearray, b: bytearray) -> bytearray:
    assert len(a) == len(b)
    return bytearray(x ^ y for x, y in zip(a, b))

URL = "http://aes.cryptohack.org/flipping_cookie"
GET_COOKIES, CHECK_ADMIN = f"{URL}/get_cookie", f"{URL}/check_admin"

BLOCK_SIZE = 16
INJECT = b"\x00" * 6 + xor(b"True;", b"False") + b"\x00" * 5

REQ = requests.get(GET_COOKIES)
cipher = bytes.fromhex(REQ.json()["cookie"])

iv, cookies = cipher[:BLOCK_SIZE], cipher[BLOCK_SIZE:]
new_iv = xor(iv, INJECT)

REQ = requests.get(f"{CHECK_ADMIN}/{cookies.hex()}/{new_iv.hex()}")
print(REQ.json())
