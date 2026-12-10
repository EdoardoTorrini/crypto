from output import out


def load_matrix(fname):
    data = open(fname, 'r').read().strip()
    rows = [list(map(int, row.split(' '))) for row in data.splitlines()]
    return Matrix(GF(p), rows)

p = 13322168333598193507807385110954579994440518298037390249219367653433362879385570348589112466639563190026187881314341273227495066439490025867330585397455471

iv = bytes.fromhex("334b1ceb2ce0d1bef2af9937cf82aad6")
enc_flag = bytes.fromhex("543e29415bdb1f694a705b2532a5beb7ebd7009591503ef3c4fbcebf9e62fe91307e5d98efcd49f9f3b1985956cafc89")

w, v = Matrix(GF(p), out.get("w")), Matrix(GF(p), out.get("v"))


G = load_matrix("generator.txt")
# num, den = w.column() * v.row(), v * v
# H = num / den

# assert H * v == w

print("[+] done")

is_diag = G.is_diagonalizable()

# P^-1 * A * P = J dove A è la nostra G
J, P = G.jordan_form(transformation=True)

# cambio della base da G a J per i vettori w e v
w_ = (P^(-1)) * w.T
v_ = (P^(-1)) * v.T

if not is_diag:
    print("[+] is not diagonalizable")

# estrazione della sotto-matrice M e valori scalari
M = J[-2:,-2:]
n = M[0,0]
v1, v2 = list(v_.T)[0][-2:]
w1, w2 = list(w_.T)[0][-2:]

# 
SECRET = int(n/w2 * (w1 - w2*v1/v2))
KEY_LENGTH = 128

from Crypto.Hash import SHA256
from Crypto.Cipher import AES

KEY = SHA256.new(data=str(SECRET).encode()).digest()[:KEY_LENGTH]

cipher = AES.new(KEY, AES.MODE_CBC, iv)
plaintext = cipher.decrypt(enc_flag)

print("[+] flag: ", plaintext)
