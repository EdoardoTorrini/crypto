from Crypto.Util.number import inverse
from sage.all import *

class coord:

    def __init__(self, x, y):
        self.x = x
        self.y = y
        
    def __str__(self):
        return f"coord({self.x}, {self.y})"

class EC:

    def __init__(self, p):

        # number of points into the EC
        self.p = p

        # point to infinity
        self.zero = coord(0,0)

    def add(self, P, Q):

        # definition of sum of two points on EC
        if P == self.zero:
            return Q

        if Q == self.zero:
            return P

        if P.x == Q.x and P.y == -Q.y:
            return self.zero
            
        if P != Q:
            # inverse function: definition -> inverse(u: long, v: long) -> long -> return the inverse of u mod v
            Lambda = (Q.y - P.y) * inverse(Q.x - P.x, self.p)
        else:
            Lambda = (
                3 * (P.x * Q.x) + 
                417826948860567519876089769167830531934 * P.x + 
                177776968102066079765540960971192211603
            ) * \
            inverse(P.y + Q.y + 3045783791, self.p)

        # calculate the module of the Lambda
        Lambda %= self.p
        R = coord(0,0)
        R.x = (Lambda ** 2 - P.x - Q.x - 208913474430283759938044884583915265967) % self.p
        R.y = (Lambda * (P.x - R.x) - P.y - 3045783791) % self.p
        return R

    def mul(self, P, n):
        Q = P
        R = self.zero
        while n > 0:
            if n % 2 == 1:
                R = self.add(R,Q)
            n >>= 1
            Q = self.add(Q,Q)
        return R

def BSGS(G, PA, n, E):

    # Normally ceil(sqrt(n)) should work but for some reason some test cases break this
    M = ceil(sqrt(n)) + 1
    y = PA
    log_table = {}
    
    for j in range(M):
        log_table[j] = (j, j * G)

    inv = -M * G
    
    for i in range(M):
        for x in log_table:
            if log_table[x][1] == y:
                return i * M + log_table[x][0]
    
        y += inv
        
    return None

def pohlig_hellman_EC(G, PA, E, debug=True):
    """ Attempts to use Pohlig-Hellman to compute discrete logarithm of A = g^a mod p"""
    
    # This code is pretty clunky, naive, and unoptimized at the moment, but it works.

    n = E.order() 
    # originale -> factors = [p_i ** e_i for (p_i, e_i) in factor(n)]
    factors = [p_i ** e_i for (p_i, e_i) in factor(n)][:-2]
    print(factors)
    crt_array = []

    if debug:
        print("[x] Factored #E(F_p) into %s" % factors)

    for p_i in factors:
        g_i = G * (n // p_i)
        h_i = PA * (n // p_i)
        x_i = BSGS(g_i, h_i, p_i, E)
        if debug and x_i != None:
            print("[x] Found discrete logarithm %d for factor %d" % (x_i, p_i))
            crt_array += [x_i]
        
        elif x_i == None:
            print("[] Did not find discrete logarithm for factor %d" % p_i)


    return crt(crt_array, factors)