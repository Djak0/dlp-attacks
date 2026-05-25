from dlp_attacks.group_theory.structures import Element, FiniteSet, Group
from dlp_attacks.group_theory.modular_arithmetic import mod_inverse


def cyclic_additive_group(n):
    """
    Costruisce il gruppo additivo Z/nZ.
    Gli elementi sono Element(0), ..., Element(n-1).
    """

    elements = [Element(i) for i in range(n)]

    S = FiniteSet(elements, name=f"Z/{n}Z")

    def op(a, b):
        return Element((a.value + b.value) % n)

    def inv(a):
        return Element((-a.value) % n)

    identity = Element(0)

    return Group(S, op, identity, inv, name=f"Gruppo additivo Z/{n}Z")



def multiplicative_group_mod_prime(p):
    """
    Costruisce il gruppo moltiplicativo modulo p:

        (Z/pZ)^*

    Per ora assumiamo p primo.
    """

    elements = [Element(i) for i in range(1, p)]

    S = FiniteSet(elements, name=f"(Z/{p}Z)^*")

    def op(a, b):
        return Element((a.value * b.value) % p)

    def inv(a):
        return Element(mod_inverse(a.value, p))

    identity = Element(1)

    return Group(S, op, identity, inv, name=f"Gruppo moltiplicativo modulo {p}")



class ECPoint:
    """
    Punto di una curva ellittica su F_p.

    Un punto può essere:
        - un punto affine (x, y);
        - il punto all'infinito O.

    La curva non viene salvata dentro il punto, perché il gruppo a cui
    appartiene il punto è gestito dalla funzione elliptic_curve_group_mod_prime.
    """

    def __init__(self, x=None, y=None, infinity=False):
        self.x = x
        self.y = y
        self.infinity = infinity

    @staticmethod
    def infinity_point():
        return ECPoint(infinity=True)

    def __eq__(self, other):
        if not isinstance(other, ECPoint):
            return False

        if self.infinity and other.infinity:
            return True

        if self.infinity != other.infinity:
            return False

        return self.x == other.x and self.y == other.y

    def __hash__(self):
        if self.infinity:
            return hash(("ECPoint", "infinity"))

        return hash(("ECPoint", self.x, self.y))

    def __repr__(self):
        if self.infinity:
            return "O"

        return f"({self.x}, {self.y})"


def elliptic_curve_group_mod_prime(p, a, b):
    """
    Costruisce il gruppo dei punti della curva ellittica:

        E: y^2 = x^3 + ax + b mod p

    su F_p, senza usare le strutture integrate di Sage.

    INPUT:
        p : primo
        a : coefficiente a della curva
        b : coefficiente b della curva

    OUTPUT:
        Group dei punti di E(F_p)

    Nota:
        Questo costruttore enumera tutti i punti, quindi è adatto solo
        per curve piccole usate nei test.
    """

    discriminant = (4 * a**3 + 27 * b**2) % p

    if discriminant == 0:
        raise ValueError("La curva è singolare: discriminante nullo modulo p.")

    points = []

    # Punto all'infinito
    O = ECPoint.infinity_point()
    points.append(O)

    # Punti affini
    for x in range(p):
        rhs = (x**3 + a * x + b) % p

        for y in range(p):
            if (y * y) % p == rhs:
                points.append(ECPoint(x, y))

    S = FiniteSet(points, name=f"E(F_{p})")

    def point_inverse(P):
        if P.infinity:
            return O

        return ECPoint(P.x, (-P.y) % p)

    def point_add(P, Q):
        """
        Somma di punti sulla curva ellittica.

        Usa le formule affini classiche.
        """

        if P.infinity:
            return Q

        if Q.infinity:
            return P

        # Caso P + (-P) = O
        if P.x == Q.x and (P.y + Q.y) % p == 0:
            return O

        # Caso P != Q
        if P != Q:
            numerator = (Q.y - P.y) % p
            denominator = (Q.x - P.x) % p
            lam = (numerator * mod_inverse(denominator, p)) % p

        # Caso P = Q
        else:
            # Se y = 0, la tangente è verticale e 2P = O
            if P.y % p == 0:
                return O

            numerator = (3 * P.x * P.x + a) % p
            denominator = (2 * P.y) % p
            lam = (numerator * mod_inverse(denominator, p)) % p

        x_r = (lam * lam - P.x - Q.x) % p
        y_r = (lam * (P.x - x_r) - P.y) % p

        return ECPoint(x_r, y_r)

    return Group(
        finite_set=S,
        op=point_add,
        identity=O,
        inverse=point_inverse,
        name=f"Gruppo E(F_{p}): y^2 = x^3 + {a}x + {b}"
    )