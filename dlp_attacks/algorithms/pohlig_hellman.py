from dlp_attacks.group_theory.modular_arithmetic import factor_integer, crt
from dlp_attacks.algorithms.bsgs import bsgs


def pohlig_hellman(G, g, h, q, solver=bsgs):
    """
    Versione semplice di Pohlig-Hellman.

    Risolve:

        h = g^x

    nel gruppo G, dove:

        q = ord(g)

    IDEA:
        Se q = prodotto q_i, con q_i = p_i^e_i,
        allora calcoliamo x modulo ogni q_i e poi ricombiniamo
        con il teorema cinese del resto.

    INPUT:
        G      : gruppo astratto
        g      : base
        h      : target
        q      : ordine di g
        solver : algoritmo DLP usato nei sottogruppi.
                 Deve avere firma:

                     solver(G, g_sub, h_sub, q_sub)

                 Di default usa BSGS.

    OUTPUT:
        x tale che h = g^x, con 0 <= x < q,
        oppure None se qualche sottoproblema fallisce.

    Nota:
        Questa è la versione semplice:
        per ogni fattore primo-potenza q_i = p_i^e_i,
        risolve direttamente il DLP nel sottogruppo di ordine q_i.
    """

    if q <= 0:
        raise ValueError("q deve essere positivo.")

    if not G.contains(g):
        raise ValueError("g non appartiene al gruppo.")

    if not G.contains(h):
        raise ValueError("h non appartiene al gruppo.")

    factorization = factor_integer(q)

    congruences = []

    for prime, exponent in factorization:
        q_i = prime ** exponent

        # m_i = q / q_i
        m_i = q // q_i

        # g_i = g^(m_i)
        # h_i = h^(m_i)
        g_i = G.power(g, m_i)
        h_i = G.power(h, m_i)

        # Ora:
        #
        #   h_i = g_i^x
        #
        # e g_i ha ordine q_i.
        #
        # Quindi il DLP determina:
        #
        #   x mod q_i
        #
        x_i = solver(G, g_i, h_i, q_i)

        if x_i is None:
            return None

        congruences.append((x_i, q_i))

    x = crt(congruences)

    x = x % q

    if G.equal(G.power(g, x), h):
        return x

    return None

# URGENTE: MODIFICARE PER POTENZE PRIME