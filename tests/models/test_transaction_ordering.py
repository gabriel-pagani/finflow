"""Ordem padrão das transações."""
from datetime import date

from app.models import Method, Transaction


def test_na_mesma_fatura_a_compra_mais_recente_vem_primeiro(make_transaction, card):
    # Ambas vencem em 2026-09-14; a mais antiga é cadastrada depois.
    recente = make_transaction(method=Method.CREDIT, card=card, occurred_at=date(2026, 9, 3))
    recente.save()
    antiga = make_transaction(method=Method.CREDIT, card=card, occurred_at=date(2026, 8, 10))
    antiga.save()
    assert list(Transaction.objects.all()) == [recente, antiga]
