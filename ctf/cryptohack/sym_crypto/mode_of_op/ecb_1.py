from Crypto.Util.number import *
import requests


URL = "http://aes.cryptohack.org/block_cipher_starter"
REQ = requests.get(f"{URL}/encrypt_flag/")

enc_flag = REQ.json()["ciphertext"]

REQ = requests.get(f"{URL}/decrypt/{enc_flag}")

print(bytes.fromhex(REQ.json()["plaintext"]))
