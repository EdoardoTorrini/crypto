import requests
import hashlib
from Crypto.Util.number import *
from Crypto.Cipher import AES
from tqdm import tqdm

def decrypt(ciphertext, password_hash):
    ciphertext = bytes.fromhex(ciphertext)
    key = bytes.fromhex(password_hash)

    cipher = AES.new(key, AES.MODE_ECB)
    try:
        decrypted = cipher.decrypt(ciphertext)
        print(decrypted.decode())
    except:
        pass

URL = "http://aes.cryptohack.org/passwords_as_keys"
REQ = requests.get(f"{URL}/encrypt_flag/")

enc_flag = REQ.json()["ciphertext"]
print(f"{enc_flag = }")

WORDLIST_URL = "https://gist.githubusercontent.com/wchargin/8927565/raw/d9783627c731268fb2935a731a618aa8e95cf465/words"
REQ = requests.get(WORDLIST_URL)

wordlist = REQ.text.split("\n")
print(len(wordlist))

for elem in tqdm(wordlist):

    key = hashlib.md5(elem.encode()).hexdigest()
    decrypt(enc_flag, key)

