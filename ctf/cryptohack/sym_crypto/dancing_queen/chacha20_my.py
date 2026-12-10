#!/usr/bin/env python3

from os import urandom


FLAG = b'crypto{?????????????????????????????}'


def bytes_to_words(b):
    return [int.from_bytes(b[i:i+4], 'little') for i in range(0, len(b), 4)]

# revert
def rotate(x, n):
    return ((x >> n) & 0xffffffff) | ((x << (32 - n)) & 0xffffffff)

def word(x):
    return x % (2 ** 32)

def words_to_bytes(w):
    return b''.join([i.to_bytes(4, 'little') for i in w])

def xor(a, b):
    return b''.join([bytes([x ^ y]) for x, y in zip(a, b)])


class MyChaCha:
    def __init__(self):
        self._state = []

    # revert
    def _inner_block(self, state):
        self._quarter_round(state, 3, 4, 9, 14)
        self._quarter_round(state, 2, 7, 8, 13)
        self._quarter_round(state, 1, 6, 11, 12)
        self._quarter_round(state, 0, 5, 10, 15)
        self._quarter_round(state, 3, 7, 11, 15)
        self._quarter_round(state, 2, 6, 10, 14)
        self._quarter_round(state, 1, 5, 9, 13)
        self._quarter_round(state, 0, 4, 8, 12) 

    def _quarter_round(self, x, a, b, c, d):
        x[b] = rotate(x[b], 7)
        x[b] ^= x[c]
        x[c] = word(x[c] - x[d])  # modular subtraction

        # undo: x[a] = word(x[a] + x[b]); x[d] ^= x[a]; x[d] = rotate(x[d], 8)
        x[d] = rotate(x[d], 8)
        x[d] ^= x[a]
        x[a] = word(x[a] - x[b])

        # undo: x[c] = word(x[c] + x[d]); x[b] ^= x[c]; x[b] = rotate(x[b], 12)
        x[b] = rotate(x[b], 12)
        x[b] ^= x[c]
        x[c] = word(x[c] - x[d])

        # undo: x[a] = word(x[a] + x[b]); x[d] ^= x[a]; x[d] = rotate(x[d], 16)
        x[d] = rotate(x[d], 16)
        x[d] ^= x[a]
        x[a] = word(x[a] - x[b])
    
    def _setup_state(self, key, iv):
        self._state = [0x61707865, 0x3320646e, 0x79622d32, 0x6b206574]
        self._state.extend(bytes_to_words(key))
        self._state.append(self._counter)
        self._state.extend(bytes_to_words(iv))

    def decrypt(self, c, key, iv):
        return self.encrypt(c, key, iv)

    def encrypt(self, plain: bytes, cipher: bytes, iv: bytes):
        key = b''
        self._counter = 1

        self._state = xor(cipher, plain) 
        self._state = bytes_to_words(self._state)
        for j in range(10):
            self._inner_block(self._state)
       
        return words_to_bytes(self._state[4:12])
