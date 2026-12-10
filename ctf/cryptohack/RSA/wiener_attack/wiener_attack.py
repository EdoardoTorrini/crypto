'''
    - implementation of Wiener'b Attack -> on a big <e, N>
    - https://en.wikipedia.org/wiki/Wiener%27s_attack
'''

import gmpy2, sympy
from Crypto.Util.number import inverse

# CF coefficients
cflist_t = list[int]
# Convergents at each coefficient level
cvlist_t = list[tuple[int, int]]

def rational_to_contfrac(x: int, y: int) -> tuple[cflist_t, cvlist_t]:
    
    """
    Converts a rational x/y fraction into
    a list of partial coefficients [a0, ..., an], and
    a list of convergents at each coefficient level [(n0, d0), (n1, d1), ...]

    The algorithm of computing the convergents from left to right is available
    in Section 9.1 of https://r-knott.surrey.ac.uk/Fibonacci/cfINTRO.html#CFtofract

    Args:
        x (int): numerator of the given rational number
        y (int): denominator of the given rational number

    Returns:
        tuple[cflist_t, cvlist_t]: a tuple of coefficients and convergents at each
        coefficient level
    """

    a = x // y
    cflist, cvlist = [a], [(a, 1)]

    # pre-pre numerator and denominator of convergent
    ppn, ppd = 1, 0

    # pre numerator and denominator of convergent
    pn, pd = a, 1

    while a * y != x:
        x, y = y, x - a * y
        a = x // y
        cflist.append(a)
        cn, cd = a * pn + ppn, a * pd + ppd
        cvlist.append((cn, cd))
        ppn, ppd = pn, pd
        pn, pd = cn, cd

    return cflist, cvlist
    



def hack_rsa(e: int, N: int) -> tuple:
    
    '''
    Finds d knowing (e,n)
    applying the Wiener continued fraction attack
    '''
    
    _, convergents = rational_to_contfrac(e, N)
    
    for (k,d) in convergents:
        
        #check if d is actually the key
        if k != 0 and (e * d - 1) % k == 0:

            phi = (e * d - 1) // k
            b = N - phi + 1
            # check if the equation x^2 - b*x + n = 0
            # has integer roots
            delta = b * b - 4 * N
            if delta >= 0:
                t = int(gmpy2.iroot(delta, 2)[0])
                x_1 = ((b  - t) * inverse(2, N)) % N
                x_2 = ((b  + t) * inverse(2, N)) % N
                
                if t !=- 1 and (b + t) % 2 == 0:
                    return (d, x_1, x_2)
                