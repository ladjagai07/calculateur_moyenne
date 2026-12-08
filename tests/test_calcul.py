"""Tests unitaires : cas nominal, bornes, cas vide, erreurs attendues."""

import pytest

from src.calcul import mention, moyenne_generale, moyenne_matiere
from src.models import Matiere, Note
from src.stockage import charger, sauvegarder


# ---- moyenne_matiere ----
def test_moyenne_nominale():
    assert moyenne_matiere([Note(10), Note(14)]) == 12


def test_moyenne_ponderee():
    assert moyenne_matiere([Note(10, 1), Note(16, 2)]) == pytest.approx(14)


def test_bornes():
    assert moyenne_matiere([Note(0), Note(0)]) == 0
    assert moyenne_matiere([Note(20), Note(20)]) == 20


def test_cas_vide():
    assert moyenne_matiere([]) is None


# ---- erreurs attendues ----
@pytest.mark.parametrize("valeur", [-1, 20.5, 25])
def test_note_hors_bornes(valeur):
    with pytest.raises(ValueError):
        Note(valeur)


def test_coef_note_invalide():
    with pytest.raises(ValueError):
        Note(10, 0)


def test_matiere_nom_vide():
    with pytest.raises(ValueError):
        Matiere("   ")


def test_matiere_coef_invalide():
    with pytest.raises(ValueError):
        Matiere("Maths", coef=-2)


# ---- moyenne_generale ----
def test_moyenne_generale_ponderee():
    maths = Matiere("Maths", 3, [Note(12)])
    sport = Matiere("Sport", 1, [Note(16)])
    assert moyenne_generale([maths, sport]) == pytest.approx(13)


def test_moyenne_generale_ignore_matiere_sans_note():
    maths = Matiere("Maths", 3, [Note(12)])
    assert moyenne_generale([maths, Matiere("Art", 2)]) == 12


def test_moyenne_generale_vide():
    assert moyenne_generale([]) is None


# ---- mention ----
@pytest.mark.parametrize(
    "moyenne, attendu",
    [
        (None, "—"),
        (9.99, "Insuffisant"),
        (10, "Passable"),
        (12, "Assez bien"),
        (14, "Bien"),
        (16, "Très bien"),
    ],
)
def test_mention(moyenne, attendu):
    assert mention(moyenne) == attendu


# ---- stockage ----
def test_sauvegarde_puis_chargement(tmp_path):
    fichier = tmp_path / "notes.json"
    original = [Matiere("Maths", 3, [Note(12, 2), Note(15)])]
    sauvegarder(original, fichier)
    assert charger(fichier) == original


def test_chargement_fichier_absent(tmp_path):
    assert charger(tmp_path / "absent.json") == []


def test_chargement_fichier_corrompu(tmp_path):
    fichier = tmp_path / "notes.json"
    fichier.write_text("{pas du json", encoding="utf-8")
    assert charger(fichier) == []
