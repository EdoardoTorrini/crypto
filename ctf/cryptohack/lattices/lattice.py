import numpy as np

# dato un set di vettori linearmente indipendenti v_1, v_2, ..., v_n in R^m 
# il reticolo L generato da v_1, v_2, ..., v_n è un set di vettori linearmente indipendenti v_1, v_2, ..., v_n con coefficenti interi
# L = a_1 * v_1 + a_2 * v_2 + ... + a_k * v_k : a_1, a_2, ..., a_k in Z

# la base di un reticolo è un qualunque set di vettori linearmente indipendenti che generano il reticolo L.
# la scelta della base non è unica

# usando la base, possiamo raggiungere qualunque punto del reticolo con una combinazione lineare dei vettori v_1, ..., v_n con coefficenti scalari t_1, ..., t_n; 0 <= t_i < 1
# i vettori della base sono anche chiamati FUNDAMENTAL DOMAIN

v = np.array([2, 5])
u = np.array([3, 1])

# possiamo calcolare il volume del dominio fondamentale dei vettori base
# creaiamo la matrice con i vettori v, u

A = np.matrix([v, u])
print(f"{A = }")

# per calcolare il volume utilizziamo il determinante

vol = np.abs(np.linalg.det(A))
print(f"{vol = }")


v_1 = np.array([6, 2, -3])
v_2 = np.array([5, 1, 4])
v_3 = np.array([2, 7, 1])

import sympy as sp

A = np.matrix([v_1, v_2, v_3])
print(f"{A = }")

# vol = np.abs(np.linalg.det(A)) it could be wrong for the roundoff_errors = np.finfo(np.float64).eps
vol = np.abs(sp.Matrix(A).det())
print(f"{vol = }")
