from pwn import *

r = remote('167.99.82.136', 30704)
# r = remote('127.0.0.1', 1337)

def get_flag(r):
    t = r.recvuntil(b'Your option:')
    r.sendline(b'1')
    return r.recvline()

def get_xored(r):
    t = r.recvuntil(b'Your option:')
    r.sendline(b'2')

    t = r.recvuntil(b'Enter plaintext:')
    r.sendline(b'000000000000000000000000000000')
    return r.recvline()


iteration = 0
values_xor = [set([x for x in range(256)]) for _ in range(15)]
while True:
    txt = get_xored(r).strip().decode()
    for j in range(0, 30, 2):
        values_xor[j // 2].discard(int(txt[j:j+2], 16))

    totals = [len(x) for x in values_xor]
    maxxed = max(totals)
    print(iteration, totals, maxxed, sum(totals) - 15)
    iteration += 1

    if maxxed == 1:
        values_xor = [x.pop() for x in values_xor]
        print(values_xor)
        break

iteration = 0
values_flag = [set([x for x in range(256)]) for _ in range(15)]
while True:
    txt = get_flag(r).strip().decode()
    for j in range(0, 30, 2):
        values_flag[j // 2].discard(int(txt[j:j+2], 16))

    totals = [len(x) for x in values_flag]
    maxxed = max(totals)
    print(iteration, totals, maxxed, sum(totals) - 15)
    iteration += 1

    if maxxed == 1:
        values_flag = [x.pop() for x in values_flag]
        print(values_flag)
        break

def xor(a, b):
    return bytes([_a ^ _b for _a, _b in zip(a, b)])

FLAG = xor(values_xor, values_flag)
print(FLAG)