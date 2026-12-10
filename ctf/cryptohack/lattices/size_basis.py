import numpy as np

# v_1, v_2, ..., v_k in V sono linearmente indipendenti se l'unica soluzione dell'equazione: a_1 * v_1 + a_2 * v_2 + ... + a_k * v_k = 0
# è per a_1 = a_2 = ... = a_k = 0

# una BASE è un set di vettori LINEARMENTE INDIPENDENTI v_1, v_2, ..., v_n in V in modo tale che ogni vettore w in V può essere scritto come
# w = a_1 * v_1 + a_2 * v_2 + ... + a_k * v_n
# il numero di elementi della base è anche la dimensione dello spazio dei vettori

# definiamo la size di un vettore || v || usando l'inner product del vettore con se stesso (|| v ||)^2 = v * v
# una base è ORTOGONALE se per una base di un vettore v_1, v_2, ..., v_n in V, l'inner product tra due vettori differenti è zero: v_i * v_j = 0, i != j
# una base è ORTONORMALE se è ORTOGONALE e || v_i || = 1 per tutte le i nel set di vettori 

v = np.array([4, 6, 2, 5])
size = pow(np.dot(v, v), 0.5)

print(f"{size = }")
