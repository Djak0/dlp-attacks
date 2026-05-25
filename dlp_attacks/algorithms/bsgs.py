from math import isqrt


def ceil_sqrt(n):
    """
    Restituisce ceil(sqrt(n)) usando aritmetica intera.
    """

    r = isqrt(n)

    if r * r == n:
        return r

    return r + 1


def bsgs(G, g, h, q):
    """
    Baby-step Giant-step generico.

    Risolve:

        h = g^x

    nel gruppo astratto G, dove q = ord(g).

    INPUT:
        G : gruppo astratto
        g : elemento base
        h : elemento target
        q : ordine di g

    OUTPUT:
        x tale che h = g^x, con 0 <= x < q,
        oppure None se non esiste.
    """

    if q is None:
        raise ValueError("Devi passare esplicitamente l'ordine q di g.")

    if q <= 0:
        raise ValueError("L'ordine q deve essere un intero positivo.")

    if not G.contains(g):
        raise ValueError("g non appartiene al gruppo.")

    if not G.contains(h):
        raise ValueError("h non appartiene al gruppo.")

    m = ceil_sqrt(q)

    baby_steps = {}

    baby = G.identity()

    for j in range(m):
        if baby not in baby_steps:
            baby_steps[baby] = j

        baby = G.op(baby, g)

    g_m = G.power(g, m)
    factor = G.inverse(g_m)

    giant = h

    for i in range(m):
        if giant in baby_steps:
            j = baby_steps[giant]
            x = (i * m + j) % q

            if G.equal(G.power(g, x), h):
                return x

        giant = G.op(giant, factor)

    return None