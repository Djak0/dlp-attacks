def egcd(a, b):
    """
    Algoritmo di Euclide esteso.

    Restituisce (d, x, y) tale che:

        d = gcd(a, b)
        ax + by = d
    """

    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1

    while r != 0:
        q = old_r // r

        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t

    return old_r, old_s, old_t


def mod_inverse(a, n):
    """
    Restituisce l'inverso di a modulo n.

    Richiede gcd(a, n) = 1.
    """

    a = a % n

    d, x, _ = egcd(a, n)

    if d != 1:
        raise ValueError("Elemento non invertibile modulo n.")

    return x % n


def factor_integer(n):
    """
    Fattorizzazione elementare per tentativi.

    INPUT:
        n : intero positivo

    OUTPUT:
        lista di coppie (p, e), dove:

            n = prodotto p^e

    Esempio:
        factor_integer(100) -> [(2, 2), (5, 2)]

    Nota:
        Questa funzione è didattica. Va bene per i nostri test.
        Non è pensata per interi crittograficamente grandi.
    """

    if n <= 0:
        raise ValueError("n deve essere positivo.")

    factors = []

    d = 2

    while d * d <= n:
        if n % d == 0:
            e = 0

            while n % d == 0:
                n //= d
                e += 1

            factors.append((d, e))

        if d == 2:
            d = 3
        else:
            d += 2

    if n > 1:
        factors.append((n, 1))

    return factors


def crt_pair(a1, n1, a2, n2):
    """
    Risolve il sistema:

        x = a1 mod n1
        x = a2 mod n2

    assumendo gcd(n1, n2) = 1.

    OUTPUT:
        (x, n1*n2), con 0 <= x < n1*n2.
    """

    d, _, _ = egcd(n1, n2)

    if d != 1:
        raise ValueError("I moduli non sono coprimi.")

    m1 = mod_inverse(n1, n2)
    m2 = mod_inverse(n2, n1)

    modulus = n1 * n2

    x = (a1 * n2 * m2 + a2 * n1 * m1) % modulus

    return x, modulus


def crt(congruences):
    """
    Teorema cinese del resto.

    INPUT:
        congruences : lista di coppie (a_i, n_i)

    Risolve:

        x = a_i mod n_i

    assumendo i moduli n_i a due a due coprimi.

    OUTPUT:
        x modulo prodotto dei moduli.
    """

    if len(congruences) == 0:
        raise ValueError("Lista di congruenze vuota.")

    x, modulus = congruences[0]

    x = x % modulus

    for a_i, n_i in congruences[1:]:
        x, modulus = crt_pair(x, modulus, a_i % n_i, n_i)

    return x