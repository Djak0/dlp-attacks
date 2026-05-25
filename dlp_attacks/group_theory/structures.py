class Element:
    """
    Elemento generico di un insieme finito.
    """

    def __init__(self, value):
        self.value = value

    def __eq__(self, other):
        return isinstance(other, Element) and self.value == other.value

    def __hash__(self):
        return hash(self.value)

    def __repr__(self):
        return repr(self.value)


class FiniteSet:
    """
    Insieme finito esplicito.
    """

    def __init__(self, elements, name=None):
        self.elements = list(elements)
        self.name = name
        self._element_set = set(self.elements)

    def contains(self, x):
        return x in self._element_set

    def cardinality(self):
        return len(self.elements)

    def __iter__(self):
        return iter(self.elements)

    def __repr__(self):
        if self.name is not None:
            return self.name
        return f"FiniteSet({self.elements})"


class Group:
    """
    Gruppo finito generico.

    Un gruppo è dato da:
        - un insieme finito;
        - un'operazione interna;
        - un elemento neutro;
        - una funzione inverso.
    """

    def __init__(self, finite_set, op, identity, inverse, name=None):
        self.S = finite_set
        self._op = op
        self._identity = identity
        self._inverse = inverse
        self.name = name

        if not self.S.contains(identity):
            raise ValueError("L'elemento neutro non appartiene all'insieme.")

    def contains(self, x):
        return self.S.contains(x)

    def op(self, a, b):
        if not self.contains(a):
            raise ValueError("Il primo elemento non appartiene al gruppo.")
        if not self.contains(b):
            raise ValueError("Il secondo elemento non appartiene al gruppo.")

        c = self._op(a, b)

        if not self.contains(c):
            raise ValueError("L'operazione non è interna all'insieme.")

        return c

    def identity(self):
        return self._identity

    def inverse(self, a):
        if not self.contains(a):
            raise ValueError("L'elemento non appartiene al gruppo.")

        b = self._inverse(a)

        if not self.contains(b):
            raise ValueError("L'inverso non appartiene all'insieme.")

        return b

    def order(self):
        return self.S.cardinality()

    def equal(self, a, b):
        return a == b

    def power(self, a, n):
        """
        Calcola a^n rispetto all'operazione astratta del gruppo.

        Se il gruppo è additivo, significa n*a.
        Se il gruppo è moltiplicativo, significa a^n.
        """

        if not self.contains(a):
            raise ValueError("L'elemento non appartiene al gruppo.")

        if n < 0:
            return self.power(self.inverse(a), -n)

        result = self.identity()
        base = a

        while n > 0:
            if n % 2 == 1:
                result = self.op(result, base)

            base = self.op(base, base)
            n = n // 2

        return result

    def __repr__(self):
        if self.name is not None:
            return self.name
        return f"Group({self.S})"