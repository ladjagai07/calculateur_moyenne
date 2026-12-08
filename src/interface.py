"""Interface graphique Tkinter du calculateur de moyennes."""

from __future__ import annotations

import logging
import tkinter as tk
from tkinter import messagebox, ttk

from . import stockage
from .calcul import mention, moyenne_generale, moyenne_matiere
from .models import Matiere


logger = logging.getLogger(__name__)


def _format(moyenne: float | None) -> str:
    return "—" if moyenne is None else f"{moyenne:.2f} / 20"


def _lire_nombre(texte: str, defaut: float | None = None) -> float:
    """Convertit un texte en nombre (accepte la virgule)."""
    texte = texte.strip().replace(",", ".")
    if not texte and defaut is not None:
        return defaut
    return float(texte)


class Application(tk.Tk):
    """Fenêtre principale."""

    def __init__(self) -> None:
        super().__init__()
        self.title("Calculateur de moyennes")
        self.geometry("820x520")
        self.minsize(720, 460)
        self.matieres: list[Matiere] = stockage.charger()
        self._construire()
        self._rafraichir()

    # ---------- construction de l'interface ----------
    def _construire(self) -> None:
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        # --- colonne gauche : matières ---
        gauche = ttk.LabelFrame(self, text="Matières", padding=8)
        gauche.grid(row=0, column=0, sticky="nsew", padx=8, pady=8)
        gauche.rowconfigure(0, weight=1)
        gauche.columnconfigure(0, weight=1)

        self.arbre_matieres = ttk.Treeview(
            gauche, columns=("coef", "moyenne"), show="tree headings", height=10
        )
        self.arbre_matieres.heading("#0", text="Matière")
        self.arbre_matieres.heading("coef", text="Coef.")
        self.arbre_matieres.heading("moyenne", text="Moyenne")
        self.arbre_matieres.column("#0", width=150)
        self.arbre_matieres.column("coef", width=50, anchor="center")
        self.arbre_matieres.column("moyenne", width=90, anchor="center")
        self.arbre_matieres.grid(row=0, column=0, columnspan=4, sticky="nsew")
        self.arbre_matieres.bind("<<TreeviewSelect>>", lambda _e: self._afficher_notes())

        ttk.Label(gauche, text="Nom").grid(row=1, column=0, sticky="w", pady=(8, 0))
        ttk.Label(gauche, text="Coef.").grid(row=1, column=1, sticky="w", pady=(8, 0))
        self.var_nom = tk.StringVar()
        self.var_coef_matiere = tk.StringVar(value="1")
        ttk.Entry(gauche, textvariable=self.var_nom).grid(row=2, column=0, sticky="ew")
        ttk.Entry(gauche, textvariable=self.var_coef_matiere, width=6).grid(row=2, column=1, padx=4)
        ttk.Button(gauche, text="Ajouter", command=self.ajouter_matiere).grid(row=2, column=2)
        ttk.Button(gauche, text="Supprimer", command=self.supprimer_matiere).grid(
            row=2, column=3, padx=(4, 0)
        )

        # --- colonne droite : notes ---
        droite = ttk.LabelFrame(self, text="Notes de la matière sélectionnée", padding=8)
        droite.grid(row=0, column=1, sticky="nsew", padx=8, pady=8)
        droite.rowconfigure(0, weight=1)
        droite.columnconfigure(0, weight=1)

        self.arbre_notes = ttk.Treeview(
            droite, columns=("valeur", "coef"), show="headings", height=10
        )
        self.arbre_notes.heading("valeur", text="Note /20")
        self.arbre_notes.heading("coef", text="Coef.")
        self.arbre_notes.column("valeur", anchor="center")
        self.arbre_notes.column("coef", anchor="center")
        self.arbre_notes.grid(row=0, column=0, columnspan=4, sticky="nsew")

        ttk.Label(droite, text="Note").grid(row=1, column=0, sticky="w", pady=(8, 0))
        ttk.Label(droite, text="Coef.").grid(row=1, column=1, sticky="w", pady=(8, 0))
        self.var_note = tk.StringVar()
        self.var_coef_note = tk.StringVar(value="1")
        ttk.Entry(droite, textvariable=self.var_note, width=8).grid(row=2, column=0, sticky="w")
        ttk.Entry(droite, textvariable=self.var_coef_note, width=6).grid(
            row=2, column=1, padx=4, sticky="w"
        )
        ttk.Button(droite, text="Ajouter", command=self.ajouter_note).grid(row=2, column=2)
        ttk.Button(droite, text="Supprimer", command=self.supprimer_note).grid(
            row=2, column=3, padx=(4, 0)
        )

        # --- bas : moyenne générale ---
        bas = ttk.Frame(self, padding=8)
        bas.grid(row=1, column=0, columnspan=2, sticky="ew")
        self.label_general = ttk.Label(bas, text="", font=("Segoe UI", 14, "bold"))
        self.label_general.pack(side="left")

    # ---------- logique ----------
    def _matiere_selectionnee(self) -> Matiere | None:
        selection = self.arbre_matieres.selection()
        if not selection:
            return None
        return self.matieres[int(selection[0])]

    def _erreur(self, message: str) -> None:
        logger.warning("Saisie refusée : %s", message)
        messagebox.showerror("Erreur de saisie", message, parent=self)

    def _sauver(self) -> None:
        stockage.sauvegarder(self.matieres)

    def ajouter_matiere(self) -> None:
        try:
            matiere = Matiere(self.var_nom.get(), _lire_nombre(self.var_coef_matiere.get(), 1.0))
        except ValueError as erreur:
            self._erreur(str(erreur) if "matière" in str(erreur) else "Coefficient invalide.")
            return
        self.matieres.append(matiere)
        self.var_nom.set("")
        self.var_coef_matiere.set("1")
        self._sauver()
        self._rafraichir(selection=len(self.matieres) - 1)

    def supprimer_matiere(self) -> None:
        matiere = self._matiere_selectionnee()
        if matiere is None:
            self._erreur("Sélectionnez d'abord une matière.")
            return
        if messagebox.askyesno("Confirmer", f"Supprimer « {matiere.nom} » ?", parent=self):
            self.matieres.remove(matiere)
            self._sauver()
            self._rafraichir()

    def ajouter_note(self) -> None:
        matiere = self._matiere_selectionnee()
        if matiere is None:
            self._erreur("Sélectionnez d'abord une matière.")
            return
        try:
            matiere.ajouter_note(
                _lire_nombre(self.var_note.get()), _lire_nombre(self.var_coef_note.get(), 1.0)
            )
        except ValueError as erreur:
            self._erreur(str(erreur) if "doit" in str(erreur) else "Entrez des nombres valides.")
            return
        self.var_note.set("")
        self.var_coef_note.set("1")
        self._sauver()
        self._rafraichir(selection=self.matieres.index(matiere))

    def supprimer_note(self) -> None:
        matiere = self._matiere_selectionnee()
        selection = self.arbre_notes.selection()
        if matiere is None or not selection:
            self._erreur("Sélectionnez une matière puis une note.")
            return
        del matiere.notes[int(selection[0])]
        self._sauver()
        self._rafraichir(selection=self.matieres.index(matiere))

    # ---------- affichage ----------
    def _rafraichir(self, selection: int | None = None) -> None:
        self.arbre_matieres.delete(*self.arbre_matieres.get_children())
        for i, m in enumerate(self.matieres):
            self.arbre_matieres.insert(
                "",
                "end",
                iid=str(i),
                text=m.nom,
                values=(f"{m.coef:g}", _format(moyenne_matiere(m.notes))),
            )
        if selection is not None:
            self.arbre_matieres.selection_set(str(selection))
        self._afficher_notes()
        general = moyenne_generale(self.matieres)
        self.label_general.config(
            text=f"Moyenne générale : {_format(general)}   ({mention(general)})"
        )

    def _afficher_notes(self) -> None:
        self.arbre_notes.delete(*self.arbre_notes.get_children())
        matiere = self._matiere_selectionnee()
        if matiere is None:
            return
        for i, n in enumerate(matiere.notes):
            self.arbre_notes.insert("", "end", iid=str(i), values=(f"{n.valeur:g}", f"{n.coef:g}"))
