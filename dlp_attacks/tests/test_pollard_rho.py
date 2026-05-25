from dlp_attacks.group_theory.structures import Element
from dlp_attacks.group_theory.groups import (
    cyclic_additive_group,
    multiplicative_group_mod_prime,
    elliptic_curve_group_mod_prime,
    ECPoint,
)
from dlp_attacks.algorithms.pollard_rho import pollard_rho


def value_partition(X):
    """
    Partizione didattica basata su X.value.
    """

    return X.value % 3


def ec_partition(P):
    """
    Partizione didattica per punti di curva ellittica.

    Se P è il punto all'infinito, restituisce 0.
    Altrimenti usa la coordinata x modulo 3.
    """

    if P.infinity:
        return 0

    return P.x % 3


print("=== Test 1: Pollard rho su gruppo additivo Z/101Z ===")

G = cyclic_additive_group(101)

g = Element(1)
q = 101

x_secret = 37
h = G.power(g, x_secret)

x_found = pollard_rho(
    G=G,
    g=g,
    h=h,
    q=q,
    partition=value_partition,
    max_steps=10000,
    max_attempts=20,
)

print("Gruppo:", G)
print("g =", g)
print("h =", h)
print("q =", q)
print("x segreto =", x_secret)
print("x trovato =", x_found)

if x_found is not None:
    print("Verifica:", G.equal(G.power(g, x_found), h))
else:
    print("Pollard rho fallito.")


print()
print("=== Test 2: Pollard rho su sottogruppo moltiplicativo modulo 23 ===")

G = multiplicative_group_mod_prime(23)

g = Element(2)
q = 11

x_secret = 7
h = G.power(g, x_secret)

x_found = pollard_rho(
    G=G,
    g=g,
    h=h,
    q=q,
    partition=value_partition,
    max_steps=10000,
    max_attempts=20,
)

print("Gruppo:", G)
print("g =", g)
print("h =", h)
print("q =", q)
print("x segreto =", x_secret)
print("x trovato =", x_found)

if x_found is not None:
    print("Verifica:", G.equal(G.power(g, x_found), h))
else:
    print("Pollard rho fallito.")


print()
print("=== Test 3: Pollard rho usando partizione hash ===")

G = cyclic_additive_group(101)

g = Element(1)
q = 101

x_secret = 58
h = G.power(g, x_secret)

x_found = pollard_rho(
    G=G,
    g=g,
    h=h,
    q=q,
    partition=None,
    max_steps=10000,
    max_attempts=20,
)

print("Gruppo:", G)
print("g =", g)
print("h =", h)
print("q =", q)
print("x segreto =", x_secret)
print("x trovato =", x_found)

if x_found is not None:
    print("Verifica:", G.equal(G.power(g, x_found), h))
else:
    print("Pollard rho fallito.")


print()
print("=== Test 4: Pollard rho su curva ellittica E(F_17) ===")

# Curva: y^2 = x^3 + 2x + 2 mod 17
E = elliptic_curve_group_mod_prime(17, 2, 2)

P = ECPoint(5, 1)
q = 19

x_secret = 7
Q = E.power(P, x_secret)

x_found = pollard_rho(
    G=E,
    g=P,
    h=Q,
    q=q,
    partition=ec_partition,
    max_steps=10000,
    max_attempts=20,
)

print("Gruppo:", E)
print("P =", P)
print("Q =", Q)
print("q =", q)
print("x segreto =", x_secret)
print("x trovato =", x_found)

if x_found is not None:
    print("Verifica:", E.equal(E.power(P, x_found), Q))
else:
    print("Pollard rho fallito.")



'''
USO: python -m dlp_attacks.tests.test_pollard_rho
'''