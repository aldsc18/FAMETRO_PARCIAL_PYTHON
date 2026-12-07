"""Semana 3 e 4 — Programação funcional, ordem superior e relatório."""

from collections import namedtuple
from functools import reduce

ALIQUOTA_PADRAO = 0.25
ALIQUOTAS = {
    "cesta_basica": 0.0,
    "reduzido": 0.10,
    "padrao": 0.25,
}

Item = namedtuple("Item", ["nome", "preco", "categoria", "quantidade"], defaults=[1])


# ---------- Semana 3 ----------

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


# ---------- Semana 4 ----------

def criar_calculadora(aliquota_padrao: float):
    """Retorna uma função calcular(item) usando outra alíquota padrão."""
    if isinstance(aliquota_padrao, bool) or aliquota_padrao < 0:
        raise ValueError("A alíquota padrão não pode ser negativa.")

    taxas = {
        "cesta_basica": 0.0,
        "reduzido": aliquota_padrao * 0.40,
        "padrao": aliquota_padrao,
    }

    def calcular(item: Item) -> float:
        if item.categoria not in taxas:
            raise ValueError(f"Categoria desconhecida: {item.categoria!r}")
        imposto_unitario = round(item.preco * taxas[item.categoria], 2)
        return round(imposto_unitario * item.quantidade, 2)

    return calcular


def compor(*funcoes):
    """Compõe funções da direita para a esquerda: compor(f, g)(x) == f(g(x))."""
    if not funcoes:
        return lambda x: x
    return lambda x: reduce(lambda acc, fn: fn(acc), reversed(funcoes), x)


def _valor_final_item(item: Item) -> float:
    """Valor final de um item (preço * quantidade + imposto)."""
    return round(item.preco * item.quantidade + imposto_item(item), 2)


def gerar_relatorio(itens) -> dict:
    """Gera o resumo por categoria e os totais da compra."""
    por_categoria = {
        categoria: round(
            sum(map(_valor_final_item, filtrar_por_categoria(itens, categoria))),
            2,
        )
        for categoria in ALIQUOTAS
    }
    return {
        "por_categoria": por_categoria,
        "total_impostos": total_impostos(itens),
        "total": total_compra(itens),
        "economia": economia_total(itens),
    }