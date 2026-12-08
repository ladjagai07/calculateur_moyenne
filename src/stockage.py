"""Sauvegarde et chargement des matières au format JSON."""

from __future__ import annotations

import json
import logging
from dataclasses import asdict
from pathlib import Path

from .models import Matiere, Note

logger = logging.getLogger(__name__)

FICHIER_PAR_DEFAUT = Path(__file__).resolve().parent.parent / "data" / "notes.json"


def sauvegarder(matieres: list[Matiere], chemin: Path = FICHIER_PAR_DEFAUT) -> None:
    """Écrit les matières dans un fichier JSON."""
    chemin.parent.mkdir(parents=True, exist_ok=True)
    donnees = [asdict(m) for m in matieres]
    chemin.write_text(json.dumps(donnees, indent=2, ensure_ascii=False), encoding="utf-8")
    logger.info("%d matière(s) sauvegardée(s) dans %s", len(matieres), chemin)


def charger(chemin: Path = FICHIER_PAR_DEFAUT) -> list[Matiere]:
    """Lit les matières depuis un fichier JSON (liste vide si absent ou invalide)."""
    if not chemin.exists():
        logger.info("Fichier %s introuvable : démarrage à vide.", chemin)
        return []
    try:
        donnees = json.loads(chemin.read_text(encoding="utf-8"))
        return [
            Matiere(
                nom=d["nom"],
                coef=d["coef"],
                notes=[Note(n["valeur"], n["coef"]) for n in d["notes"]],
            )
            for d in donnees
        ]
    except (json.JSONDecodeError, KeyError, ValueError, TypeError):
        logger.exception("Fichier %s invalide : démarrage à vide.", chemin)
        return []
