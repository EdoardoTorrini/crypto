import requests

def xor(a: bytes, b: bytes) -> bytes:
    return bytes([ x^y for x, y in zip(a, b) ])

def encrypt():
    url = "http://aes.cryptohack.org/stream_consciousness/encrypt/"
    req = requests.get(url)
    return bytes.fromhex(req.json()["ciphertext"])

def main():
    mtp = []
    for _ in range(100):
        ciphertext = encrypt()
        mtp.append(ciphertext.hex())
        print(f"{ciphertext = }")

    path = "./mtp.txt"
    with open(path, "w+") as f:
        f.write("\n".join(set(mtp)))

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("end")

# after saving the file
# using the same key for each encryption we can reduce the problem to mtp (AES-CTR) enable a block cipher to work as a stream cipher
# mtp mtp.txt
