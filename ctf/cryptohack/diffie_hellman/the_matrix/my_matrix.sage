import random

P = 2
N = 50
E = 31337

FLAG = b'c'

def bytes_to_binary(s: bytes) -> List[int]:
    # serve per convertire un cioppo di bytes in binario e lo converte in una lista di bit
    bin_str = ''.join(format(b, '08b') for b in s)
    bits = [int(c) for c in bin_str]
    return bits

def generate_mat():
    while True:
        msg = bytes_to_binary(FLAG)
        print(msg)
        msg += [random.randint(0, 1) for _ in range(N*N - len(msg))]
        print(msg)

        rows = [msg[i::N] for i in range(N)]
        mat = Matrix(GF(2), rows)

        # se il determinante è diverso da 0 allora vuol dire che la matrice è invertibile
        # l'ordine moltiplicativo nelle matrici si riferisce all'intero poritivo k
        # mat^k = I dove I è la matrice identità
        if mat.determinant() != 0 and mat.multiplicative_order() > 10^12:
            return mat

def load_matrix(fname):
    data = open(fname, 'r').read().strip()
    rows = [list(map(int, row)) for row in data.splitlines()]
    return Matrix(GF(P), rows)

def save_matrix(M, fname):
    open(fname, 'w').write('\n'.join(''.join(str(x) for x in row) for row in M))

mat = generate_mat()

ciphertext = mat^E
save_matrix(ciphertext, 'tmp.enc')
