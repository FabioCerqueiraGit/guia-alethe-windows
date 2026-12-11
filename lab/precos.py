"""Preços fictícios representados em centavos inteiros."""


def subtotal(preco_unitario, quantidade):
    """Some o valor das unidades.

    >>> subtotal(250, 3)
    750
    """
    return preco_unitario * quantidade
