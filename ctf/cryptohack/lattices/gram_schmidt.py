import numpy as np

# l'algoritmo di Gram Schmidt permette di calcolare, data una certa base v_1, v_2, ..., v_n in V per un certo spazio di vettori, la base ortogonale u_1, u_2, ..., u_n in V

def gram_schmidt(basis: list[np.array]) -> list[np.array]:

    if len(basis) == 0:
        raise Exception("empty basis provided.")
    
    orthogonal = []
    
    for v in basis:
        u = v.astype(np.float64)

        for prev_u in orthogonal:
            u_ij = np.dot(v, prev_u) / np.dot(prev_u, prev_u)
            u -= u_ij * prev_u
        orthogonal.append(u)
        # orthogonal.append(u / np.linalg.norm(u))
    
    return orthogonal


v_1 = np.array([4, 1, 3, -1])
v_2 = np.array([2, 1, -3, 4])
v_3 = np.array([1, 0, -2, 7])
v_4 = np.array([6, 2, 9, -5])

ortho = gram_schmidt([v_1, v_2, v_3, v_4])
for i, v in enumerate(ortho):
    print(f"u_{i}: {v}")


# questo restituisce una base ortogonale, non normalizzata, se si vuole una base ortonormale
# basta aggiungere la normalizzazione prima di appendere il vettore alla lista di vettori della base ortogonale
