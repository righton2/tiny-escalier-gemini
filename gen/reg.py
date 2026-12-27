"""Registre des chapitres : réf -> (titre, fonction(n)->pages, tardif). Un chapitre « tardif » est reconstruit après
la 1re passe (il dépend de la pagination : sommaire, chapitre 7)."""
from collections import OrderedDict
CH = OrderedDict()
def chap(ref, titre, late=False):
    def d(f): CH[ref] = (titre, f, late); return f
    return d
def stub(ref, titre): CH[ref] = (titre, None, False)

# Les 4 documents (v15) : lettre -> (nom, chapitres dans l'ordre).
# Chaque chapitre/vue/tableau/fiche a son propre code unique « Doc:Chapitre » (ex. A:3.2, B:4.1, C:1.4, D:2.1).
LIMINAIRES = ("0c", "0s", "0l")
VOLS = OrderedDict([
    ("A", ("Plans et légendes", "0c,0s,0l,A:1.1,A:1.2,A:1.3,A:1.4,A:1.5,A:1.6,A:1.7,A:2.1,A:2.2,A:2.3,A:2.4,A:3.1,A:3.2,A:3.3,A:3.4,A:4.1,A:4.2,A:4.3,A:4.4,A:4.5")),
    ("B", ("Débit et achats", "0c,0s,0l,B:1.1,B:2.1,B:2.2,B:2.3,B:2.4,B:2.5,B:3.1,B:3.2,B:4.1,B:4.2,B:4.3,B:4.4,B:4.5,B:4.6")),
    ("C", ("Fabrication et pose", "0c,0s,0l,C:1.1,C:1.2,C:1.3,C:1.4,C:1.5,C:1.6,C:2.1,C:2.2,C:2.3,C:3.1,C:3.2,C:3.3,C:3.4,C:3.5")),
    ("D", ("Suivi", "0c,0s,0l,D:1.1,D:1.2,D:2.1")),
])

CHAP_TITRES = {
    "A": {"1": "L'ouvrage", "2": "Support (ossature et nez oblique)", "3": "Éléments et aménagement", "4": "Plan de travail et cuisine"},
    "B": {"1": "Nomenclature des éléments", "2": "Débit, achats et outillage", "3": "Calepinage", "4": "Plans d'atelier (pièces complexes)"},
    "C": {"1": "Plans de fixation et coupes", "2": "Tableaux de fixation", "3": "Mise en œuvre (guide pas à pas)"},
    "D": {"1": "Suivi du meuble cuisine", "2": "Points de vigilance"},
}
