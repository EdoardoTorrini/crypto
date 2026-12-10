# Reticoli
Un reticolo $L$ è definito come tutte le possibili combinazioni lineari di un set di vettori linearmente indipendenti $v_1, v_2, ..., v_n \; \forall \; v_i \in \mathbb{R}^m$ e un vettore di coefficenti interi $a_1, a_2, ..., a_n \; \forall \; a_i \in \mathbb{Z}$:

$L = \{a_1 \cdot v_1 + a_2 \cdot v_2 + ... + a_n \cdot v_n \; | \; a_1, a_2, ..., a_n \in \mathbb{Z}\}$

Una **base** di un reticolo $L \subseteq \mathbb{R}^n$ è l'insieme di vettori linearmente indipendenti $\{v_1, v_2, ..., v_n\} \subseteq \mathbb{R}^n$ tali che:

$L = \left\{ \; \underset{i=1}{\overset{k}{\sum}} a_i \cdot v_i \; | \; a_i \in \mathbb{Z} \; \right\}$

I vettori della base vengono anche chiamati **fundamental domain**. Se $v \in L$ è un vettore appartenente a un reticolo $L \subseteq \mathbb{R}^n$, allora $||v||$ rappresenta la **norma euclidea** di quel vettore, ovvero la lunghezza di $v$ nello spazio euclideo. Calcolabile:

$||v|| = \sqrt{v_1^2 + v_2^2 + ... + v_n^2}$

Per poter applicare la teoria dei reticoli alla crittografia è necessario costruire il protocollo crittografico su un *"hard" problem*, che ci funga da base per il cifrario.
* ***shortest vector problem (sdv)***: trovare il vettore non nulla più piccolo in un reticolo $L$. In altre parole, trovare il vettore non nullo $v$ con $v \in L$ tale che $||v||$ sia minimo 
* ***closest vector problem (cdv)***: dato un vettore $w \in \mathbb{R}^m$ che non è in $L$ ($w \notin L$), trovare il vettore $v \in L$ che è il più "vicino" a $w$ in altre parole, trovare $v \in L$ in modo tale che $||v - w||$ sia minimo

Per l'SVP il problema è difficile da calcolare nel caso generico, ma per casi sufficientemente semplici (dimensione pari o inferiore a 4) è possibile calcolarlo in tempo polinomiale, mentre per dimensioni superiori bisogna accontentarsi di un'approssimazione.

Gauss ha sviluppato un algoritmo che permette di ottenere una **base ottimale** per un reticolo bidimensionale, data una base arbitraria. In più il vettore $v_1$ ottenuto dall'output dell'algoritmo è anche il vettore più corto non nullo in $L$, ovvero quello che risolve il ***sdv problem***.

[
    per dimensioni più grandi dei reticoli esiste un'altra riduzione chiamata ***LLL (Lenstra, Lenstra, Lovàsz)*** che permette la riduzione del lattice in tempo polinomiale.
]




# Post Quantum Cryptography 

* Code-Based Cryptography
* Lattice-Based Cryptography (GGH, NTRU o LWE)
* Multivariate-Based Cryptography 
* Isogeny-Based Cryptography
* Hash-Based Cryptography

Le più promettenti sono quelle **code-based cryptography** e **lattice-based cryptography**.

Se esistesse un computer quantistico sarebbe capace di invertire sia RSA che Diffie-Hellman attraverso l'**algoritmo di Shor**, per quanto riguarda la crittografia simmetrica basterebbe raddoppiare la dimensione delle chiave (secondo l'**algoritmo di Grover**).

Ci sono due possibili soluzioni
* **quantum cryptography** (opzione dei fisici): ci sono molti limiti fisici, e sono conosciuti pochi algoritmi (**bb84**)
* **quantum resistant** o **post quantum cryptography**: algoritmi che funzionano su computer classici, ma che sono resistenti ai computer quantistici (ma anche a quelli classici)

Non possono basarsi più su *fattorizzazione* e *logaritmo discreto*.


## Shor's Algorithm
Necessita una quantità enorme di *qbit*, ad oggi non ancora raggiunta.

IMPORTANTE
**Post-Quantum Cryptography** $\neq$ **Quantum Cryptography**

[...] cryptographic system that are secure against both quantum and classical computers, and can interoperate with existing communications protocols and networks [...]

***SIKE***: **Supersingular Isogeny Key Exchange**: permette di generare un segreto condiviso, ma è stato rotto.

**Lattice-Based Cryptography**: è lo standard scelto dal NIST come prossimo algoritmo di cifratura post-quantum.

$v = (0, 1)$ e $w = (1, 0)$ sono la base del **"normal" square lattice**

$v = (7, 3)$ e $w = (2, 1)$ sono anch'essi la base del **"normal" square lattice**

Questo per dimostrare che anche due basi molto diverse possono generare lo stesso reticolo finale.

$v = (29, 13)$ e $w = (76, 38)$ definendo questa come base di un certo lattice generato, dobbiamo porci una domanda:

Quale punto - generato dalla combinazione lineare dei vettori della base - che è il punto più vicino all'origine (escludendo il punto all'origine)?

Ad esempio:
```python
import numpy as np
v, w = np.array([29, 13]), np.array([76, 38])
O = np.array([0, 0])
z = 3 * v - w
# array([11, 1])

# distanza euclidea
np.linalg.norm(O - z)
# np.float64(11.045361017187261)
```
Ma possiamo fare di meglio?
```python
import numpy as np
v, w = np.array([29, 13]), np.array([76, 38])
O = np.array([0, 0])
z = 8 * v - 3 * w
# array([  4, -10])

np.linalg.norm(O - z)
# np.float64(10.770329614269007)
```
Questo tipo di problema è chiamato: **Shortest Vector Problem** dove trovare la soluzione per tentativi è abbastanza inefficiente. Nel caso in cui il reticolo sia di dimensione 2, può essere utilizzata un algoritmo che risolve il problema in tempo polinomiale: **riduzione gaussiana**.

Idea iniziale
Alice e Bob vogliono comunicare.
1. Alice genera un reticolo con 2 basi differenti:
    * ***good basis***: hanno una norma - lunghezza - piccola, e tendono ad essere **ortogonali** (deve tendere a 90°)
    * ***bad basis***: hanno una norma molto alta e sono molto schiacciati, quasi paralleli tra loro, l'angolo compreso deve tendere a 1°

La questione è che è molto più "facile" risolvere il SVP se si ha a disposizione una **good basis**, rispetto ad una **bad basis**, in questo modo la good basis sarà la **chiave privata**, mentre la bad basis sarà la **chiave pubblica**

2. Bob embedda il messaggio all'interno del reticolo, sceglie un punto sul reticolo che in qualche modo rappresenta il suo messaggio e invia ad Alice un punto molto vicino a quello ottenuto, in questo modo può ricavare il punto di partenza attraverso il **CVP**

Come passo da una base buona ad una cattiva?
Alice applica una trasformazione (moltiplicando per una matrice unimodulare) per rovinare la base creando una base cattiva.

## Learning with Errors

**learning without errors**

Alice ha un vettore secreto di numeri che è nota come chiave privata, mentre la chiave pubblica è un insieme di equazioni

| $S_k$ | $P_k$ |
|:-----:|:-----:|
| $x = 10$ | $77x + 7y + 28z + 23w = 2859$ |
| $y = 82$ | $21x + 19y + 30z + 48w = 3508$ |
| $z = 50$ | $4x + 24y + 33z + 38w = 3848$ |
| $w = 5$  | $8x + 20y + 84z + 61w = 6225$ |

Il vettore segreto è una soluzione per ognuna di queste equazioni. Nel caso di *learning without error* sono sufficienti le prime quattro equazioni per risolvere il sistema lineare, è facilmente risolvibile.

Andiamo a modificare il vettore dei termini noti applicando, per ogni riga, un errore.

| $S_k$ | $P_k$ |
|:-----:|:-----:|
| $x = 10$ | $77x + 7y + 28z + 23w  = 2859 + (-3) = 2856$ |
| $y = 82$ | $21x + 19y + 30z + 48w = 3508 + ( 2) = 3510$ |
| $z = 50$ | $4x + 24y + 33z + 38w  = 3848 + (-1) = 3847$ |
| $w = 5$  | $8x + 20y + 84z + 61w  = 6225 + ( 0) = 6225$ |

In questo modo il sistema lineare ha molte più incognite che equazioni, venendo chiamato anche **Over Determined System**, normalmente non ha soluzione.

Però è particolare, abbiamo creato una non-soluzione da una soluzione, tramite *backward*. È possibile modificare il vettore degli errori per permettere che siano il più vicino possibile alla realtà.

Aggiungiamo un layer -> aritmetica modulare.

| $S_k$ | $P_k$ |
|:-----:|:-----:|
| $x = 10$ | $77x + 7y + 28z + 23w  = 2859 + (-3) = 2856 \; (mod \; 89)$ |
| $y = 82$ | $21x + 19y + 30z + 48w = 3508 + ( 2) = 3510 \; (mod \; 89)$ |
| $z = 50$ | $4x + 24y + 33z + 38w  = 3848 + (-1) = 3847 \; (mod \; 89)$ |
| $w = 5$  | $8x + 20y + 84z + 61w  = 6225 + ( 0) = 6225 \; (mod \; 89)$ |

Questa può essere la base per il mio contributo pubblico.

| $S_k$ | $P_k$ |
|:-----:|:-----:|
| $x = 10$ | $77x + 7y + 28z + 23w  = 2859 + (-3) = 8$ |
| $y = 82$ | $21x + 19y + 30z + 48w = 3508 + ( 2) = 39$ |
| $z = 50$ | $4x + 24y + 33z + 38w  = 3848 + (-1) = 20$ |
| $w = 5$  | $8x + 20y + 84z + 61w  = 6225 + ( 0) = 84$ |

Consideriamo che Bob vuole inviare un messaggio $m = \{0, 1\}$ il messaggio più semplice possibile.
1. Bob selezione alcune delle equazioni del contributo pubblico di Alice:
$$
    21x + 19y + 30z + 48w = 39\text{ (mod 89)} \\
    4x + 24y + 33z + 38w = 20\text{ (mod 89)}  \\
    5x + 24y + 79z + 27w = 49\text{ (mod 89)} 
$$

separiamo il contributo dal vettore errore
$$
    21x + 19y + 30z + 48w = 37 + (2)\text{ (mod 89)} \\
    4x + 24y + 33z + 38w = 21 + (-1)\text{ (mod 89)}  \\
    5x + 24y + 79z + 27w = 51 + (-2)\text{ (mod 89)} 
$$

e li sommiamo tra di loro
$$
    30x + 67y + 53z + 24w = 20 + (-1)\text{ (mod 89)}
$$

Se ignoriamo l'errore, il vettore segreto è una soluzione per ognuna delle equazione che abbiamo sommato insieme, ma allora è anche soluzione della nuova equazione che abbiamo ottenuto dalla somma delle $k$ equazioni

| 0 | 1 |
|:-:|:-:|
| $30x + 67y + 53z + 24w = 19\text{ (mod 89)}$ | $30x + 67y + 53z + 24w = 19 + \lfloor\frac{89}{2}\rfloor\text{ (mod 89)}$ |

Consideriamo che Alice riceva l'equazione:
$$
    49x + 85y + 3z + 78w = 81\text{ (mod 89)}
$$

81 deve essere diviso in:
* encoded bit $\rightarrow 2$ è simile a $0$ (con una certa tolleranza) -> quindi possiamo capire che il bit che volesse mandare è 0
* actual solution $\rightarrow 79$

Alice ha la conoscenza del vettore segreto e può calcolare:
$ 49 \cdot 10 + 85 \cdot 82 + 3 \cdot 50 + 78 \cdot 5 = 79\text{ mod(89)}$

Fondiamo il concetto di **Learning with Error** con il **CVP** (Closest Vector Problem), infatti il punto che otteniamo è vicino ad un punto definito da un vettore all'interno del nostro reticolo.