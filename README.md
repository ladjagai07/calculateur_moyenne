# Calculateur de moyennes

Application de bureau (Tkinter) qui calcule la moyenne de chaque matière
(notes pondérées) et la moyenne générale (matières pondérées par leur coefficient).

## Installation

```bash
python -m venv venv
venv\Scripts\activate        # Windows  (Linux/Mac : source venv/bin/activate)
pip install -r requirements.txt
```

Tkinter est inclus avec Python (aucune dépendance supplémentaire pour l'application).

## Lancer l'application

```bash
python -m src.main
```

## Utilisation

1. Ajouter une matière (nom + coefficient).
2. La sélectionner, puis ajouter ses notes (note /20 + coefficient de la note).
3. Les moyennes se mettent à jour et les données sont sauvegardées dans `data/notes.json`.

## Tests et qualité

```bash
pytest          # tests unitaires
ruff check .    # analyse statique
black .         # formatage
```

## Organisation

| Dossier / fichier | Rôle |
|---|---|
| `src/models.py` | Classes `Note` et `Matiere` (validation) |
| `src/calcul.py` | Calcul des moyennes et mentions |
| `src/stockage.py` | Sauvegarde / chargement JSON |
| `src/interface.py` | Interface Tkinter |
| `src/main.py` | Point d'entrée |
| `tests/` | Tests pytest |
| `data/` | Données sauvegardées |

## Équipe

- Membre 1 : `calcul.py`, `models.py`, tests
- Membre 2 : `stockage.py`, `interface.py`, `main.py`
