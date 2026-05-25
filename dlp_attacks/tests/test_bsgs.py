from dlp_attacks.group_theory.structures import Element
from dlp_attacks.group_theory.groups import (
    cyclic_additive_group,
    multiplicative_group_mod_prime,
    elliptic_curve_group_mod_prime,
    ECPoint,
)
from dlp_attacks.algorithms.bsgs import bsgs


print("=== Test 1: BSGS su gruppo additivo Z/101Z ===")

G = cyclic_additive_group(101)

g = Element(1)
q = 101

x_secret = 37
h = G.power(g, x_secret)

x_found = bsgs(G, g, h, q)

print("Gruppo:", G)
print("g =", g)
print("h =", h)
print("q =", q)
print("x segreto =", x_secret)
print("x trovato =", x_found)
print("Verifica:", G.equal(G.power(g, x_found), h))


print()
print("=== Test 2: BSGS su gruppo moltiplicativo modulo 101 ===")

G = multiplicative_group_mod_prime(101)

g = Element(2)
q = 100

x_secret = 37
h = G.power(g, x_secret)

x_found = bsgs(G, g, h, q)

print("Gruppo:", G)
print("g =", g)
print("h =", h)
print("q =", q)
print("x segreto =", x_secret)
print("x trovato =", x_found)
print("Verifica:", G.equal(G.power(g, x_found), h))


print()
print("=== Test 3: BSGS su sottogruppo moltiplicativo modulo 23 ===")

G = multiplicative_group_mod_prime(23)

g = Element(2)
q = 11

x_secret = 7
h = G.power(g, x_secret)

x_found = bsgs(G, g, h, q)

print("Gruppo:", G)
print("g =", g)
print("h =", h)
print("q =", q)
print("x segreto =", x_secret)
print("x trovato =", x_found)
print("Verifica:", G.equal(G.power(g, x_found), h))


print()
print("=== Test 4: BSGS su curva ellittica E(F_17) ===")

# Curva: y^2 = x^3 + 2x + 2 mod 17
E = elliptic_curve_group_mod_prime(17, 2, 2)

P = ECPoint(5, 1)
q = 19

x_secret = 7
Q = E.power(P, x_secret)

x_found = bsgs(E, P, Q, q)

print("Gruppo:", E)
print("P =", P)
print("Q =", Q)
print("q =", q)
print("x segreto =", x_secret)
print("x trovato =", x_found)

if x_found is not None:
    print("Verifica:", E.equal(E.power(P, x_found), Q))
else:
    print("BSGS fallito.")



'''
USO: python -m dlp_attacks.tests.test_bsgs.py
'''