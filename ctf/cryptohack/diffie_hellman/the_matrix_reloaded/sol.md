# Derivazione della formula per `SECRET` da forma di Jordan e vettori

## Contesto

Siano date:
- Una matrice invertibile $ G $ definita su un campo finito $ GF(p) $
- Un'esponente `SECRET` sconosciuto
- I vettori $ v, w $ tali che:

$w = H v = G^{\text{SECRET}} v$
L'obiettivo è trovare `SECRET` conoscendo $ G, v, w $.

---

## 1. Forma di Jordan di $ G $

Esiste una matrice invertibile $ P $ tale che:

$G = P J P^{-1}$

dove $ J $ è la forma normale di Jordan, a blocchi:

$J = \begin{pmatrix}
J_1 & 0 & \cdots & 0 \\
0 & J_2 & \cdots & 0 \\
\vdots & & \ddots & \vdots \\
0 & 0 & \cdots & J_m
\end{pmatrix}$

---

## 2. Cambio di base per i vettori $ v $ e $ w $

Definiamo:

$v' = P^{-1} v, \quad w' = P^{-1} w = P^{-1} G^{\text{SECRET}} v = J^{\text{SECRET}} v'$

Quindi:

$w' = J^{\text{SECRET}} v'$

---

## 3. Considerazione di un blocco di Jordan di dimensione 2x2

Prendiamo un blocco $ J_b $ di Jordan 2x2 estratto dalla parte inferiore di $ J $:

$J_b = \begin{pmatrix} n & 1 \\ 0 & n \end{pmatrix}$

---

## 4. Potenze di un blocco di Jordan

Le potenze di $ J_b $ sono date dalla formula:
$J_b^k = \begin{pmatrix}
n^k & k n^{k-1} \\
0 & n^k
\end{pmatrix}$

---

## 5. Applicazione di $ J_b^{\text{SECRET}} $ su $ v_b $

Sia la parte di $ v' $ corrispondente al blocco:

$v_b = \begin{pmatrix} v_1 \\ v_2 \end{pmatrix}$

e la corrispondente parte di $ w' $:

$w_b = \begin{pmatrix} w_1 \\ w_2 \end{pmatrix} = J_b^{\text{SECRET}} v_b = \begin{pmatrix}
n^{\text{SECRET}} & \text{SECRET} \cdot n^{\text{SECRET}-1} \\
0 & n^{\text{SECRET}}
\end{pmatrix} \begin{pmatrix} v_1 \\ v_2 \end{pmatrix}$
che moltiplicando diventa:
$\begin{cases}
w_1 = n^{\text{SECRET}} v_1 + \text{SECRET} \cdot n^{\text{SECRET} -1} v_2 \\
w_2 = n^{\text{SECRET}} v_2
\end{cases}$


---

## 6. Ricavare `SECRET`

Dalla seconda equazione:

$w_2 = n^{\text{SECRET}} v_2 \implies n^{\text{SECRET}} = \frac{w_2}{v_2} \quad \text{(assumendo } v_2 \neq 0)$

Sostituiamo nella prima:

$w_1 = \frac{w_2}{v_2} v_1 + \text{SECRET} \cdot \frac{w_2}{v_2} \cdot \frac{v_2}{n} = \frac{w_2}{v_2} v_1 + \text{SECRET} \cdot \frac{w_2}{n}$

Risolvendo per `SECRET`:

$w_1 - \frac{w_2}{v_2} v_1 = \text{SECRET} \cdot \frac{w_2}{n} \implies \text{SECRET} = \frac{n}{w_2} \left(w_1 - \frac{w_2}{v_2} v_1 \right)$

---

## 7. Formula finale

$\boxed{
\text{SECRET} = \frac{n}{w_2} \left(w_1 - \frac{w_2}{v_2} v_1 \right)
}$

---

## 8. Note

- La formula funziona sotto le assunzioni:
  - $ v_2 \neq 0 $
  - $ w_2 \neq 0 $
  - $ n $ è l'autovalore associato al blocco di Jordan.
- Questa è una soluzione parziale ottenuta considerando un blocco di Jordan di dimensione 2.
- Per matrici più grandi o blocchi maggiori, si può generalizzare o ripetere il procedimento sui diversi blocchi.

---
