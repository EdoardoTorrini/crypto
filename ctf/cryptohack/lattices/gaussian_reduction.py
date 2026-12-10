import numpy as np
import math as mt

# i reticoli possono essere utilizzati per costruire crittosistemi che basano la loro sicurezza su due problemi "hard"
#   - SHORTEST VECTOR PROBLEM (SVP): trovare il vettore non nulla più piccolo in un reticolo L.
#     in altre parole, trovare il vettore non nullo v con v in L tale che || v || sia minimo

#   - CLOSEST VECTOR PROBLEM (CVP): dato un vettore w in R^m che non è in L, trovare il vettore v in L che è il più "vicino" a w
#     in altre parole, trovare v in L in modo tale che || v - w || sia minimo

# per l'SVP il problema è difficile da calcolare nel caso generico, ma per casi sufficientemente semplici (dimensione pari o inferiore a 4)
# è possibile calcolarlo in tempo polinomiale, mentre per dimensioni superiori bisogna accontentarsi di un'approssimazione

# Gauss sviluppò il suo algoritmo per trovare una base ottimale per un reticolo bidimensionale data una base arbitraria
# inoltre l'output v_1 dell'algoritmo è un vettore minimo non nullo in L, e quindi risolve l'SVP

def gauss_lattice_reduction(v1: np.array, v2: np.array) -> tuple:

    while True:

        if  mt.sqrt(np.dot(v2, v2)) < mt.sqrt(np.dot(v1, v1)):
            v1, v2 = v2, v1
        
        m = round(np.dot(v1, v2) / np.dot(v1, v1))

        if m == 0:
            return (v1, v2)
        
        v2 = v2 - m * v1


v = np.array([846835985, 9834798552])
u = np.array([87502093, 123094980])

v1, v2 = gauss_lattice_reduction(v, u)
flag = np.dot(v1, v2)

print(f"{flag = }")
