"""Estoque fictício da loja."""


def saldo(inicial, entradas, saidas):
    """Calcule o saldo de unidades.

    >>> saldo(10, 5, 3)
    12
    """
    return inicial + entradas - saidas
