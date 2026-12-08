"""Mise en forme des nombres à la française (espace pour les milliers, virgule décimale)."""


def nombre(valeur: float, decimales: int = 0) -> str:
    """Ex. nombre(1234567.8, 1) -> '1 234 567,8'."""
    texte = f"{valeur:,.{decimales}f}"
    return texte.replace(",", " ").replace(".", ",")
