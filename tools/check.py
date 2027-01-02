#!/usr/bin/env python3
"""Contrôles automatiques du modèle (model/model.py). Usage : python3 tools/check.py
Sortie : OK/ÉCHEC par contrôle ; code retour 1 si un contrôle échoue."""
import sys, os, json, re, itertools, collections
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "model"))
import model as m

fails = []
def chk(name, ok, detail=""):
    print(("OK    " if ok else "ÉCHEC ") + name + (" — " + detail if detail else ""))
    if not ok: fails.append(name)

def inter(a, b):
    """volume de recouvrement des boîtes (mm) sur chaque axe -> (dx,dy,dz)"""
    return tuple(min(a[2*i+1], b[2*i+1]) - max(a[2*i], b[2*i]) for i in range(3))

B = {k: p.box for k, p in m.PIECES.items()}
N = len(B)
chk("nombre de boîtes = 126 (112 + 14 tasseaux de pied Tp1a–Tp7b)", N == 126, str(N))
chk("sans PL1/PL2 = 124", N - len([k for k in m.PLATINES if k in B]) == 124)
chk("boîtes bien formées (x0<x1…)", all(b[0] < b[1] and b[2] < b[3] and b[4] < b[5] for b in B.values()))

# collisions
coll, admis = [], []
for a, b in itertools.combinations(B, 2):
    dx, dy, dz = inter(B[a], B[b])
    if dx > 0 and dy > 0 and dz > 0:
        (admis if frozenset((a, b)) in m.ADMIS else coll).append((a, b, round(dx, 1), round(dy, 1), round(dz, 1)))
chk("0 collision (hors paires admises)", not coll, str(coll[:5]))
chk(f"paires admises présentes = {len(m.ADMIS)}", len(admis) == len(m.ADMIS), str([x[:2] for x in admis]))

# contact Tv4 / J14n (Y=300) et J14n / Ta14 (Y=311.3)
if "Tv4" in B and "J14n" in B and "Ta14" in B:
    t, j14, a = B["Tv4"], B["J14n"], B["Ta14"]
    chk("Tv4 en butée sur J14n (Y=300) et Ta14 derrière J14n (Y=311,3)",
        t[3] == j14[2] == 300 and j14[3] == a[2] == 311.3
        and inter(t, j14)[0] > 0 and inter(t, j14)[2] > 0
        and inter(j14, a)[0] > 0 and inter(j14, a)[2] > 0,
        f"Tv4 {t} / J14n {j14} / Ta14 {a}")
else:
    chk("Tv4, J14n et Ta14 présents", False)
if "AP2" in B and "Tv4" in B:
    p_, t_ = B["AP2"], B["Tv4"]
    chk("AP2 : pied au sol sous Tv4 (Z 0 → dessous de Tv4, recouvrement X, Y dans l'interstice 250-300)", p_[4] == 0 and p_[5] == t_[4] and p_[0] <= t_[0] and p_[1] >= t_[1] and p_[2] >= 250 and p_[3] <= 300, f"AP2 {p_}")
else:
    chk("AP2 et Tv4 présents", False)

# emprise de l'escalier
esc = [k for k in B if k not in m.ENVIRONNEMENT and k not in m.PLAN_DE_TRAVAIL]
chk("escalier = 102 boîtes (88 + 14 Tp1a–Tp7b)", len(esc) == 102, str(len(esc)))
ymax = max(B[k][3] for k in esc); xmin = min(B[k][0] for k in B)
chk("Ymax escalier ≤ 850 (avant Fen-S)", ymax <= 850, str(ymax))
chk("Xmin = 0 (rien dans le mur)", xmin >= 0, str(xmin))
chk(f"emprise sous le plafond (Z ≤ {m.PLAFOND_Z})", max(b[5] for b in B.values()) <= m.PLAFOND_Z)
chk("ossature mur gauche après décroché (V1/V2/MC1/MC2 Z 2870) & faîtage mezz. (Z 3090 à X 1150)",
    all(m.OSSATURE[k][4] == 2870 for k in ("V1", "V2", "MC1", "MC2"))
    and m.PLAFOND_Z == 2870 and m.PLAFOND_FAITAGE_Z == 3090 and m.PLAFOND_FAITAGE_X == 1150,
    f"PLAFOND_Z={m.PLAFOND_Z}, faîtage={m.PLAFOND_FAITAGE_Z} (X {m.PLAFOND_FAITAGE_X})")

# ossature <-> fenêtres (attrape V3 x Fen-S)
oss_fen = []
for fk, (fy0, fy1, fz0, fz1) in m.FENETRES.items():
    for ok, (d, oy0, oy1, oz0, oz1, sec, role) in m.OSSATURE.items():
        if min(fy1, oy1) - max(fy0, oy0) > 0 and min(fz1, oz1) - max(fz0, oz0) > 0:
            oss_fen.append((fk, ok, round(min(fy1, oy1) - max(fy0, oy0), 1)))
chk("0 chevauchement ossature ↔ fenêtres", not oss_fen, str(oss_fen))

# tringle penderie (§10.4 / P2.1) : dégagement cintre ≥ 35 mm sous Ta12/Ta13, ≥ 230 mm devant PP et CL2 (centrée Y 550)
tr = m.TRINGLE; deg_tr = min(B["Ta12"][4], B["Ta13"][4]) - (tr["z"] + tr["diam"] / 2)
deg_pp, deg_cl2 = B["PP"][2] - tr["y"], tr["y"] - B["CL2"][3]
h_tr = (tr["z"] - tr["diam"] / 2) - B["PS"][5]
chk("tringle penderie : dégagement cintre ≥ 35 mm sous Ta12/Ta13", deg_tr >= 35, f"{deg_tr:.1f} mm")
chk("§10.4 (P2.1) : tringle centrée Y 550 (≥ 230 mm de PP et CL2, symétrique)",
    deg_pp >= 230 and deg_cl2 >= 230 and abs(deg_pp - deg_cl2) < 0.5,
    f"PP {deg_pp:g} / CL2 {deg_cl2:g} mm · h utile {h_tr:g} mm")

# tiroirs (§10.3 / P0.3) : jeu latéral min ET max pour coulisses standards (12,7 à 13,5 mm/côté) et jeu haut sous Tv1
for i, ct in enumerate(("CT1", "CT2", "CT3"), 1):
    cb = B[ct]; gl, gr = cb[0] - B["J5"][1], B["CM3"][0] - cb[1]
    chk(f"tiroir {ct} : jeu coulisses 12,7–13,5 mm/côté", 12.7 <= gl <= 13.5 and 12.7 <= gr <= 13.5, f"{gl:.1f} / {gr:.1f} mm")
chk("tiroir CT3 : jeu sous Tv1 > 0", B["Tv1"][4] - B["CT3"][5] > 0, f"{B['Tv1'][4] - B['CT3'][5]:.1f} mm")

# vérifications des 8 décisions (2:B, 3:A, 4:C, 5:A, 16:C, 17:A, 18:A, 19:A)
chk("PL1/PL2 contenues dans TQ1 en X (0 mm débord)", all(B[k][0] >= B["TQ1"][0] and B[k][1] <= B["TQ1"][1] for k in ("PL1", "PL2")),
    f"PL1 {B['PL1'][:2]} / PL2 {B['PL2'][:2]} vs TQ1 {B['TQ1'][:2]}")
chk("porte PP : jeu 3 mm côté FM3 (paumelles surface)", B["PP"][0] - B["FM3"][1] == 3, f"{B['PP'][0] - B['FM3'][1]} mm")
chk("E6 supprimée et M5 prolongée (Y 363–850)", "E6" not in B and B["M5"][2] == 363 and B["M5"][3] == 850)
chk("E3/E4 prolongées (Y 363/363,7) avec appuis arrière Ta15/Ta16",
    B["E3"][3] == 363 and B["E4"][3] == 363.7 and B["Ta15"] == (5, 435, 345, 363, 1092, 1110) and B["Ta16"] == (45, 405, 345.7, 363.7, 1314, 1332))
chk("joue murale J10/J10b/J10h (CP marine 5, X 0–5, PT→M8, passage FM2) et Ta17/Ta18",
    B["J10b"] == (0, 5, 6, 250, 900, 975) and B["J10"] == (0, 5, 6, 250, 1045, 1554) and B["J10h"] == (0, 5, 6, 187.5, 1554, 1779)
    and m.PIECES["J10"].mat == "CP marine 5" and m.PIECES["J10b"].mat == "CP marine 5" and m.PIECES["J10h"].mat == "CP marine 5"
    and B["Ta17"][0] == 5 and B["Ta18"][0] == 5 and B["Ta6"][0] == 5 and B["E3"][0] == 5 and B["E4"][0] == 5 and B["E5"][0] == 5)
chk("P0.1 : CM1/CM4/CM6/CM8 + J12s/J14n en CP 12 (11,3 mm stock) et contacts continus (L1/L2 décalées 11,3 mm)",
    all(k not in B for k in ("CI1", "CI2", "CI3", "CI4", "E1", "E7", "E8", "L6", "J1n", "J1s", "J2n", "J2s", "J3", "FN4"))
    and all(m.PIECES[k].mat == "CP marine 5" for k in ("FPb", "FPh"))
    and all(k in B and m.PIECES[k].mat == "CP 12 (11,3)" for k in ("J12s", "J12s1", "J12s3", "J14n", "J14n1", "J14n2", "J14n3"))
    and m.PIECES["PP"].mat == "CP peuplier 15"
    and abs((B["CM1"][1] - B["CM1"][0]) - 11.3) < 0.01 and abs((B["CM4"][1] - B["CM4"][0]) - 11.3) < 0.01
    and abs((B["CM6"][3] - B["CM6"][2]) - 11.3) < 0.01 and abs((B["CM8"][3] - B["CM8"][2]) - 11.3) < 0.01
    and B["J14n"][3] == B["L1"][2] == 311.3 and B["L2"][3] == B["J12s"][2] == 838.7
    and B["CM1"][2] == B["L1"][2] and B["CM1"][3] == B["L2"][3]
    and all(B[k][2] == B["J14n"][3] for k in ("E2", "Ta14"))
    and B["Tm6"][3] == B["CM6"][2])
chk("bascule stock CP 12 (11,3 mm) : 16 pièces modèle (+5 zones J12s/J14n) + 12 caisses tiroirs",
    all(m.PIECES[k].mat == "CP 12 (11,3)" for k in ("CM1", "CM2", "CM3", "CM4", "CM6", "CM7", "CM8", "J12s", "J14n", "E2", "E3", "E4", "E5", "PS", "PSb", "PlEv")))
chk("J14n ferme N4 côté cuisine (Y 300–311,3) & J12s ferme C1–C3 sud (Y 838,7–850) jusqu'au sol Z 0",
    B["J14n"] == (450, 650, 300, 311.3, 0, 879) and B["J12s"] == (850, 1050, 838.7, 850, 0, 429)
    and B["J12s3"] == (838.7, 850, 838.7, 850, 0, 654))
chk("FPb/FPh (CP marine 5) fond penderie contre pare-vapeur X 0 (0 vis mur)",
    B["FPb"] == (0, 5, 265, 805, 38.3, 588.3) and B["FPh"] == (0, 5, 265, 805, 588.3, 975))
# Niche N5 supprimée, J5+J6 unifiée pleine (sans fenêtre ni éclisses)
chk("N5 supprimée : FENETRE_N5 None, FN5 & Ecl1–Ecl3 retirées, CM7 entière, Ta23 18×18",
    m.FENETRE_N5 is None and all(k not in B for k in ("FN5", "Ecl1", "Ecl2", "Ecl3"))
    and B["CM7"] == (0, 435, 363.7, 375, 1125, 1554)
    and m.PIECES["Ta23"].mat == "Sapin 18×18" and B["Ta23"] == (27, 435, 533.2, 551.2, 1311, 1329))
# §10.1 : détection exhaustive des vides structurels de 0,3 à 9,9 mm sur TOUTES les paires de boîtes (hors jeux admis)
VIDES_ADMIS = {
    frozenset(p) for p in (
        # Jeux de portes / tiroirs (2–4 mm)
        ("BTv", "PEv"), ("PEv", "PT"), ("FM3", "PP"), ("E2", "PP"), ("M4", "PP"),
        ("L3", "PP"), ("LM", "PP"), ("M5", "PP"), ("CM3", "T1"), ("CM3", "T2"),
        ("CM3", "T3"), ("E2", "T3"), ("M3", "T3"), ("PP", "T1"), ("PP", "T2"),
        ("PP", "T3"), ("T1", "T2"), ("T2", "T3"), ("J12s3", "T1"), ("J12s3", "T2"), ("J12s3", "T3"),
        # Épaisseur JEv (5 mm) entre AP1 et PlEv/Ta28 ; jeu FM1–FM3 (5 mm)
        ("AP1", "PlEv"), ("AP1", "Ta28"), ("FM1", "FM3"),
    )
}
vides = []
skip_v = set(m.ENVIRONNEMENT) | {"PL1", "PL2", "TQ1"}
vkeys = sorted(k for k in B if k not in skip_v)
def _ov1(a, b): return min(a[1], b[1]) - max(a[0], b[0])
for i, k1 in enumerate(vkeys):
    b1 = B[k1]
    for k2 in vkeys[i + 1:]:
        if frozenset((k1, k2)) in VIDES_ADMIS: continue
        b2 = B[k2]
        for ax in range(3):
            oa = [x for x in range(3) if x != ax]
            if _ov1(b1[2 * oa[0]:2 * oa[0] + 2], b2[2 * oa[0]:2 * oa[0] + 2]) >= 10 and _ov1(b1[2 * oa[1]:2 * oa[1] + 2], b2[2 * oa[1]:2 * oa[1] + 2]) >= 10:
                gap = max(b2[2 * ax] - b1[2 * ax + 1], b1[2 * ax] - b2[2 * ax + 1])
                if 0.3 <= gap < 10.0:
                    vides.append((k1, k2, "XYZ"[ax], round(gap, 1)))
chk("§10.1 : 0 vide structurel inattendu de 0,3 à 9,9 mm (scan intégral)", not vides, str(vides))

# Propagation matériau <-> épaisseur/section réelle sur 100 % des 125 boîtes
mat_expected = {
    "CP marine 5": 5.0,
    "CP 12 (11,3)": 11.3,
    "CP peuplier 15": 15.0,
    "CP okoumé 18": 18.0,
    "CP bouleau 21": 21.0,
}
mat_errs = []
for k_, p_ in m.PIECES.items():
    dims_ = sorted(round(p_.box[2 * i + 1] - p_.box[2 * i], 2) for i in range(3))
    if p_.mat in mat_expected:
        if abs(dims_[0] - mat_expected[p_.mat]) > 0.05:
            mat_errs.append((k_, p_.mat, dims_))
    elif p_.mat.startswith("Sapin"):
        if p_.mat == "Sapin 27×45" and dims_[:2] != [27.0, 45.0]:
            mat_errs.append((k_, p_.mat, dims_))
        elif p_.mat == "Sapin 27×70" and dims_[:2] != [27.0, 70.0]:
            mat_errs.append((k_, p_.mat, dims_))
        elif p_.mat == "Sapin 18×18" and dims_[:2] != [18.0, 18.0]:
            mat_errs.append((k_, p_.mat, dims_))
        elif "27×95 recoupé H 89" in p_.mat and dims_[:2] != [27.0, 89.0]:
            mat_errs.append((k_, p_.mat, dims_))
chk("Propagation v15.26 : 100 % des boîtes respectent l'épaisseur/section de leur matériau", not mat_errs, str(mat_errs))

# Continuité d'appuis verticaux et latéraux des parois (CM), taquets (Ta1–Ta30b) et tasseaux (Tp1a–Tp7b)
part_errs = []
for k_, p_ in m.PIECES.items():
    if p_.grp not in ("CM", "CI"): continue
    tb = p_.box
    bot = [ok for ok, ob in B.items() if ok != k_ and abs(ob[5] - tb[4]) < 0.05 and inter(tb, ob)[0] > 0 and inter(tb, ob)[1] > 0]
    top = [ok for ok, ob in B.items() if ok != k_ and abs(ob[4] - tb[5]) < 0.05 and inter(tb, ob)[0] > 0 and inter(tb, ob)[1] > 0]
    if k_ == "CM1":
        if tb[4] != 0 or not top: part_errs.append((k_, tb[4], top))
    elif not bot or not top:
        part_errs.append((k_, bot, top))
chk("Continuité v15.26 : parois CM*/CI* en contact 0 mm bas ET haut", not part_errs, str(part_errs))

ta_errs, tp_errs = [], []
for k_, p_ in m.PIECES.items():
    if p_.grp != "Ta": continue
    tb = p_.box
    side = []
    for ok, ob in B.items():
        if ok == k_: continue
        dx, dy, dz = inter(tb, ob)
        if dz > 0 and ((abs(dx) < 0.05 and dy > 0) or (abs(dy) < 0.05 and dx > 0)):
            side.append(ok)
    if k_.startswith("Tp"):
        bot = [ok for ok, ob in B.items() if ok != k_ and abs(ob[5] - tb[4]) < 0.05 and inter(tb, ob)[0] > 0 and inter(tb, ob)[1] > 0]
        if (tb[4] != 27 and not bot) or not side:
            tp_errs.append((k_, tb[4], bot, side))
    else:
        top = [ok for ok, ob in B.items() if ok != k_ and abs(ob[4] - tb[5]) < 0.05 and inter(tb, ob)[0] > 0 and inter(tb, ob)[1] > 0]
        if not top or not side:
            ta_errs.append((k_, top, side))
chk("Continuité v15.33 : taquets Ta1–Ta30b appuyés côté ET dessus, tasseaux Tp1a–Tp7b au sol ET côté", not ta_errs and not tp_errs, str(ta_errs + tp_errs))

# §10.6 : plus aucune cote N5 résiduelle dans les dessins
n5_hard = []
for fn in ("gen/chapters_a.py", "gen/chapters_b.py"):
    if os.path.exists(fn):
        txt = open(fn, encoding="utf-8").read()
        for tok in ("535.5", "535,5", "145.5", "145,5", "M.FENETRE_N5"):
            if tok in txt:
                n5_hard.append(f"{fn}: '{tok}' résiduel")
chk("§10.6 : zéro référence N5 résiduelle dans les chapitres", not n5_hard, str(n5_hard))
chk("cuisine : cadre reculé 15mm, façade affleurante X 600, FTk à X 150",
    all(k in B for k in ("AP1", "AP3", "AP4", "Tv5", "PEv", "BTv", "FAP2", "JEv", "FTk", "PlEv", "Plth"))
    and B["Tv4"][0] == 558 and B["Tv4"][1] == 585 and B["PEv"][1] == 600 and B["BTv"][1] == 600 and B["FAP2"][1] == 600
    and B["FTk"][1] == 150 and B["FTk"][5] == 650 and B["PlEv"][0] == 150 and B["PlEv"][5] == 66.3)
l_marges = [min(x - B[lk][0], B[lk][1] - x) for x, y in m.SOLVIS for lk in ("L1", "L2") if B[lk][0] <= x <= B[lk][1] and B[lk][2] <= y <= B[lk][3]]
chk("vis sol L1/L2 : marge bout ≥ 35 mm", bool(l_marges) and min(l_marges) >= 35, f"min {min(l_marges):.0f} mm")
# P12 (Option A) : critères essais chiffrés + marge vis–bord ≥ 15 mm pour Ø5 (hors exceptions documentées F5 et F14–F15)
ce = m.CRITERES_ESSAIS
chk("P12 (Option A) : critères essais chiffrés (120 kg, flèche ≤ 2,0, résid. ≤ 0,5, marge Ø5 ≥ 15 mm)",
    ce["charge_kg"] == 120 and ce["fleche_max_mm"] == 2.0 and ce["residuelle_max_mm"] == 0.5
    and ce["craquement"] is False and ce["marge_bord_d5_mm"] == 15)
m5_bad, alerts = [], []
for x, y in m.SOLVIS:
    for lk in ("LM", "L1", "L2", "L3", "L4", "L5"):
        lb = B[lk]
        if lb[0] <= x <= lb[1] and lb[2] <= y <= lb[3]:
            md = min(x - lb[0], lb[1] - x, y - lb[2], lb[3] - y)
            if md < ce["marge_bord_d5_mm"]: m5_bad.append(f"{lk}({x:g},{y:g}):{md:.1f}mm")
for ref, y, z, cible, el in m.FPOINTS:
    if ref in ("F10", "F11", "F12", "F13"): continue
    eb = B[el]; _, oy0, oy1, oz0, oz1, _, _ = m.OSSATURE[cible]
    my = min(y - eb[2], eb[3] - y, y - oy0, oy1 - y)
    mz = min(z - eb[4], eb[5] - z, z - oz0, oz1 - z)
    if min(my, mz) < ce["marge_bord_d5_mm"]:
        if ref in ("F5", "F14", "F15"): alerts.append(f"{ref}: min={min(my, mz):.1f} mm (exception documentée)")
        else: m5_bad.append(f"{ref}: Y={my:.1f}/Z={mz:.1f}mm")
chk("P12 : marge vis–bord ≥ 15 mm pour toutes les Ø5 (hors F5 bout FM1 et F14–F15 Tm6)", not m5_bad, str(m5_bad))
print("INFO  alertes marges vis — " + ("; ".join(alerts) if alerts else "aucune"))

# évier (D15/D19) : positions validées le 20/12
E = m.EVIER; cx0, cx1, cy0, cy1 = E["decoupe"]; kx0, kx1, ky0, ky1 = E["contour"]; a = E["appui"]; R = E["robinet"]
PT, L7, TV4, FR = B["PT"], B["L7"], B["Tv4"], B["FRIGO"]
chk("évier : jeu cloison SDB = jeu avant au chant du plan = 40", ky0 - PT[2] == PT[1] - kx1 == 40, f"{ky0 - PT[2]} / {PT[1] - kx1}")
chk("évier : contour 450 × 757 (bac 437 + égouttoir 320)", (kx1 - kx0, ky1 - ky0) == (450, 757) and E["bac_y"][1] - E["bac_y"][0] == 437 and E["egouttoir_y"][1] - E["egouttoir_y"][0] == 320)
chk("évier : découpe du bac = contour − 12 par côté (3 côtés) ; bac 413 × 426", (cx0, cx1, cy0) == (kx0 + a, kx1 - a, ky0 + a) and cy1 - cy0 == 413 and cx1 - cx0 == 426)
chk("évier : découpe entre L7 et Tv4", cx0 >= L7[1] and cx1 <= TV4[0], f"{cx0 - L7[1]} / {TV4[0] - cx1}")
chk("évier : découpe ≥ 50 du chant avant du plan", PT[1] - cx1 >= 50, str(PT[1] - cx1))
chk("évier : bac entièrement hors de l'emprise du frigo (dessous Z 650 < 818)", cy1 < FR[2], f"jeu {FR[2] - cy1}")
chk("évier : dessous du bac = Z 900 − 250", E["bac_z"][0] == 900 - E["bac_profondeur"])
chk("évier : pieds AP1/AP3 hors du bac (en Y)", B["AP1"][2] > cy1 and B["AP3"][3] < cy0, f"AP3≤{B['AP3'][3]} < {cy0} ; {cy1} < {B['AP1'][2]}≤AP1")
chk("évier : fin à plus de 100 de J8/J9 (Y 63)", B["J8"][2] - ky1 > 100, str(B["J8"][2] - ky1))
lg = E["languettes_serrage"]
chk("évier : inox 0,6 mm sans rainure U, 4 languettes 20×2 mm en tranche PT 18 (4× 3,5×16)",
    E["rainure"] is None and E["inox_ep_mm"] == 0.6
    and lg["qte"] == 4 and lg["hauteur"] == 20 and lg["epaisseur"] == 2 and lg["vis"] == "3,5×16"
    and PT[1] - cx1 >= 50 and B["Tv4"][0] - cx1 >= 10)
chk("robinet : perçage ø35 hors L7, socle ≤ ø60 hors évier (jeu ≥ 5), fixation ≤ ø56 hors L7",
    R["x"] - R["percage"]/2 >= L7[1] and R["x"] + R["socle_max"]/2 <= kx0 - 5 and R["x"] - R["dessous_max"]/2 >= L7[1] + 2)
chk("robinet : sous l'ouvrant de Fen-C à 50° (h ≤ 302 + 0,84·x)", R["hauteur"] <= 302 + 0.84 * R["x"], f"{302 + 0.84 * R['x']:.0f}")
fy0, fy1 = m.FENETRES["Fen-C"][:2]
chk("robinet : dans l'axe du bac, devant Fen-C", abs(R["y"] - (cy0 + cy1) / 2) < 1 and fy0 <= R["y"] <= fy1, str(R["y"]))
bac = (cx0, cx1, cy0, cy1, E["bac_z"][0], E["bac_z"][1]); rob = (R["x"] - 30, R["x"] + 30, R["y"] - 30, R["y"] + 30, 900, 900 + R["hauteur"])
chk("évier et robinet : 0 collision avec les pièces (hors plan)", not [k for k in B if k not in ("PT", "PTa") and all(x > 0 for x in inter(B[k], bac))] and not [k for k in B if all(x > 0 for x in inter(B[k], rob))])

# unicité des identifiants et groupes connus
chk("groupes connus", all(p.grp in m.GROUPES for p in m.PIECES.values()),
    str({p.grp for p in m.PIECES.values()} - set(m.GROUPES)))
chk("ossature : sections cohérentes (y0<y1, z0<z1)", all(v[1] < v[2] and v[3] < v[4] for v in m.OSSATURE.values()))

# vis
tot = collections.Counter()
for f in m.FIXATIONS: tot[f[1]] += f[2]
att = {"5×80": 13, "5×70": 23, "4×50": 3, "4×40": 3, "4×20": 4, "5×30": 4, "équerre L 25×20×2": 5, "soudure": 2, "paumelle de surface": 3}
chk("vis et fixations conformes aux comptes validés (v15.37 : 4× 5×30 PL1/PL2→S1)", dict(tot) == att, f"{dict(tot)}")

# vigilances
vp = os.path.join(os.path.dirname(__file__), "..", "model", "vigilances.json")
if os.path.exists(vp):
    V = json.load(open(vp, encoding="utf-8"))
    codes = [v["code"] for v in V]
    chk("vigilances V1…V26 uniques et complètes", codes == [f"V{i}" for i in range(1, 27)], str(codes))
    chk("chaque vigilance a un texte (problème, solution ou décision)", all(v.get("probleme") and v.get("texte") for v in V))
    chk("V1, V2, V4, V5, V7 et V22 marqués RÉGLÉ",
        all(next(v for v in V if v["code"] == c)["statut"] == "RÉGLÉ" for c in ("V1", "V2", "V4", "V5", "V7", "V22")))

# ancrage des astérisques : chaque V a exactement un chapitre d'ancrage
chk("ANCRES : V1…V26 chacune une fois", sorted(m.ANCRES, key=lambda v: int(v[1:])) == [f"V{i}" for i in range(1, 27)], str(sorted(set(f"V{i}" for i in range(1, 27)) - set(m.ANCRES))))

# noyau : renvois V
npath = os.path.join(os.path.dirname(__file__), "..", "noyau", "NOYAU.md")
if os.path.exists(npath):
    t = open(npath, encoding="utf-8").read()
    cites = set(re.findall(r"\bV(\d{1,2})\b", t))
    chk("NOYAU ne cite que V1–V26", all(1 <= int(c) <= 26 for c in cites))
    chk("NOYAU ≤ ~8 000 tokens (≈ 4 car./token FR → 32 000 car.)", len(t) <= 32000, f"{len(t)} car.")

# §10.5 (P0.4) : chaque ID de pièce doit être cité au moins une fois dans le pas à pas C:3.1–C:3.4
cb_path = os.path.join(os.path.dirname(__file__), "..", "gen", "chapters_b.py")
if os.path.exists(cb_path):
    cb_src = open(cb_path, encoding="utf-8").read()
    i0 = cb_src.find('@chap("C:3.1"')
    i1 = cb_src.find('def _short')
    pas = cb_src[i0:i1] if i0 != -1 and i1 != -1 else ""
    manquantes = [k for k in m.PIECES if not re.search(rf"\b{re.escape(k)}\b", pas)]
    chk("§10.5 (P0.4) : 100 % des pièces citées dans le pas à pas C:3.1–C:3.4", not manquantes, str(manquantes))
    # §6 : vérifie l'ordre 0 → 13, les jalons clés et l'absence de références de phases périmées
    phase_nums = [tuple(map(int, x.split("."))) for x in re.findall(r'\("(\d+\.\d+)"', pas)]
    expected_phases = [(0,1),(1,1),(1,2),(1,3),(1,4),(2,1),(2,2),(2,3),(2,4),(2,5),(3,1),(3,2),(3,3),(4,1),(4,2),(5,1),(6,1),(7,1),(7,2),(8,1),(9,1),(9,2),(10,1),(11,1),(12,1),(12,2),(12,3),(12,4),(13,1),(13,2)]
    chk("§6 (P0.4) : pas à pas complet en 30 étapes ordonnées (0.1 → 13.2)", phase_nums == expected_phases, str(phase_nums))
    p_coul, p_j6, p_v1, p_frigo, p_gc = pas.find('("2.2"'), pas.find('("6.1"'), pas.find('("7.1"'), pas.find('("12.4"'), pas.find('("13.1"')
    chk("§6 (P0.4) : caisses atelier (2.2) < J6 unique (6.1) < volée 1 (7.1) < FRIGO (12.4) < GC (13.1)",
        0 <= p_coul < p_j6 < p_v1 < p_frigo < p_gc)
    stale_refs = []
    for fn in ("gen/chapters_a.py", "gen/chapters_b.py", "model/vigilances.json"):
        if os.path.exists(fn):
            t_ = open(fn, encoding="utf-8").read()
            for pat in (r"\b4[a-d]\.\d\b", r"\(phase 0\b", r"\(phase 2\)"):
                if re.search(pat, t_):
                    stale_refs.append(f"{fn}: {pat}")
    chk("§6 : zéro référence de phase périmée (4a–4d, phase 0/2)", not stale_refs, str(stale_refs))

# P1.2 : taquets de nez sous chaque marche portée par une contremarche mince (CM1–CM4, CM6–CM8) + ASSEMBLAGES complets
p12_paires = [
    ("M1", "CM1", ("Ta19",), 0),
    ("M2", "CM2", ("Ta20",), 0),
    ("M3", "CM3", ("Ta21",), 0),
    ("M4", "CM4", ("Ta22",), 0),
    ("M6", "CM6", ("Ta23",), 1),
    ("M7", "CM7", ("Ta24",), 1),
    ("M8", "CM8", ("Ta25",), 1),
]
p12_ok = all(
    all(t in B and B[t][5] == B[mk][4] and B[t][2 * ax + 1] == B[cm][2 * ax] for t in ts)
    for mk, cm, ts, ax in p12_paires
)
chk("P1.2 : taquets de nez Ta19–Ta25 sous M1–M4 et M6–M8 contre CM1–CM8", p12_ok)
chk("P1.2 : jeux Ta21/CT3 (≥15mm), Ta25/TQ1 (≥60mm)",
    B["Ta21"][4] - B["CT3"][5] >= 15 and B["Ta25"][2] - B["TQ1"][3] >= 60,
    f"{B['Ta21'][4]-B['CT3'][5]:.1f} / {B['Ta25'][2]-B['TQ1'][3]:.1f} mm")
chk("P1.2 : table ASSEMBLAGES définie (≥ 20 liaisons, 16 vis EQ1–EQ4 sorties)",
    len(m.ASSEMBLAGES) >= 20 and any(r == "EQ1-EQ4-vis" and q == 16 for r, v, q, *_ in m.ASSEMBLAGES),
    f"{len(m.ASSEMBLAGES)} liaisons")

# P1.3a (V15) : garde-corps sud par corde continue tissée en V — Option B M4 + M5 validée (GC-P supprimé) + main courante volée 2
gc = m.GARDE_CORPS; anc = gc["ancrages"]; cy = gc["cordes_y"]
bx5, bx4 = gc["marches_m5_x"], gc["marches_m4_option_x"]
tx_all = gc["toit_m5_x"] + gc["toit_m4_option_x"]
bx_all = bx5 + bx4
fs_y0 = m.FENETRES["Fen-S"][0]; fc_y1 = m.FENETRES["Fen-C"][1]
v1, tr1 = m.OSSATURE["V1"], m.OSSATURE["TR1"]
mc = gc["main_courante_volee2"]
mc_slope = (mc["z"][1] - mc["z"][0]) / (mc["y"][0] - mc["y"][1])
gaps_b = [bx_all[0]] + [b - a for a, b in zip(bx_all, bx_all[1:])]
gaps_t = [tx_all[0]] + [b - a for a, b in zip(tx_all, tx_all[1:])]
min_h = min(m.toit_z(x) - B["M5"][5] for x in gc["toit_m5_x"])
pts_gc = m.garde_corps_path(True)
cy4 = gc.get("marches_m4_y", cy)
chk("P1.3a (V15) : corde tissée M4+M5 → décroché toit (14 brins, H ≥ 900 mm, entraxe ≤ 110 mm, marge bord ≥ 20 mm, hors Fen-S/J5)",
    gc["type"] == "corde_tissee_continue" and gc["potelet"] is None and gc.get("option_retenue") == "M4+M5"
    and len(pts_gc) == 15 and min_h >= 900 and max(gaps_b) <= 110 and max(gaps_t) <= 110
    and all(B["M5"][0] <= x < B["J5"][0] for x in bx5)
    and all(B["M4"][0] <= x <= B["M4"][1] for x in bx4)
    and B["Tv3"][2] <= cy <= B["Tv3"][3] and B["M5"][3] - cy >= 20
    and B["M4"][3] - cy4 >= 20 and B["M4"][2] < cy4
    and m.DECROCHE_TOIT["y"] < fs_y0 and anc["A-GC4"]["y"] > fc_y1,
    f"14 brins, 15 pitons, Hmin={min_h:.0f} mm, max gap={max(gaps_b + gaps_t)} mm, Y M5={cy} / M4={cy4}")
chk("P1.3a (V15) : main courante montante parallèle à la volée 2 (A-GC3 TR1, A-GC4 V1, déport X 60 devant lambris 16)",
    tr1[1] <= anc["A-GC3"]["y"] <= tr1[2] and all(tr1[3] <= z <= tr1[4] for z in anc["A-GC3"]["z"])
    and v1[1] <= anc["A-GC4"]["y"] <= v1[2] and all(v1[3] <= z <= v1[4] for z in anc["A-GC4"]["z"])
    and mc["z"][1] > mc["z"][0] and abs(mc_slope - 1.2) < 0.05 and max(mc["z"]) <= m.PLAFOND_Z
    and mc["x"] == 60 and gc["toit_m5_x"][0] >= 30
    and hasattr(m, "PAREMENT_MUR") and m.PAREMENT_MUR["credence"]["ep_mm"] == 5 and m.PAREMENT_MUR["lambris"]["ep_mm"] == 16
    and m.PAREMENT_MUR["lambris"]["ouvrants_verifies"] is True,
    f"pente={mc_slope:.2f}, Z={mc['z'][0]}→{mc['z'][1]} mm, X_mc={mc['x']} mm, toit0={gc['toit_m5_x'][0]} mm")

# §10.2 (P1.4) : toute marche, étagère et plancher repose sur au moins une pièce dessous
sans_appui = []
for tk in ("M1","M2","M3","M4","M5","M6","M7","M8","E2","E3","E4","E5","PS","PSb","PlEv"):
    tb = B[tk]
    sups = [ok for ok, ob in B.items() if ok != tk and abs(ob[5] - tb[4]) < 0.5 and inter(tb, ob)[0] > 0 and inter(tb, ob)[1] > 0]
    if not sups: sans_appui.append(tk)
chk("§10.2 (P1.4) : toutes marches, étagères et planchers reposent sur un appui", not sans_appui, str(sans_appui))
chk("P1.4 : Ta26 sous Tv6/L7 contre CL2 (+19mm sur FRIGO) et Ta27/Ta28 sous PlEv",
    B["Ta26"][5] == B["Tv6"][4] and B["Ta26"][3] == B["CL2"][2] and B["Ta26"][4] - B["FRIGO"][5] >= 19
    and B["Ta27"][5] == B["PlEv"][4] and B["Ta28"][5] == B["PlEv"][4])
bf = m.MODE_ROUTE["butee_frigo"]; ff = m.FRIGO_FICHE
chk("P1.1 : MODE_ROUTE complet (5 loquets, AP1–AP4, BFr1/BFr2 opt. a 18×18×120 + 4×40, E3–E5 opt. c) & Beldeko 380 €",
    len(m.MODE_ROUTE["loquets"]) == 5 and set(m.MODE_ROUTE["pieds"]) == {"AP1", "AP2", "AP3", "AP4"}
    and bf["option"] == "a" and bf["qte"] == 2 and bf["section"] == "Sapin 18×18"
    and bf["longueur_mm"] == 120 and bf["espace_central_mm"] == 330
    and bf["vis"] == "4×40" and bf["vis_qte"] == 4 and bf["retrait_socle_mm"] == (80, 100)
    and ff["prix_eur"] == 380.0 and ff["poids_kg"] == 32.0 and ff["statut"] == "à acheter")

# P1.3b/c/d : capotage obligatoire PL1/PL2 (V5), antidérapant M1–M8, arête/butée M4–PTa
sec = m.SECURITE_ESCALIER
cap, ad, bm = sec["capotage_platines"], sec["antiderapant_finition"], sec["butee_m4_pt"]
v5 = next(v for v in V if v["code"] == "V5")
chk("P1.3b / P4 (V5) : platines PL1/PL2 (Z 1800–2000) et 2 capots U CP 12 validés (V5 RÉGLÉ)",
    cap["obligatoire"] is True and set(cap["pieces"]) == {"PL1", "PL2"}
    and cap["z"] == (B["M8"][5], B["PL1"][5]) and B["PL1"][5] == 2000
    and "CP 12" in v5["texte"] and v5["statut"] == "RÉGLÉ",
    f"Z={cap['z']} (+{cap['z'][1]-cap['z'][0]} mm)")
chk("P1.3c : antidérapant et finition définis pour M1–M8",
    set(ad["marches"]) == {f"M{i}" for i in range(1, 9)})
chk("P1.3d : arête/butée M4–PTa à X 450–600, Y 300, Z 900 (≤ 15 mm, hors W1/W2)",
    bm["x"] == (B["PTa"][0], B["PTa"][1]) and bm["y"] == B["PTa"][3] and bm["z"] == B["M4"][5] == B["PTa"][5] and bm["hauteur_max"] <= 15)

# P2.3 : outillage Forstner distinct, libellés propres B:2.3, fournitures complètes, TQ1 390 X / 393,5 réel
import math
dx_tq = B["TQ1"][1] - B["TQ1"][0]
lr_tq = math.hypot(dx_tq, dx_tq * m.K)
chk("P2.3 : TQ1 longueur 390 mm X / 393,5 mm réel (barre 400 mm)",
    abs(dx_tq - 390) < 0.1 and abs(lr_tq - 393.53) < 0.2, f"{dx_tq:g} X / {lr_tq:.2f} mm réel")
if os.path.exists("gen/chapters_b.py"):
    cb_txt = open("gen/chapters_b.py", encoding="utf-8").read()
    chk("P2.3 : fraise Forstner Ø35, colle D4/PU, étai CL2, pions Ø8, siphon, libellés propres",
        "Forstner Ø35mm" in cb_txt and "Colle bois D4 ou PU" in cb_txt and "Tasseau d'étai" in cb_txt
        and "Pions bois/acier Ø8mm" in cb_txt and "Siphon déporté" in cb_txt
        and "Équerre d'angle L 25×20×2" in cb_txt and "Cordons de soudure" in cb_txt)

# §7 (a–f) : 3 sections sapin achetées, jeu CT3 ≥ 6 mm, appui Ta15–M5 renforcé, lot finitions cuisine en phase 12
sap_sects = set()
for k_, p_ in m.PIECES.items():
    if not p_.mat.startswith("Sapin"): continue
    dx_, dy_, dz_ = sorted((round(p_.box[1]-p_.box[0]), round(p_.box[3]-p_.box[2]), round(p_.box[5]-p_.box[4])))
    sap_sects.add("18×18" if (dx_, dy_) == (15, 18) else f"{dx_}×{dy_}")
chk("§7c + P8 : sections sapin achetées (27×45, 18×18, 27×70, 27×95 recoupé H 89)",
    sap_sects == {"27×45", "18×18", "27×70", "27×89"}, str(sorted(sap_sects)))
jeu_ct3_tv = min(B["Tv1"][4], B["Tv2"][4]) - B["CT3"][5]
chk("§7c + P8 : Tv1/Tv2/Tv6 27×45 plat, Ta1/Ta3 18×18, jeu CT3 ≥ 6 mm, FM1 H 89 (F1–F5 Z 1033), FM2 27×70",
    (B["Tv1"][5] - B["Tv1"][4] == 27 and B["Tv1"][3] - B["Tv1"][2] == 45)
    and (B["Tv2"][5] - B["Tv2"][4] == 27 and B["Tv2"][1] - B["Tv2"][0] == 45)
    and (B["Tv6"][5] - B["Tv6"][4] == 27 and B["Tv6"][3] - B["Tv6"][2] == 45)
    and (B["Ta1"][3] - B["Ta1"][2] == 18 and B["Ta3"][3] - B["Ta3"][2] == 18)
    and (B["FM1"][4] == 1015 and B["FM1"][5] == 1104 and B["FM2"][5] - B["FM2"][4] == 70)
    and jeu_ct3_tv >= 6
    and all(z == 1033 and z >= B["FM1"][4] + 18 and z <= m.OSSATURE["TR2"][4] - 18 for r, _, z, _, e in m.FPOINTS if e == "FM1"),
    f"jeu CT3={jeu_ct3_tv:g} mm · FM1 H={B['FM1'][5]-B['FM1'][4]} · F1-F5 Z={m.FPOINTS[0][2]}")
chk("P6/P10/Opt.1 : 15 pièces tiroirs (+avants CP 12), 0 éclisse (J6 continue), joues J12s+J14n, L6 supprimée",
    len(m.tiroirs()) == 15
    and all(k not in B for k in ("Ecl1", "Ecl2", "Ecl3", "L6", "E1", "E7", "E8", "CI1", "CI2", "CI3", "CI4", "J1n", "J1s", "J2n", "J2s", "J3", "FN4"))
    and all(k in B for k in ("J12s", "J12s1", "J12s3", "J14n", "J14n1", "J14n2", "J14n3", "Ta29a", "Ta29b", "Ta30a", "Ta30b", "Tp7a", "Tp7b")))
chk("§7a : appui Ta15 (contact 6 mm M5) renforcé mécaniquement dans ASSEMBLAGES",
    any(r == "Ta15-M5" and q >= 4 for r, v, q, *_ in m.ASSEMBLAGES))
asm_map = {r: (v, q, nt) for r, v, q, _, _, nt in m.ASSEMBLAGES}
tp_all = ("Tp1a", "Tp1b", "Tp2a", "Tp2b", "Tp3a", "Tp3b", "Tp4a", "Tp4b", "Tp5a", "Tp5b", "Tp6a", "Tp6b", "Tp7a", "Tp7b")
tp_nu = ("Tp1a", "Tp1b", "Tp2a", "Tp2b", "Tp3a", "Tp3b", "Tp4a", "Tp4b", "Tp7a", "Tp7b")
tp_ps = ("Tp5a", "Tp5b", "Tp6a", "Tp6b")
tp_geom_ok = (all(k in B and m.PIECES[k].mat == "Sapin 18×18" for k in tp_all)
              and all(abs(B[k][4] - 27.0) < 0.01 and abs(B[k][5] - 45.0) < 0.01 for k in tp_nu)
              and all(abs(B[k][4] - 38.3) < 0.01 and abs(B[k][5] - 56.3) < 0.01 for k in tp_ps)
              and all(B[k][3] <= B["CT1"][2] - 2 for k in ("Tp4a", "Tp4b"))  # 0 conflit CT1
              and all(B[k][0] >= B["CM3"][1] for k in ("Tp3a", "Tp3b"))       # C2 ouest contre CM3
              and all(B[k][1] == B["CM2"][0] for k in ("Tp7a", "Tp7b"))       # C2 est contre CM2
              and all(B[k][1] == B["CM1"][0] for k in ("Tp1a", "Tp1b")))      # C1 est contre CM1
fix_map = {r: (v, nt) for r, v, q, _, _, nt in m.FIXATIONS}
chk("Audit v15.33 : Tp1a–Tp7b réels + longueurs vis (4×40 nu / 4×50 PS) + PP/M5-FM1",
    tp_geom_ok
    and "PT-Tv4" in asm_map and "lamage" in asm_map["PT-Tv4"][2]
    and asm_map.get("AP-cuis-eq", ("", 0))[0] == "équerre L 25×20×2"
    and asm_map.get("Sol-parois-nu", ("", 0))[0] == "4×40"
    and asm_map.get("Sol-parois-ps", ("", 0))[0] == "4×50"
    and asm_map.get("Sol-parois-h", ("", 0))[0] == "3,5×25"
    and asm_map.get("PlEv-Ta", ("", 0))[0] == "3,5×20"
    and fix_map.get("AP2-haut", ("", ""))[0] == "équerre L 25×20×2"
    and "4×16" in fix_map.get("PP", ("", ""))[1]
    and "lamage" in fix_map.get("M5-FM1", ("", ""))[1])
tp_det_ok = (len(m.SOL_TASSEAUX_DETAIL) == 14
             and all(abs((hx - vx) if ax == "X" else (hy - vy)) >= 12.0
                     for _, _, ax, vs, hs, _ in m.SOL_TASSEAUX_DETAIL
                     for vx, vy, _ in vs for hx, hy, _ in hs))
l1_vis_x = [x for x, y in m.SOLVIS if y == 333.8]
l1_tp4_clear = min(min(abs(x - B[tk][0]), abs(x - B[tk][1])) for x in l1_vis_x for tk in ("Tp4a", "Tp4b") if not (B[tk][0] <= x <= B[tk][1]))
l1_tp4_free = all(not (B[tk][0] <= x <= B[tk][1]) for x in l1_vis_x for tk in ("Tp4a", "Tp4b"))
chk("Audit v15.33 : SOL_TASSEAUX_DETAIL 14 tasseaux ≥ 12 mm, lamage prof. 6 mm, 5×70 L1 dégagée de Tp4a/b, Tp1–3,7 pose 7.2",
    tp_det_ok
    and "prof. 6 mm" in fix_map.get("M5-FM1", ("", ""))[1]
    and "prof. 6 mm" in asm_map.get("M5-Tv3", ("", 0, ""))[2]
    and "prof. 6 mm" in asm_map.get("M6-Tm6", ("", 0, ""))[2]
    and l1_tp4_free and l1_tp4_clear >= 10.0
    and m.VERSION == 15 and m.REVISION == 37
    and m.PL_VIS_Z == (1965, 1990)
    and B["PL1"][5] == B["PL2"][5] == 2000
    and fix_map.get("PL-haut", ("", ""))[0] == "5×30"
    and asm_map.get("EQ-L7-h", ("", 0))[0] == "4×25" and asm_map.get("EQ-L7-h", ("", 0))[1] == 4
    and asm_map.get("EQ-L7-v", ("", 0))[0] == "4×30" and asm_map.get("EQ-L7-v", ("", 0))[1] == 2
    and asm_map.get("V5-capot", ("", 0))[0] == "3,5×20" and asm_map.get("V5-capot", ("", 0))[1] == 4
    and "6×90" in cb_txt and "6×70" not in cb_txt
    and "Tp1a–Tp3b" in pas[pas.find('("2.1"'):pas.find('("2.2"')]
    and "DEPUIS LE HAUT OUVERT avant M1/M2" in pas[pas.find('("7.2"'):pas.find('("8.1"')])
chk("Audit MOE v15.18–v15.26 : Tv6 4.1, CL2/étai 4.1/6.1, M4=PTa 7.1, route BFr1/BFr2 + 4× 3,5×16 + E3–E5 vidées, Beldeko 380 €, V21 opt. a, mémo D:1.1",
    "Tv6" in pas[pas.find('("4.1"'):pas.find('("4.2"')]
    and "aplomb (X/Y) et équerrage AVANT prise" in pas[pas.find('("4.1"'):pas.find('("4.2"')]
    and "SANS COLLE" in pas[pas.find('("2.1"'):pas.find('("2.2"')]
    and "colle D3" in pas[pas.find('("3.2"'):pas.find('("3.3"')]
    and "coller D3" in pas[pas.find('("4.1"'):pas.find('("4.2"')]
    and "coller D3" in pas[pas.find('("5.1"'):pas.find('("6.1"')]
    and "SANS COLLE" in pas[pas.find('("6.1"'):pas.find('("7.1"')]
    and "ÉTAI PROVISOIRE" in pas[pas.find('("6.1"'):pas.find('("7.1"')]
    and "selon l'axe X" in pas[pas.find('("6.1"'):pas.find('("7.1"')]
    and "sans gêner la volée 1" in pas[pas.find('("6.1"'):pas.find('("7.1"')]
    and "même niveau que PTa" in pas[pas.find('("7.1"'):pas.find('("7.2"')]
    and "CP 12 stock (11,3mm)" in pas[pas.find('("0.1"'):pas.find('("1.1"')]
    and "TESTER SUR CHUTE CP 12" in pas[pas.find('("2.2"'):pas.find('("2.3"')]
    and "Total panneaux seuls" in cb_txt and "Total global achats" in cb_txt and "Non chiffré" in cb_txt
    and "380,00" in cb_txt and "716,00" in cb_txt
    and "BFr1" in pas[pas.find('("12.4"'):pas.find('("13.1"')]
    and "3,5×16" in pas[pas.find('("12.2"'):pas.find('("12.3"')]
    and "VIDER les étagères E3, E4, E5" in pas[pas.find('("13.2"'):]
    and "densités théor" in cb_txt and "pesée réelle" in pas[pas.find('("13.2"'):]
    and "CL2 & J5+J6" in cb_txt
    and "3 PROTOCOLES DISTINCTS" in pas[pas.find('("Essais"'):]
    and "12.3" in asm_map.get("Cuis.", ("", 0, ""))[2] and "12.4" in asm_map.get("Cuis.", ("", 0, ""))[2]
    and "Opt. a (V21 RÉGLÉ)" in fix_map.get("L7", ("", ""))[1]
    and "butée et rebords" not in pas
    and "RÉGLÉ (lot C:1.9)" in cb_txt
    and "Mémo après fabrication" in cb_txt
    and f"v{m.VERSION}.{m.REVISION}" in open("README.md", encoding="utf-8").read()
    and "Fiche d'essai et de réception" in cb_txt
    and "115 boîtes" not in open("README.md", encoding="utf-8").read()
    and "126 boîtes" in open("noyau/DECISIONS.md", encoding="utf-8").read().split("**D09 — Convention de comptage.**")[1][:220]
    and "115 boîtes" not in open("noyau/DECISIONS.md", encoding="utf-8").read().split("**D09 — Convention de comptage.**")[1][:220])
chk("§7f : LOT_FINITIONS_CUISINE (6 pièces habillage) défini et posé en phase 12",
    tuple(m.LOT_FINITIONS_CUISINE) == ("BTv", "FAP2", "JEv", "FTk", "PlEv", "Plth")
    and os.path.exists("gen/chapters_b.py")
    and all(k in pas[pas.find('("12.1"'):pas.find('("13.1"')] for k in m.LOT_FINITIONS_CUISINE))

# §8 : fiches caissons C1–C8 (B:4.7), fiche débit/panneau (B:3.1), traçage mur+sol (C:1.8), descentes/mode route (C:1.9), axo J6/M5 (B:4.1), coupe tiroir (B:4.4), légendes compactes
if os.path.exists("gen/reg.py") and os.path.exists("gen/fiches.py"):
    sys.path.insert(0, os.path.abspath("gen"))
    import reg as _reg
    fi_txt = open("gen/fiches.py", encoding="utf-8").read()
    chk("§8 : B:4.7 (caissons C1–C8), C:1.8 (traçage mur+sol) et C:1.9 (charges + mode route) enregistrés",
        all(f'@chap("{r}"' in fi_txt for r in ("B:4.7", "C:1.8", "C:1.9"))
        and "B:4.7" in _reg.VOLS["B"][1] and "C:1.8" in _reg.VOLS["C"][1] and "C:1.9" in _reg.VOLS["C"][1]
        and all(f'("{c}",' in fi_txt for c in [f"C{i}" for i in range(1, 9)]))
    if os.path.exists("gen/chapters_b.py") and os.path.exists("gen/lib.py"):
        cb_txt = open("gen/chapters_b.py", encoding="utf-8").read()
        lib_txt = open("gen/lib.py", encoding="utf-8").read()
        chk("§8 : B:3.1 (pos X/Y + traits de scie + sens du fil + ☐), B:4.1 (axo J6/M5), B:4.4 (coupe tiroir), légendes compactes",
            "Sens du fil" in cb_txt and "Pos (X, Y mm)" in cb_txt and "Axonométrie J6 / M5" in cb_txt
            and "Coupe Y–Z tiroir" in cb_txt and "len(entries) > 22" in lib_txt)
        chk("Lisibilité v15.26 : table_pages + lot mode route C:1.9 (2 p., BFr1/BFr2, vue NORD M5/M8/E3–E5)",
            "_wrap_cell" in lib_txt and "maxrows=3" in pas and "maxrows=5" in pas and "\\n• " in repr(pas)
            and "BFr1" in fi_txt and "BFr2" in fi_txt and "3,5×16" in fi_txt and "à détailler" not in fi_txt)
        ca_txt = open("gen/chapters_a.py", encoding="utf-8").read()
        chk("Correctifs v15.36–v15.37 : A:1.1, B:1.1, TQ1 Y=Π+21,5, EQ-L7 opt. A, 5×30 S1 Z 1965/1990, V5 CP 12, V22 opt. A",
            abs(m.TQ1_VIS_Y_OFF - 21.5) < 0.01
            and "M.TQ1_VIS_Y_OFF" in ca_txt and "M.TQ1_VIS_Y_OFF" in cb_txt and "16.5" not in ca_txt and "16.5" not in cb_txt
            and "15 pièces (3×5)" in cb_txt and "12 pièces (3×4)" not in cb_txt
            and "EQ-L7 (Ta26, L7/Tv6→CL2)" in cb_txt and "L7/AP4" not in cb_txt
            and "Resoltech 1010" in cb_txt and "M.PL_VIS_Z" in cb_txt
            and "h4_min" in cb_txt and "h5_min" in cb_txt
            and 'M.MEZZANINE["plancher_z"][1]' in fi_txt)

    # §9 : suppression/condensation, zéro code atelier résiduel dans gen/*.py, nettoyage dépôt
    suppr = ("0s", "0l", "A:4.4", "C:2.3", "C:3.5", "D:1.2")
    chk("§9 : chapitres 0s, 0l, A:4.4, C:2.3, C:3.5, D:1.2 supprimés du registre",
        _reg.LIMINAIRES == ("0c",)
        and all(r not in _reg.CH for r in suppr)
        and all(r not in refs for _, refs in _reg.VOLS.values() for r in suppr))
    st_codes = []
    pat_codes = re.compile(r'(?:5:A|16:C|17:A|18:A|19:A|4:C|3:A|\bD0[23478]\b|\bD1[1359]\b|\bD26\b|16/12|17/12|20/12|21/12|27/12|E6 supprimée)')
    for fn in ("gen/reg.py", "gen/chapters_a.py", "gen/chapters_b.py", "gen/fiches.py"):
        if os.path.exists(fn):
            for hit in pat_codes.findall(open(fn, encoding="utf-8").read()):
                st_codes.append(f"{fn}:{hit}")
    chk("§9 : zéro code atelier ou date obsolète dans gen/*.py", not st_codes, str(st_codes[:10]))
    chk("§9 : Procedure-demarrage supprimée et MAQUETTE.md pointant sur tiny-escalier-gemini",
        not os.path.exists("noyau/Procedure-demarrage-Escalier-Tiny.txt")
        and os.path.exists("noyau/MAQUETTE.md")
        and "righton2/tiny-escalier-gemini" in open("noyau/MAQUETTE.md", encoding="utf-8").read())

# Synchronisation documentaire multi-fichiers (version, boîtes, total pages, PDF publiés, manifeste)
ed_tag = f"v{m.VERSION}.{m.REVISION}"
rm_txt = open("README.md", encoding="utf-8").read()
ny_txt = open("noyau/NOYAU.md", encoding="utf-8").read()
dc_txt = open("noyau/DECISIONS.md", encoding="utf-8").read()
sync_ok = all(ed_tag in t_ for t_ in (rm_txt, ny_txt, dc_txt)) and "126 boîtes" in rm_txt and "126 boîtes" in ny_txt
page_detail = ed_tag
mf_path = os.path.join("public", "pdf-manifest.json")
if os.path.exists(mf_path):
    mf = json.load(open(mf_path, encoding="utf-8"))
    tot_p = sum(x["pageCount"] for x in mf)
    by_doc = {x["id"]: x["pageCount"] for x in mf}
    sync_ok = (sync_ok
               and f"{tot_p} pages" in rm_txt
               and f"{tot_p} pages" in ny_txt
               and f"{tot_p} p." in dc_txt
               and all(x.get("filename", "").endswith(f"{ed_tag}.pdf") for x in mf)
               and f"A {by_doc.get('A')}, B {by_doc.get('B')}, C {by_doc.get('C')}, D {by_doc.get('D')}" in rm_txt)
    page_detail += f", {tot_p} pages ({by_doc})"
if os.path.isdir("public/pdfs"):
    pdfs = sorted(os.listdir("public/pdfs"))
    stale_pdfs = [f for f in pdfs if f.endswith(".pdf") and f"{ed_tag}.pdf" not in f]
    cur_pdfs = [f for f in pdfs if f"{ed_tag}.pdf" in f]
    sync_ok = sync_ok and not stale_pdfs and len(cur_pdfs) == 4
    page_detail += f", PDFs={len(cur_pdfs)}/4" + (f", anciens={stale_pdfs}" if stale_pdfs else "")
chk(f"Sync {ed_tag} : README, NOYAU, DECISIONS, pdf-manifest.json et public/pdfs alignés", sync_ok, page_detail)

print(f"\n{len(fails)} échec(s)" if fails else "\nTous les contrôles passent.")
print("LIMITES : ce script vérifie géométrie numérique, matériaux, appuis théoriques, jeux et synchro docs.")
print("          Il NE vérifie PAS : épaisseur réelle des stocks au pied à coulisse (0.1), densités/pesée (0.1/13.2),")
print("          aplomb mur/sol sur place (3.1), ferrures réelles en main, ni les lots encore OUVERTS (V15 est, charnières Ø35).")
sys.exit(1 if fails else 0)
