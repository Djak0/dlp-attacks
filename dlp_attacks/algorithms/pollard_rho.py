from dlp_attacks.group_theory.modular_arithmetic import mod_inverse


def default_partition(X):
    """
    Partizione generica in tre sottoinsiemi.

    Usa hash(X) modulo 3.
    """

    return hash(X) % 3


def rho_step(G, g, h, q, state, partition):
    """
    Esegue un passo della sequenza di Pollard rho.

    Uno stato è:

        (X, a, b)

    con:

        X = g^a h^b.
    """

    X, a, b = state

    s = partition(X)

    if s == 0:
        # X <- X * g
        X_new = G.op(X, g)
        a_new = (a + 1) % q
        b_new = b

    elif s == 1:
        # X <- X * h
        X_new = G.op(X, h)
        a_new = a
        b_new = (b + 1) % q

    else:
        # X <- X^2
        X_new = G.op(X, X)
        a_new = (2 * a) % q
        b_new = (2 * b) % q

    return X_new, a_new, b_new


def pollard_rho_single(G, g, h, q, partition, a0, b0, max_steps=100000):
    """
    Una singola esecuzione di Pollard rho.

    Assumiamo:
        q = ord(g)
        q primo

    Se trova una collisione degenerata, restituisce None.
    """

    a0 = a0 % q
    b0 = b0 % q

    # X0 = g^a0 h^b0
    X0 = G.op(G.power(g, a0), G.power(h, b0))

    initial_state = (X0, a0, b0)

    tortoise = rho_step(G, g, h, q, initial_state, partition)

    hare = rho_step(G, g, h, q, initial_state, partition)
    hare = rho_step(G, g, h, q, hare, partition)

    for _ in range(1, max_steps + 1):

        X_t, a_t, b_t = tortoise
        X_h, a_h, b_h = hare

        if G.equal(X_t, X_h):
            r = (b_t - b_h) % q
            s = (a_h - a_t) % q

            if r == 0:
                return None

            inv_r = mod_inverse(r, q)
            x = (s * inv_r) % q

            if G.equal(G.power(g, x), h):
                return x

            return None

        tortoise = rho_step(G, g, h, q, tortoise, partition)

        hare = rho_step(G, g, h, q, hare, partition)
        hare = rho_step(G, g, h, q, hare, partition)

    return None


def pollard_rho(G, g, h, q, partition=None, max_steps=100000, max_attempts=20):
    """
    Pollard rho con tentativi multipli.

    Risolve:

        h = g^x

    assumendo q primo.
    """

    if not G.contains(g):
        raise ValueError("g non appartiene al gruppo.")

    if not G.contains(h):
        raise ValueError("h non appartiene al gruppo.")

    if q <= 1:
        raise ValueError("q deve essere maggiore di 1.")

    if partition is None:
        partition = default_partition

    for attempt in range(max_attempts):
        a0 = (attempt + 1) % q
        b0 = (2 * attempt + 1) % q

        x = pollard_rho_single(
            G=G,
            g=g,
            h=h,
            q=q,
            partition=partition,
            a0=a0,
            b0=b0,
            max_steps=max_steps,
        )

        if x is not None:
            return x

    return None