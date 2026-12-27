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
chk("VERSION définie (entier) et citée dans le titre du noyau", isinstance(m.VERSION, int) and f"état v{m.VERSION}" in open(os.path.join(os.path.dirname(__file__), "..", "noyau", "NOYAU.md"), encoding="utf-8").read().split("\n")[0], str(m.VERSION))
chk("nombre de boîtes = 102 (CP 5mm + meuble évier affleurant)", N == 102, str(N))
chk("sans PL1/PL2 = 100", N - len([k for k in m.PLATINES if k in B]) == 100)
chk("boîtes bien formées (x0<x1…)", all(b[0] < b[1] and b[2] < b[3] and b[4] < b[5] for b in B.values()))

# collisions
coll, admis = [], []
for a, b in itertools.combinations(B, 2):
    dx, dy, dz = inter(B[a], B[b])
    if dx > 0 and dy > 0 and dz > 0:
        (admis if frozenset((a, b)) in m.ADMIS else coll).append((a, b, round(dx, 1), round(dy, 1), round(dz, 1)))
chk("0 collision (hors paires admises)", not coll, str(coll[:5]))
chk(f"paires admises présentes = {len(m.ADMIS)}", len(admis) == len(m.ADMIS), str([x[:2] for x in admis]))

# contact Tv4 / Ta14 (Tv4 prolongée Y -920→300, butée sur Ta14 en Y=300 : positionnement) et appui AP2 (D07)
if "Tv4" in B and "Ta14" in B:
    t, a = B["Tv4"], B["Ta14"]
    chk("Tv4 en butée sur Ta14 (Y=300, recouvrement X et Z)", t[3] == a[2] == 300 and inter(t, a)[0] > 0 and inter(t, a)[2] > 0,
        f"Tv4 {t} / Ta14 {a}")
else:
    chk("Tv4 et Ta14 présents", False)
if "AP2" in B and "Tv4" in B:
    p_, t_ = B["AP2"], B["Tv4"]
    chk("AP2 : pied au sol sous Tv4 (Z 0 → dessous de Tv4, recouvrement X, Y dans l'interstice 250-300)", p_[4] == 0 and p_[5] == t_[4] and p_[0] <= t_[0] and p_[1] >= t_[1] and p_[2] >= 250 and p_[3] <= 300, f"AP2 {p_}")
else:
    chk("AP2 et Tv4 présents", False)

# emprise de l'escalier
esc = [k for k in B if k not in m.ENVIRONNEMENT and k not in m.PLAN_DE_TRAVAIL]
chk("escalier = 81 boîtes", len(esc) == 81, str(len(esc)))
ymax = max(B[k][3] for k in esc); xmin = min(B[k][0] for k in B)
chk("Ymax escalier ≤ 850 (avant Fen-S)", ymax <= 850, str(ymax))
chk("Xmin = 0 (rien dans le mur)", xmin >= 0, str(xmin))
chk("emprise sous le plafond (Z ≤ 2775)", max(b[5] for b in B.values()) <= m.PLAFOND_Z)

# ossature <-> fenêtres (attrape V3 x Fen-S)
oss_fen = []
for fk, (fy0, fy1, fz0, fz1) in m.FENETRES.items():
    for ok, (d, oy0, oy1, oz0, oz1, sec, role) in m.OSSATURE.items():
        if min(fy1, oy1) - max(fy0, oy0) > 0 and min(fz1, oz1) - max(fz0, oz0) > 0:
            oss_fen.append((fk, ok, round(min(fy1, oy1) - max(fy0, oy0), 1)))
chk("0 chevauchement ossature ↔ fenêtres", not oss_fen, str(oss_fen))

# tringle penderie : dégagement pour le crochet d'un cintre (>= 35 mm sous Ta12/Ta13)
tr = m.TRINGLE; deg_tr = min(B["Ta12"][4], B["Ta13"][4]) - (tr["z"] + tr["diam"] / 2)
chk("tringle penderie : dégagement cintre ≥ 35 mm sous Ta12/Ta13", deg_tr >= 35, f"{deg_tr:.1f} mm")

# tiroirs : jeu latéral pour coulisses standards (12,7 mm) et jeu haut sous Tv1
for i, ct in enumerate(("CT1", "CT2", "CT3"), 1):
    cb = B[ct]; gl, gr = cb[0] - B["J5"][1], B["CM3"][0] - cb[1]
    chk(f"tiroir {ct} : jeu coulisses ≥ 12,7 mm/côté", gl >= 12.7 and gr >= 12.7, f"{gl:.1f} / {gr:.1f} mm")
chk("tiroir CT3 : jeu sous Tv1 > 0", B["Tv1"][4] - B["CT3"][5] > 0, f"{B['Tv1'][4] - B['CT3'][5]:.1f} mm")

# vérifications des 8 décisions (2:B, 3:A, 4:C, 5:A, 16:C, 17:A, 18:A, 19:A)
chk("PL1/PL2 contenues dans TQ1 en X (0 mm débord)", all(B[k][0] >= B["TQ1"][0] and B[k][1] <= B["TQ1"][1] for k in ("PL1", "PL2")),
    f"PL1 {B['PL1'][:2]} / PL2 {B['PL2'][:2]} vs TQ1 {B['TQ1'][:2]}")
chk("porte PP : jeu 3 mm côté FM3 (paumelles surface)", B["PP"][0] - B["FM3"][1] == 3, f"{B['PP'][0] - B['FM3'][1]} mm")
chk("E6 supprimée et M5 prolongée (Y 363–850)", "E6" not in B and B["M5"][2] == 363 and B["M5"][3] == 850)
chk("E3/E4 prolongées (Y 363/365) avec appuis arrière Ta15/Ta16",
    B["E3"][3] == 363 and B["E4"][3] == 365 and B["Ta15"] == (5, 435, 345, 363, 1092, 1110) and B["Ta16"] == (45, 405, 347, 365, 1314, 1332))
chk("joue murale J10/J10b/J10h (CP marine 5, X 0–5, PT→M8, passage FM2) et Ta17/Ta18",
    B["J10b"] == (0, 5, 6, 250, 900, 975) and B["J10"] == (0, 5, 6, 250, 1045, 1554) and B["J10h"] == (0, 5, 6, 187.5, 1554, 1779)
    and m.PIECES["J10"].mat == "CP marine 5" and m.PIECES["J10b"].mat == "CP marine 5" and m.PIECES["J10h"].mat == "CP marine 5"
    and B["Ta17"][0] == 5 and B["Ta18"][0] == 5 and B["Ta6"][0] == 5 and B["E3"][0] == 5 and B["E4"][0] == 5 and B["E5"][0] == 5)
chk("allègement CP marine 5mm (CI1–4, FN4/5, CM1/4/6/8) — PP conservée CP 15",
    all(m.PIECES[k].mat == "CP marine 5" for k in ("CI1", "CI2", "CI3", "CI4", "FN4", "FN5", "CM1", "CM4", "CM6", "CM8"))
    and m.PIECES["PP"].mat == "CP peuplier 15")
chk("unification CP 10mm (ex CP 12 + CP 9 : 13 pièces modèle)",
    all(m.PIECES[k].mat == "CP 10" for k in ("CM2", "CM3", "CM7", "E1", "E2", "E3", "E4", "E5", "E7", "E8", "PS", "PSb", "PlEv")))
chk("FN4 ferme N4 côté cuisine (Y 300–305, CP marine 5 sous Ta14)",
    "FN4" in B and B["FN4"] == (450, 638, 300, 305, 664, 861))
chk("cuisine : cadre reculé 15mm, façade affleurante X 600, FTk à X 150",
    all(k in B for k in ("AP1", "AP3", "AP4", "Tv5", "PEv", "BTv", "FAP2", "JEv", "FTk", "PlEv", "Plth"))
    and B["Tv4"][0] == 558 and B["Tv4"][1] == 585 and B["PEv"][1] == 600 and B["BTv"][1] == 600 and B["FAP2"][1] == 600
    and B["FTk"][1] == 150 and B["FTk"][5] == 650 and B["PlEv"][0] == 150 and B["PlEv"][5] == 65)
l_marges = [min(x - B[lk][0], B[lk][1] - x) for x, y in m.SOLVIS for lk in ("L1", "L2") if B[lk][0] <= x <= B[lk][1] and B[lk][2] <= y <= B[lk][3]]
chk("vis sol L1/L2 : marge bout ≥ 35 mm", bool(l_marges) and min(l_marges) >= 35, f"min {min(l_marges):.0f} mm")
# alertes résiduelles hors équerres F10–F13 (posées sur le plat de V3)
alerts = []
for ref, y, z, cible, el in m.FPOINTS:
    if ref in ("F10", "F11", "F12", "F13"): continue
    eb = B[el]; _, oy0, oy1, oz0, oz1, _, _ = m.OSSATURE[cible]
    my = min(y - eb[2], eb[3] - y, y - oy0, oy1 - y)
    if my < 10: alerts.append(f"{ref}: marge Y={my:.1f} mm")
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
rb = E["rainure"]; chk("évier : rainure sur la paillasse, de la découpe à la ligne −12 du bout", (rb["y"][0], rb["y"][1]) == (cy1, ky1 - a) and rb["x"] == (cx0, cx1))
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
att = {"5×80": 15, "5×70": 23, "4×50": 3, "4×40": 5, "4×25": 4, "4×30": 4, "équerre L 25×20×2": 4, "soudure": 2, "paumelle de surface": 3}
chk("vis et fixations conformes aux comptes validés (v15)", dict(tot) == att, f"{dict(tot)}")

# vigilances
vp = os.path.join(os.path.dirname(__file__), "..", "model", "vigilances.json")
if os.path.exists(vp):
    V = json.load(open(vp, encoding="utf-8"))
    codes = [v["code"] for v in V]
    chk("vigilances V1…V26 uniques et complètes", codes == [f"V{i}" for i in range(1, 27)], str(codes))
    chk("chaque vigilance a un texte (problème, solution ou décision)", all(v.get("probleme") and v.get("texte") for v in V))

# ancrage des astérisques : chaque V a exactement un chapitre d'ancrage
chk("ANCRES : V1…V26 chacune une fois", sorted(m.ANCRES, key=lambda v: int(v[1:])) == [f"V{i}" for i in range(1, 27)], str(sorted(set(f"V{i}" for i in range(1, 27)) - set(m.ANCRES))))

# noyau : renvois V
npath = os.path.join(os.path.dirname(__file__), "..", "noyau", "NOYAU.md")
if os.path.exists(npath):
    t = open(npath, encoding="utf-8").read()
    cites = set(re.findall(r"\bV(\d{1,2})\b", t))
    chk("NOYAU ne cite que V1–V26", all(1 <= int(c) <= 26 for c in cites))
    chk("NOYAU ≤ ~8 000 tokens (≈ 4 car./token FR → 32 000 car.)", len(t) <= 32000, f"{len(t)} car.")

print(f"\n{len(fails)} échec(s)" if fails else "\nTous les contrôles passent.")
sys.exit(1 if fails else 0)
