from pwn import *
import json

from Crypto.Util.number import *
import base64
import codecs

from tqdm import tqdm

IP, PORT = "socket.cryptohack.org", 13377
client = connect(IP, PORT)

data = {"decoded": "val"}

try:

    for _ in tqdm(range(100)):
        q = json.loads(client.recvuntil(b"}").decode().strip())

        match q.get('type'):

            case "base64":
                data["decoded"] = base64.b64decode(q.get('encoded')).decode()

            case "hex":
                data["decoded"] = bytes.fromhex(q.get('encoded')).decode()

            case "rot13":
                data["decoded"] = codecs.decode(q.get('encoded'), 'rot_13')

            case "bigint":
                data["decoded"] = bytes.fromhex(q.get('encoded')[2:]).decode()

            case "utf-8":
                data["decoded"] = bytes.fromhex("".join([ hex(digit)[2:] for digit in q.get('encoded') ])).decode()

        client.sendline(json.dumps(data).encode())

    client.interactive()

except Exception as err:
    print(f"[ MSG ERROR ]: {err}")

client.close()