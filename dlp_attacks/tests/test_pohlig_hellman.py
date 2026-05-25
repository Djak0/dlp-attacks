from dlp_attacks.group_theory.structures import Element
from dlp_attacks.group_theory.groups import (
    cyclic_additive_group,
    multiplicative_group_mod_prime,
    elliptic_curve_group_mod_prime,
    ECPoint,
)
from dlp_attacks.algorithms.bsgs import bsgs
from dlp_attacks.algorithms.pohlig_hellman import pohlig_hellman


print("=== Test 1: Pohlig-Hellman su gruppo additivo Z/100Z ===")

G = cyclic_additive_group(100)

g = Element(1)
q = 100

x_secret = 37
h = G.power(g, x_secret)

x_found = pohlig_hellman(G, g, h, q, solver=bsgs)

print("Gruppo:", G)
print("g =", g)
print("h =", h)
print("q =", q)
print("x segreto =", x_secret)
print("x trovato =", x_found)

if x_found is not None:
    print("Verifica:", G.equal(G.power(g, x_found), h))
else:
    print("Pohlig-Hellman fallito.")


print()
print("=== Test 2: Pohlig-Hellman su gruppo moltiplicativo modulo 101 ===")

G = multiplicative_group_mod_prime(101)

# In (Z/101Z)^*, 2 ha ordine 100.
g = Element(2)
q = 100

x_secret = 37
h = G.power(g, x_secret)

x_found = pohlig_hellman(G, g, h, q, solver=bsgs)

print("Gruppo:", G)
print("g =", g)
print("h =", h)
print("q =", q)
print("x segreto =", x_secret)
print("x trovato =", x_found)

if x_found is not None:
    print("Verifica:", G.equal(G.power(g, x_found), h))
else:
    print("Pohlig-Hellman fallito.")


print()
print("=== Test 3: Pohlig-Hellman su curva ellittica E(F_17) ===")

# Curva: y^2 = x^3 + 2x + 2 mod 17
# Questa curva ha 19 punti.
# P = (5, 1) ha ordine 19.
E = elliptic_curve_group_mod_prime(17, 2, 2)

P = ECPoint(5, 1)
q = 19

x_secret = 7
Q = E.power(P, x_secret)

x_found = pohlig_hellman(E, P, Q, q, solver=bsgs)

print("Gruppo:", E)
print("P =", P)
print("Q =", Q)
print("q =", q)
print("x segreto =", x_secret)
print("x trovato =", x_found)

if x_found is not None:
    print("Verifica:", E.equal(E.power(P, x_found), Q))
else:
    print("Pohlig-Hellman fallito.")



'''
USO: python -m dlp_attacks.tests.test_pohlig_hellman.py
'''