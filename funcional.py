"""Semana 3 — Reescrevendo com programação funcional."""

from collections import namedtuple

ALIQUOTA_PADRAO = 0.25
ALIQUOTAS = {
    "cesta_basica": 0.0,
    "reduzido": 0.10,
    "padrao": 0.25,
}

Item = namedtuple("Item", ["nome", "preco", "categoria", "quantidade"], defaults=[1])


def aliquota(categoria: str) -> float:
    """Retorna a alíquota da categoria ou lança ValueError se não existir."""
    if categoria not in ALIQUOTAS:
        raise ValueError(f"Categoria desconhecida: {categoria!r}")
    return ALIQUOTAS[categoria]


def imposto_item(item: Item) -> float:
    """Calcula o imposto do item: round(round(preco * aliquota, 2) * quantidade, 2)."""
    imposto_unitario = round(item.preco * aliquota(item.categoria), 2)
    return round(imposto_unitario * item.quantidade, 2)


def total_impostos(itens) -> float:
    """Soma os impostos de todos os itens usando map."""
    return round(sum(map(imposto_item, itens)), 2)


def total_compra(itens) -> float:
    """Retorna a soma de preço * quantidade + impostos."""
    subtotal = sum(item.preco * item.quantidade for item in itens)
    return round(subtotal + total_impostos(itens), 2)


def filtrar_por_categoria(itens, categoria: str) -> list[Item]:
    """Retorna uma nova lista apenas com os itens da categoria informada."""
    return list(filter(lambda item: item.categoria == categoria, itens))


def ordenar_por_preco(itens, decrescente: bool = False) -> list[Item]:
    """Retorna uma nova lista ordenada pelo preço unitário usando sorted e lambda."""
    return sorted(itens, key=lambda item: item.preco, reverse=decrescente)


def economia_total(itens) -> float:
    """Calcula quanto seria economizado em relação à alíquota padrão."""
    imposto_padrao = sum(
        round(round(item.preco * ALIQUOTA_PADRAO, 2) * item.quantidade, 2)
        for item in itens
    )
    return round(imposto_padrao - total_impostos(itens), 2)