#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
remplir.py — Remplit un modèle juridique du dépôt et produit le document final.

Utilisation :
    python3 outils/remplir.py <modele.docx> <valeurs.json> <sortie.docx> [--strict]

Exemple :
    python3 outils/remplir.py \
        MODELES/01_Assemblees_generales/Proces_verbal_AGO__SARL.docx \
        mes_valeurs.json \
        PV_AGO_SOCIETE_EXEMPLE.docx

Le fichier de valeurs est un objet JSON associant chaque champ à sa valeur :
    {
      "RAISON_SOCIALE": "SOCIETE EXEMPLE - SARL",
      "MONTANT": "100.000,00 DHS",
      "DATE": "31 décembre 2024"
    }

Options :
    --strict   échoue si un champ du modèle n'a pas de valeur fournie.

Le script conserve la mise en forme du modèle et remplace les marqueurs
{{CHAMP}} y compris lorsqu'ils sont fragmentés entre plusieurs runs Word.
"""

import json
import os
import re
import sys

from docx import Document

RX_CHAMP = re.compile(r"\{\{\s*([A-Z_]+)\s*\}\}")


def _remplacer_paragraphe(paragraphe, valeurs, manquants):
    """Remplace les marqueurs d'un paragraphe en préservant la mise en forme."""
    texte = paragraphe.text
    if "{{" not in texte:
        return 0
    # texte reconstruit après substitution
    def sub(m):
        champ = m.group(1)
        if champ in valeurs:
            return str(valeurs[champ])
        manquants.add(champ)
        return m.group(0)

    nouveau = RX_CHAMP.sub(sub, texte)
    if nouveau == texte:
        return 0
    # réinjecter le texte dans le premier run, vider les autres (préserve le style)
    runs = paragraphe.runs
    if not runs:
        return 0
    runs[0].text = nouveau
    for r in runs[1:]:
        r.text = ""
    return 1


def _remplacer_conteneur(conteneur, valeurs, manquants):
    n = 0
    for p in conteneur.paragraphs:
        n += _remplacer_paragraphe(p, valeurs, manquants)
    for tableau in getattr(conteneur, "tables", []):
        for ligne in tableau.rows:
            for cellule in ligne.cells:
                n += _remplacer_conteneur(cellule, valeurs, manquants)
    return n


def remplir(modele, valeurs, sortie, strict=False):
    doc = Document(modele)
    manquants = set()
    n = _remplacer_conteneur(doc, valeurs, manquants)
    for section in doc.sections:
        n += _remplacer_conteneur(section.header, valeurs, manquants)
        n += _remplacer_conteneur(section.footer, valeurs, manquants)

    restants = set()
    for p in doc.paragraphs:
        restants |= set(RX_CHAMP.findall(p.text))
    for tableau in doc.tables:
        for ligne in tableau.rows:
            for cellule in ligne.cells:
                for p in cellule.paragraphs:
                    restants |= set(RX_CHAMP.findall(p.text))

    if strict and restants:
        raise SystemExit(
            "Champs non renseignés : " + ", ".join(sorted(restants))
        )

    doc.save(sortie)
    return n, sorted(restants), sorted(set(valeurs) - set(RX_CHAMP.findall(
        open(modele, "rb").read().decode("latin-1", "ignore"))))


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    strict = "--strict" in argv
    if len(args) < 3:
        print(__doc__)
        return 2
    modele, valeurs_json, sortie = args[0], args[1], args[2]
    with open(valeurs_json, encoding="utf-8") as fh:
        valeurs = json.load(fh)
    if not os.path.exists(modele):
        print("Modèle introuvable :", modele)
        return 1
    n, restants, _ = remplir(modele, valeurs, sortie, strict=strict)
    print(f"Modèle       : {modele}")
    print(f"Document     : {sortie}")
    print(f"Substitutions: {n} paragraphe(s)")
    if restants:
        print("ATTENTION — champs non renseignés :", ", ".join(restants))
    else:
        print("Tous les champs ont été renseignés.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
