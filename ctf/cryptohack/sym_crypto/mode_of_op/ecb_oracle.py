import requests
import string

def rigth_shift(val: bytearray, pos: int):
    pos = pos % len(val)
    tmp, new = val[:pos], val[pos:]
    return bytearray.fromhex(new.hex() + tmp.hex())

URL = "http://aes.cryptohack.org/ecb_oracle/encrypt"

REQ = requests.get(f"{URL}/")
BLOCK_SIZE, NUM_BLOCK = 16, 2

flag = ""

try:
    
    fix = bytearray(BLOCK_SIZE * NUM_BLOCK)
    block = bytearray((BLOCK_SIZE * (NUM_BLOCK - 1)) + (BLOCK_SIZE - 1))

    # all the blocks
    for blocks in range(NUM_BLOCK, 0, -1):
    
        # single block
        for guess in range(BLOCK_SIZE - 1, -1, -1):

            # single character
            for alpha in string.printable:
                
                fix[-1] = ord(alpha)
                REQ = requests.get(f"{URL}/{fix.hex() + block.hex()}")
                cipher = bytearray.fromhex(REQ.json()["ciphertext"])

                if cipher[BLOCK_SIZE*(NUM_BLOCK - 1):BLOCK_SIZE*NUM_BLOCK].hex() == cipher[BLOCK_SIZE*(NUM_BLOCK * 2 - 1):BLOCK_SIZE*(NUM_BLOCK * 2)].hex():
                    print(f"[+] find new alpha: {alpha}, new flag: {flag + alpha}")
                    flag += alpha; break
                
            else:
                break
            
            fix = rigth_shift(fix, 1)
            
            if len(block) > 0: 
                block = rigth_shift(block, 1)
                del block[0]
        

except KeyboardInterrupt:
    print("[+] closing connection")

except Exception as err:
    print(f"[-] error msg: {err}")

print(f"[+] flag: {flag}")