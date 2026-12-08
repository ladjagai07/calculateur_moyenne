"""Modèles de données : Note et Matiere."""

from __future__ import annotations

from dataclasses import dataclass, field

NOTE_MIN = 0.0
NOTE_MAX = 20.0


@dataclass
class Note:
    """Une note sur 20, avec un coefficient interne à la matière."""

    valeur: float
    coef: float = 1.0

    def __post_init__(self) -> None:
        if not NOTE_MIN <= self.valeur <= NOTE_MAX:
            raise ValueError(f"La note doit être entre {NOTE_MIN} et {NOTE_MAX}.")
        if self.coef <= 0:
            raise ValueError("Le coefficient d'une note doit être positif.")


@dataclass
class Matiere:
    """Une matière : un nom, un coefficient et une liste de notes."""

    nom: str
    coef: float = 1.0
    notes: list[Note] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.nom = self.nom.strip()
        if not self.nom:
            raise ValueError("Le nom de la matière ne peut pas être vide.")
        if self.coef <= 0:
            raise ValueError("Le coefficient de la matière doit être positif.")

    def ajouter_note(self, valeur: float, coef: float = 1.0) -> Note:
        """Ajoute une note (validée) et la retourne."""
        note = Note(valeur, coef)
        self.notes.append(note)
        return note
