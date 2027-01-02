"""Ensembles du tableau des éléments (4.5), poids estimé (1.1) et dimensions réelles des pièces (lot D).
Aucune cote ici : tout vient de model/model.py. Seules les densités sont des hypothèses (DENSITES)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "model"))
import model as M

# ---- pièces particulières ------------------------------------------------------------------------------
ZONES_J6 = ("J5", "J7", "J8", "J9")           # boîtes de contrôle : zones de la joue unique J5+J6
ZONES_J12S = ("J12s1", "J12s3")               # boîtes de contrôle : zones de la joue sud J12s (M1+M2+M3)
ZONES_J14N = ("J14n1", "J14n2", "J14n3")      # boîtes de contrôle : zones de la joue nord J14n (M1..M4 + N4)
ZONES = ZONES_J6 + ZONES_J12S + ZONES_J14N
JOUE = ("J6",) + ZONES_J6
STEPPED = {
    "J6": JOUE,
    "J12s": ("J12s",) + ZONES_J12S,
    "J14n": ("J14n",) + ZONES_J14N,
}
REELLES = {"TQ1": (393, 40, 40), "PL1": (260, 40, 3), "PL2": (260, 40, 3)}      # dimensions réelles (TQ1 = cornière 40×40×3)

def joue_emprise(k="J6"):
    bx = [M.PIECES[j].box for j in STEPPED[k]]
    return tuple(sorted((max(b[1] for b in bx) - min(b[0] for b in bx),
                         max(b[3] for b in bx) - min(b[2] for b in bx),
                         max(b[5] for b in bx) - min(b[4] for b in bx)), reverse=True))

def dims3(k):
    if k in REELLES: return list(REELLES[k])
    if k in STEPPED: return list(joue_emprise(k))
    b = M.PIECES[k].box; return sorted((b[1] - b[0], b[3] - b[2], b[5] - b[4]), reverse=True)

# ---- ensembles du tableau des éléments (maquette lot D) -----------------------------------------------------
TIROIRS = {k: (mat, desc, d) for k, mat, desc, d in M.tiroirs()}          # pièces de caisse, indicatives
ENSEMBLES = [
    ("Marches", "marches, contremarches et joues",
     [f"M{i}" for i in range(1, 9)] + [f"CM{i}" for i in range(1, 5)] + ["J12s", "J14n", "J6"]),
    ("Penderie", "plancher, fond pare-vapeur, porte et traverse", ["PS", "PSb", "FPb", "FPh", "PP", "Tv3"]),
    ("Niches", "niche N4 et cloison CM6", ["E2", "CM6"]),
    ("Tiroirs", "façades, traverses et caisses", ["T1", "T2", "T3", "Tv1", "Tv2", "CT1", "CT2", "CT3"] + list(TIROIRS)),
    ("C7-C8", "caissons autoporteurs", ["CL2", "J10b", "J10", "J10h", "CM7", "CM8", "E3", "E4", "E5"]),
    ("Renforts et fixations", "lisses, tasseaux, taquets et platines",
     ["L1", "L2", "L3", "L4", "L5", "LM", "Tm6"] + [k for k, p in M.PIECES.items() if p.grp == "Ta" and k != "Ta14"] + ["FM1", "FM2", "FM3", "TQ1", "PL1", "PL2"]),
    ("Plan de travail", "plan, appuis, façade/meuble évier et frigo", ["PT", "PTa", "L7", "Tv4", "Tv5", "Tv6", "AP1", "AP2", "AP3", "AP4", "PEv", "BTv", "FAP2", "JEv", "FTk", "PlEv", "Plth", "Ta14", "FRIGO"]),
]
ENS_DE = {}
for _nom, _desc, _ids in ENSEMBLES:
    for _k in _ids:
        assert _k not in ENS_DE, f"{_k} dans deux ensembles"
        ENS_DE[_k] = _nom
_manque = [k for k in M.PIECES if k not in ENS_DE and k not in ZONES]
assert not _manque, f"pièces sans ensemble : {_manque}"

# ---- poids estimé (densités supposées) ---------------------------------------------------------------------
DENSITES = [("CP bouleau", 680, "CP bouleau"), ("CP Twin", 510, "CP Twin Okoumé"), ("CP", 450, "autres CP et panneaux"),
            ("Sapin", 450, "sapin"), ("Acier", 7850, "acier")]

def densite(mat):
    for pre, d, _ in DENSITES:
        if mat.startswith(pre): return d
    return None                                    # « — » : frigo et enveloppes, hors poids

def _aire(poly):
    n = len(poly); return abs(sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n))) / 2

def _poly(k):
    x0, x1, y0, y1, z0, z1 = M.PIECES[k].box; o = M.OBLIQUES[k]; lo = o[1]
    if o[0] == "const": return [(x0, M.pi(x0, lo)), (x1, M.pi(x1, lo)), (x1, y1), (x0, y1)]
    return [(x0, M.pi(x0, lo)), (x1, M.pi(x1, lo)), (x1, M.pi(x1, o[2])), (x0, M.pi(x0, o[2]))]

def volume(k):
    """volume (mm³) : boîte du modèle ; forme réelle pour les pièces obliques ; J6/J12s/J14n = somme de leurs boîtes ;
    CL2 déduite des 2 fenêtres 360 mm et de l'entaille FM2"""
    if k in TIROIRS: a, b, c = TIROIRS[k][2]; return a * b * c
    if k in ZONES: return 0.0
    if k in STEPPED:
        return sum((b[1] - b[0]) * (b[3] - b[2]) * (b[5] - b[4]) for b in (M.PIECES[j].box for j in STEPPED[k]))
    if k == "CL2":
        b = M.PIECES["CL2"].box; ep = b[3] - b[2]
        v = (b[1] - b[0]) * ep * (b[5] - b[4])
        fm2 = M.PIECES["FM2"].box
        ent_fm2 = (fm2[1] - fm2[0]) * (fm2[5] - fm2[4])
        return v - (360 * 204 + 360 * 192 + ent_fm2) * ep
    if k == "TQ1": return 393 * 3 * (40 + 40 - 3)                              # section en L 40×40×3 (aire 231 mm²)
    if k in REELLES: a, b, c = REELLES[k]; return a * b * c
    b = M.PIECES[k].box
    if k in M.OBLIQUES: return _aire(_poly(k)) * (b[5] - b[4])
    return (b[1] - b[0]) * (b[3] - b[2]) * (b[5] - b[4])

def poids(k):
    """kg estimés de la pièce k (0 si hors poids)"""
    mat = TIROIRS[k][0] if k in TIROIRS else M.PIECES[k].mat; d = densite(mat)
    return volume(k) * 1e-9 * d if d else 0.0

def poids_par_ensemble():
    """[(nom, description, kg)] dans l'ordre des ensembles, et total"""
    out = [(nom, desc, sum(poids(k) for k in ids)) for nom, desc, ids in ENSEMBLES]
    return out, sum(x[2] for x in out)

def texte_densites():
    vu, parts = set(), []
    for pre, d, nom in DENSITES:
        if nom in vu: continue
        vu.add(nom); parts.append(f"{nom} {d}kg/m³")
    return ", ".join(parts)
