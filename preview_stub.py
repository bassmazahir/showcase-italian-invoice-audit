"""
Showcase: Italian Invoice Audit — Non-executable portfolio preview.
All rights reserved. Full implementation is stored in a private repository.
"""

from dataclasses import dataclass

@dataclass(frozen=True)
class ItalianInvoiceLine:
    numero_fattura: str
    id_codice_fornitore: str
    data_documento: str
    descrizione_riga: str
    quantita: float
    prezzo_unitario_eur: float

def normalize_italian_vat(raw_vat: str) -> str:
    """Example helper kept visible to show coding style."""
    cleaned = raw_vat.strip().upper().replace(" ", "")
    return cleaned if cleaned.startswith("IT") else f"IT{cleaned}"

def run_three_way_match(
    invoices: list[ItalianInvoiceLine],
    orders_table: str,
    receipts_table: str,
) -> None:
    """Core DuckDB SQL reconciliation logic omitted from public preview."""
    raise NotImplementedError(
        "Private module: full matching engine is kept in a private repository."
    )
