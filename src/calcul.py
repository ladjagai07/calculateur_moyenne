"""Fonctions de calcul des moyennes (sans interface, faciles à tester)."""

from __future__ import annotations

import logging

from .models import Matiere, Note

logger = logging.getLogger(__name__)


def moyenne_matiere(notes: list[Note]) -> float | None:
    """Moyenne pondérée des notes d'une matière.

    Retourne None s'il n'y a aucune note (pas de moyenne calculable).
    """
    if not notes:
        logger.debug("Aucune note : moyenne impossible.")
        return None
    total_coefs = sum(n.coef for n in notes)
    return sum(n.valeur * n.coef for n in notes) / total_coefs


def moyenne_generale(matieres: list[Matiere]) -> float | None:
    """Moyenne générale pondérée par le coefficient de chaque matière.

    Les matières sans note sont ignorées. Retourne None si aucune matière
    n'a de moyenne.
    """
    somme = 0.0
    total_coefs = 0.0
    for matiere in matieres:
        moyenne = moyenne_matiere(matiere.notes)
        if moyenne is None:
            logger.warning("Matière '%s' ignorée (aucune note).", matiere.nom)
            continue
        somme += moyenne * matiere.coef
        total_coefs += matiere.coef
    if total_coefs == 0:
        return None
    return somme / total_coefs


def mention(moyenne: float | None) -> str:
    """Retourne la mention correspondant à une moyenne."""
    if moyenne is None:
        return "—"
    if moyenne >= 16:
        return "Très bien"
    if moyenne >= 14:
        return "Bien"
    if moyenne >= 12:
        return "Assez bien"
    if moyenne >= 10:
        return "Passable"
    return "Insuffisant"
