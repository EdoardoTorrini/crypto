M = Matrix(GF(2), [list(map(int, row)) for row in open("flag.enc").read().splitlines()])

# bisogna trovare l'inverso moltiplicativo all'interno del gruppo formato
E_inv = pow(31337, -1, M.multiplicative_order())

print("Order mat:", M.multiplicative_order())
print("E_inv:", E_inv)

M ^= E_inv
bin_flag = ''.join([str(bit) for col in M.columns()[:(32*8//50)+1] for bit in col])
print(bytes.fromhex(hex(int(bin_flag[:34*8],2))[2:]).decode())