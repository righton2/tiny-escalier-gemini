"""Chapitres : 3 (suite), 4 (éléments), 5 (débit), 6 (mise en œuvre), 7 (vigilances)."""
import json, os, math, collections, re
import lib, iso
from lib import M, Page, Rectangle, Polygon, plt, auto_label, dim, ticks, CTX, table_pages
from reg import chap
from chapters_a import ossature_est, KEYS_ESC, FMT_Y, nom_oss
from ens import JOUE, ZONES, REELLES, joue_emprise, dims3, ENSEMBLES, ENS_DE, TIROIRS

# ------------------------------------------------------------------ chapitre 3 (suite)
R1, R2, RL = (0.045, 0.13, 0.335, 0.75), (0.405, 0.13, 0.335, 0.75), (0.755, 0.235, 0.228, 0.665)    # deux coupes + légende

def small_cut(pg, rect, axis, val, mode, xw, yw, xt, yt, xl, yl, xf, title, mz=None, avant=None, extra=(), sol=False, mz_z=2.8, m=None):
    """coupe avec toutes les pièces coupées étiquetées en marge ; retourne la liste (ID, point) étiquetée
    mz : rectangles de mezzanine (par défaut : coupe à X) ; avant(a) : tracés ajoutés avant le cadrage ; extra : étiquettes en plus"""
    a = pg.fig.add_axes(rect); a.set_aspect("equal", adjustable="box")
    cut = lib.draw_cut(pg, a, axis, val, mode); ticks(a, xt, yt, xl, yl, xfmt=xf)
    pg.text(a, 0.5, 1.02, title, transform=a.transAxes, ha="center", fontsize=7.5, weight="bold")
    if mz is None: mz = lib.mezz_cut(val) if axis == 0 else []
    for h0, h1, z0, z1 in mz: a.add_patch(Rectangle((h0, z0), h1 - h0, z1 - z0, fc="#cfcfcf", ec="#555", lw=0.4, hatch="\\\\", zorder=mz_z))
    if sol: a.plot([xw[0], xw[1]], [0, 0], color="k", lw=0.8)
    if avant: avant(a)
    rc = {}
    for k in cut:
        bx = lib.cut_box(axis, val, k, M.PIECES[k].box)
        h0, h1, v0, v1 = lib.cut_rect(mode, bx); h0, h1, v0, v1 = max(h0, xw[0]), min(h1, xw[1]), max(v0, yw[0]), min(v1, yw[1])
        if h0 < h1 and v0 < v1: rc[k] = (h0, h1, v0, v1)
    if rc:                                                               # lot C : taille des pièces coupées, positions sur les axes
        yw = (yw[0] - 140, yw[1]); hmin = min(r[0] for r in rc.values()); w = xw[1] - xw[0]
        lib.cotes(pg, a, [(r[0], r[1], r[2]) for r in rc.values()], yw[0] + 180, -70, minlen=w / 6, maxrows=2, fs=5.4)
        lib.cotes(pg, a, [(r[2], r[3], r[0]) for r in rc.values()], hmin - 45, -70, horiz=False, minlen=w / 6, maxrows=2, fs=5.4)
        lib.positions(a, [v for r in rc.values() for v in r[:2]], [v for r in rc.values() for v in r[2:]],
                      fx=lambda v: xf(v) if xf else f"{v:g}", tol=w / 25, rot=0)
        a.set_ylim(*yw)
    m = m or lib.marge(rect, (xw[1] - xw[0], yw[1] - yw[0]))
    lib.clip(a, xw, yw, (m, m))
    items = []
    for k in M.PIECES:
        if k not in cut: continue
        bx = lib.cut_box(axis, val, k, M.PIECES[k].box)
        h0, h1, v0, v1 = lib.cut_rect(mode, bx); h0, h1, v0, v1 = max(h0, xw[0]), min(h1, xw[1]), max(v0, yw[0]), min(v1, yw[1])
        if h0 < h1 and v0 < v1: items.append((k, ((h0 + h1) / 2, (v0 + v1) / 2)))
    items += list(extra)
    if any(z1 > yw[0] and z0 < yw[1] and h0 < xw[1] and h1 > xw[0] for h0, h1, z0, z1 in mz):
        h0, h1, z0, z1 = mz[-1]; items.append(("Mezz.", ((max(h0, xw[0]) + min(h1, xw[1])) / 2, (z0 + min(z1, yw[1])) / 2)))
    lib.side_labels(pg, a, items, xl=xw[0] - 45, xr=xw[1] + 45)
    return items

def legende_coupes(pg, listes, ref, n, note=""):
    """légende commune à plusieurs coupes : chaque ID une fois, dans l'ordre du modèle"""
    ids = [k for k in list(M.PIECES) + list(M.OSSATURE) + list(M.FENETRES) + ["Mezz."] if any(k == i for lst in listes for i, _ in lst)]
    lib.legend(pg, RL, [(k, nom_oss(k)) for k in ids], ref, n, note=note)

@chap("3.3", "Coupes A, B, C et D", late=True)
def c33(n):
    sudx = (-100, 1400); yw = (-100, 2300); zt = list(range(0, 2800, 500))
    mzS = [(0, 1400, *M.MEZZANINE["plancher_z"]), (0, 1400, *M.MEZZANINE["S1_z"])]
    xt = list(range(0, 1400, 250))
    p1 = Page("Coupes A (Y 200mm) et B (Y 700mm) — vue SUD, on regarde vers le nord", "3.3", n, sub="Volées 1 et 2, frigo et penderie")
    i1 = small_cut(p1, R1, 1, 200, "Y", sudx, yw, xt, zt, "X (mm)", "Z (mm)", None, "Coupe A à Y 200mm : volée 2 et frigo", mz=mzS, sol=True, mz_z=1)
    i2 = small_cut(p1, R2, 1, 700, "Y", sudx, yw, xt, zt, "X (mm)", "Z (mm)", None, "Coupe B à Y 700mm : volée 1 et penderie", mz=mzS, sol=True, mz_z=1)
    legende_coupes(p1, (i1, i2), "3.3", n)
    p1.triad(p1.fig.axes[0], None, [(1, 0, "X"), (0, 1, "Z")], 0, cote="gauche"); p1.triad(p1.fig.axes[1], None, [(1, 0, "X"), (0, 1, "Z")], 0)
    p2 = Page("Coupes C (X 405mm, vue EST) et D (Y −600mm, vue NORD)", "3.3", n + 1, sub="Nez, platines, tiroirs, mur, cavité et fenêtre")
    def mur(a):                                                       # ossature coupée à Y −600 et Fen-C : mode YN (plot = −X), donc 0..45 = X −45..0 (dans le mur)
        for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
            if y0 <= -600 <= y1: a.add_patch(Rectangle((0, z0), 45, z1 - z0, fc=lib.ORANGE, ec="#a55a00", lw=0.4, alpha=0.6, zorder=2))
        fy0, fy1, fz0, fz1 = M.FENETRES["Fen-C"]; a.add_patch(Rectangle((0, fz0), 45, fz1 - fz0, fc=lib.BLEU, ec="#3b8aa3", lw=0.5, zorder=2.5))
        a.plot([0, 0], [-100, 2300], color="#222", lw=0.9, ls="-", zorder=2.6)
        p2.text(a, 22, 200, "mur\nX<0", fontsize=5.2, ha="center", va="center", rotation=90, color="#555", zorder=5)
    extra = [(k, (22, (v[3] + v[4]) / 2)) for k, v in M.OSSATURE.items() if v[1] <= -600 <= v[2]] + [("Fen-C", (22, (M.FENETRES["Fen-C"][2] + M.FENETRES["Fen-C"][3]) / 2))]
    i3 = small_cut(p2, R1, 0, 405, "X", (-1000, 950), yw, list(range(-1000, 951, 250)), zt, "Y (mm)", "Z (mm)", lambda v: f"{-v:g}", "Coupe C à X 405mm : nez, platines, tiroirs (section réelle)", mz=lib.mezz_cut(405), sol=True)
    i4 = small_cut(p2, R2, 1, -600, "YN", (-1400, 150), yw, list(range(-1250, 101, 250)), zt, "−X (mm) : mur à droite", "Z (mm)", lambda v: f"{-v:g}", "Coupe D à Y −600mm : mur (X<0), cavité, plan, Fen-C",
                   mz=[(-1400, 0, *M.MEZZANINE["plancher_z"]), (-1400, 0, *M.MEZZANINE["S1_z"])], avant=mur, extra=extra, sol=True)
    legende_coupes(p2, (i3, i4), "3.3", n + 1, note="orange : ossature ; bleu : fenêtre")
    p2.triad(p2.fig.axes[0], None, [(-1, 0, "Y"), (0, 1, "Z")], 0, cote="gauche"); p2.triad(p2.fig.axes[1], None, [(-1, 0, "X"), (0, 1, "Z")], 0)
    p2.note("INFO", "Coupe C : vraies sections obliques (TQ1 = cornière acier 40×40×3). Coupe D : axe inversé (−X), mur/ossature/Fen-C correctement à X = −45..0mm (à droite de X = 0) ; traits à 45 et 600 = L7 et PT/Tv4.")
    return [p1, p2]

@chap("3.4", "Tableau des fixations")
def c34(n):
    rows = [[r, v, q, e, c, nt] for r, v, q, e, c, nt in M.FIXATIONS]
    tot = collections.Counter()
    for r, v, q, e, c, nt in M.FIXATIONS: tot[v] += q
    rows.append(["Total", " ; ".join(f"{v} : {q}" for v, q in tot.items()), "", "", "", "hors vis de liaison de Tv4, de AP2 et tourillons, pas encore définies"])
    out = table_pages("3.4", "Tableau des fixations", n, ["Réf.", "Vis", "Qté", "Élément", "Fixé sur", "Position et remarque"], rows, [.10, .13, .05, .12, .14, .46], fs=6.8, ast="3.4",
                      sub="Vis par fixation, élément fixé et position")
    for i, pg in enumerate(out):                                   # page du tableau de chaque vis F (légendes du 3.1)
        for t in pg.texts:
            m = re.fullmatch(r"F(\d+)(?:-F(\d+))?", t.get_text())
            if m: lib.CTX["elem"].update({f"F{j}": n + i for j in range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1)})
    pt = [["5×80", "Ø3,5mm", "Ø5mm (tête fraisée)", "FM1–FM2, Tm6, L7 → ossature (traverser bande Tescon/butyle ; L7 : 80−45−5 = 30mm prise)"],
          ["Équerre 40×40×2", "Ø2,5mm", "—", "EQ1–EQ4 (F10–F13, 2:B) : FM3 → face plate de V3 (Z 200, 450, 700, 950 ; vis 4×30)"],
          ["5×70 + MS", "Ø3,5mm", "Ø5mm", "LM, L1–L5 → plancher peuplier 24mm + mastic-colle MS (4:C) ; bouts L1/L2 à X 1200mm (marge 38mm)"],
          ["4×50", "Ø2,5mm", "Ø4mm", "W1/W2 (PTa → M4 en biais ≈ 17°, essai chute préalable) et Tv2 → Tv1"],
          ["4×40", "Ø2,5mm", "Ø4mm", "M5 → FM1 (colle D3 + vis) et AP2-haut → Tv4 (3:A)"],
          ["4×30", "Ø2,5mm", "—", "Platine PL1/PL2 (Ø4,5mm) → S1 (35mm)"],
          ["4×25 (métal/bois)", "Ø2,0–2,5mm", "Ø4,5mm (acier)", "Cornière TQ1 40×40×3 → M8 bouleau 21mm par dessous (5:A)"],
          ["Soudure", "—", "—", "PL1/PL2 alignées (0 débord X) soudées sur cornière TQ1 (16:C) ; meuler proprement"],
          ["Trous tests", "Ø2,0mm", "—", "Repérage des montants et traverses avant toute fixation murale"]]
    tp = table_pages("3.4", "Tableau des avant-trous et contrôles", n + len(out), ["Vis / opération", "Avant-trou", "Perçage traversant", "Précaution / contrôle"], pt, [.17, .12, .16, .55], fs=6.9,
                     sub="Diamètres de perçage recommandés (sapin, contreplaqué et acier)",
                     note=("NE PAS OUBLIER", "Contrôles avant serrage : aplomb mur, jeu frigo ≥ 19mm sous Tv4, jeu coulisses 13,5mm/côté (45kg, ép. 12,7mm), marge L1/L2 = 38mm du bout (4:C)."))
    return out + tp

@chap("3.5", "Éléments de fixation")
def c35(n):
    rows = []
    for k in ("FM1", "FM2", "FM3", "Tm6", "TQ1", "PL1", "PL2", "L7", "Tv4", "Tv5", "Tv6", "AP1", "AP2", "AP3", "AP4"):
        p = M.PIECES[k]; d = dims3(k); b = p.box
        rows.append([k, p.desc, p.mat, f"{d[0]:g} × {d[1]:g} × {d[2]:g}mm", f"X {b[0]:g}–{b[1]:g} ; Y {b[2]:.0f}–{b[3]:.0f} ; Z {b[4]:g}–{b[5]:g}", p.role])
    rows += [["EQ1–EQ4", "4 équerres plates 40×40×2", "Acier zingué", "40 × 40 × 2mm", "Z 200, 450, 700, 950 sur V3", "F10–F13 (2:B)"],
             ["Mastic-colle MS", "MS-polymère continu", "—", "1 cartouche", "sous LM et L1–L5 (+ AP2 bas)", "4:C / 3:A"],
             ["Bande de joint", "Tescon Vana ou butyle, 50mm", "—", "≈ 2 m", "sous FM1 (400mm), FM2 (400mm), FM3 (1060mm)", "vis 5×80 à travers, patch sous chaque tête"],
             ["Paumelles", "3 de surface", "—", "—", "Z 180, 565, 950 sur FM3 et PP", "PP jeu 3mm côté FM3 (18:A, V9)"]]
    return table_pages("3.5", "Éléments de fixation", n, ["ID", "Désignation", "Matériau", "Dimensions", "Position", "Rôle"], rows, [.08, .20, .13, .15, .22, .22], fs=6.8, sub="Tasseaux, platines, bande de joint et paumelles")

# ------------------------------------------------------------------ chapitre 4
@chap("4.1", "Penderie et tiroirs", late=True)
def c41(n):
    from matplotlib.patches import Circle
    pg = Page("Penderie (coupe Y-Z à X 100mm) et tiroirs T1-T3 (coupe à X 580mm)", "4.1", n, sub="Coupes sur la penderie, tringle, niches, tiroirs, plan et frigo")
    def tringle(a):
        tr = M.TRINGLE
        a.add_patch(Circle((-tr["y"], tr["z"]), tr["diam"] / 2, fc="#888", ec="#000", lw=0.8, zorder=5))
    i1 = small_cut(pg, R1, 0, 100, "X", (-950, 100), (-100, 2100), list(range(-750, 101, 250)), list(range(0, 2001, 250)), "Y (mm)", "Z (mm)", lambda v: f"{-v:g}",
                   f"Coupe à X 100mm : penderie P (tringle Z {M.TRINGLE['z']}mm)", avant=tringle, extra=[("Tringle", (-M.TRINGLE["y"], M.TRINGLE["z"]))])
    i2 = small_cut(pg, R2, 0, 580, "X", (-950, 100), (-100, 1300), list(range(-750, 101, 250)), list(range(0, 1301, 250)), "Y (mm)", "Z (mm)", lambda v: f"{-v:g}",
                   "Coupe à X 580mm : N4, tiroirs, PT/PTa, Tv4, FRIGO")
    legende_coupes(pg, (i1, i2), "4.1", n)
    pg.triad(pg.fig.axes[0], None, [(-1, 0, "Y"), (0, 1, "Z")], 0, cote="gauche")
    pg.triad(pg.fig.axes[1], None, [(-1, 0, "Y"), (0, 1, "Z")], 0)
    pg.ast("4.1"); pg.note("ATTENTION", f"Tringle Ø{M.TRINGLE['diam']}mm abaissée à Z {M.TRINGLE['z']}mm (58,5mm de jeu sous Ta12/Ta13 grâce à M5 prolongée, 19:A). Tiroirs : jeu 13,5mm/côté pour coulisses 500mm 45kg (17:A). L2 : X 836–1238mm (D03).")
    return [pg]

@chap("4.2", "Niches et étagères", late=True)
def c42(n):
    pg = Page("Niches N1 à N4 (vue SUD) et étagères", "4.2", n, sub="Position des niches et de leurs étagères")
    rect = (0.045, 0.41, 0.66, 0.49)
    a = pg.fig.add_axes(rect); a.set_aspect("equal", adjustable="box")
    lib.draw_vue(pg, a, "SUD", pieces=set(M.PIECES) - set(M.ENVIRONNEMENT) - set(M.PLAN_DE_TRAVAIL))
    ticks(a, list(range(400, 1301, 100)), list(range(0, 951, 250)), "X (mm)", "Z (mm)")
    xw, yw = (380, 1320), (-200, 960); items, ent = [], []
    nic = [(nm, *(float(v) for v in x.split("–")), *(float(v) for v in z.split("–"))) for nm, x, z, *_ in M.NICHES]
    lib.cotes(pg, a, [(x0, x1, z0) for _, x0, x1, z0, z1 in nic], -45, -45, maxrows=3, fs=5.6)
    lib.cotes(pg, a, [(z0, z1, x1) for _, x0, x1, z0, z1 in nic], 1290, 40, horiz=False, maxrows=3, fs=5.6)
    lib.positions(a, [v for _, x0, x1, z0, z1 in nic for v in (x0, x1)], [v for _, x0, x1, z0, z1 in nic for v in (z0, z1)], tol=14, rot=0)
    for nm, x, z, *_ in M.NICHES:
        x0, x1 = (float(v) for v in x.split("–")); z0, z1 = (float(v) for v in z.split("–"))
        a.add_patch(Rectangle((x0, z0), x1 - x0, z1 - z0, fc="none", ec="#7e57a8", lw=1.0, ls="--", zorder=7))
        items.append((nm, ((x0 + x1) / 2, (z0 + z1) / 2))); ent.append((nm, f"Niche {nm} (contour violet en tirets)", n))
    for k, p in M.PIECES.items():
        if p.grp != "E": continue
        v = lib.visible("SUD", k)
        if v and xw[0] < v[0] < xw[1] and yw[0] < v[1] < yw[1]: items.append((k, v)); ent.append((k, p.desc))
    mg = lib.marge(rect, (940, 1020)); lib.clip(a, xw, yw, (mg, mg))
    lib.side_labels(pg, a, items, xl=xw[0] - 45, xr=xw[1] + 45)
    lib.legend(pg, (0.725, 0.41, 0.265, 0.49), ent, "4.2", n)
    rows = [[nm, x, z, bas, haut, g, d, ci] for nm, x, z, bas, haut, g, d, ci in M.NICHES]
    t = pg.fig.add_axes((0.04, 0.13, 0.92, 0.22)); t.set_xlim(0, 1); t.set_ylim(0, 1); t.axis("off")
    cols = ["Niche", "X", "Z intérieur", "Bas", "Haut", "Gauche", "Droite", "Cloison"]; xs = [0, .08, .22, .36, .50, .64, .78, .90]
    t.add_patch(Rectangle((0, .82), 1, .12, fc="#222", ec="none"))
    for x, c in zip(xs, cols): pg.text(t, x + .005, .88, c, color="white", fontsize=7, va="center", weight="bold")
    for i, r in enumerate(rows):
        y = .82 - .13 * (i + 1)
        if i % 2 == 0: t.add_patch(Rectangle((0, y), 1, .13, fc=lib.ALT, ec="none"))
        t.plot([0, 1], [y, y], color="#b9b9b4", lw=0.4, solid_capstyle="butt")                 # filet sous chaque ligne
        r = [r[0], f"{r[1]}mm", f"{r[2]}mm"] + list(r[3:])
        for x, v in zip(xs, r): pg.text(t, x + .005, y + .065, v, fontsize=7, va="center")
    pg.text(t, 0, 0.1, lib.u("N5 : Y 375–562,5, Z 1125–1329 ; repose sur M5 prolongée (E6 supprimée, 19:A), fermée au sud (CM6), fenêtre dans J6 (Z 1140–1314)."), fontsize=7, va="center")
    pg.ast("4.2"); pg.note("ATTENTION", "Fonds de N1/N2 sur planchers E7/E8 (V1) ; stabilité de la volée 1 sans J1, J2, J4 : à contrôler avant collage (V4).")
    return [pg]

def sapin_keys(): return [k for k, p in M.PIECES.items() if p.mat.startswith("Sapin") or p.grp in ("PL", "FM", "TQ")]

@chap("4.3", "Renforts en sapin (vue de dessus)", late=True)
def c43(n):
    pg = Page("Renforts en sapin : vue de dessus (sapin gris foncé, panneaux transparents)", "4.3", n, sub="Sections et longueurs des tasseaux de renfort"); a = pg.ax(lib.PLAN)
    sap = set(sapin_keys())
    for k, p in sorted(M.PIECES.items(), key=lambda kv: kv[1].box[5]):
        if k in M.ENVIRONNEMENT or k in ("PT", "PTa"): continue
        poly = iso.piece_poly(k)
        dark = k in sap
        a.add_patch(Polygon([(x, -y) for x, y in poly], fc="#555" if dark else "#eeeeee", ec="#222" if dark else "#aaa", lw=0.4, alpha=1.0 if dark else 0.55, zorder=3 if dark else 1))
    a.add_patch(Rectangle((-45, -950), 45, 1900, fc=lib.ORANGE, ec="#a55a00", lw=0.4, alpha=0.45, zorder=1))
    a.plot([x for x, y in M.MEZZANINE["plancher_poly"] + M.MEZZANINE["plancher_poly"][:1]], [-y for x, y in M.MEZZANINE["plancher_poly"] + M.MEZZANINE["plancher_poly"][:1]], color="#555", lw=0.6, ls=":")
    # Emprise discrète de l'évier pour situer le cadre cuisine
    lib.draw_evier(a, "DESSUS", zorder=4.2, show_robinet=True, alpha=0.38, dashed=True)
    xw, yw = (-120, 1500), (-950, 950)
    ticks(a, list(range(0, 1500, 250)), list(range(-750, 751, 250)), "X (mm)", "Y (mm)", yfmt=FMT_Y)
    pg.triad(a, (1300, 120), [(1, 0, "X"), (0, 1, "−Y")], 120)
    items, ent = [], []
    for k in ("L1", "L2", "L3", "L4", "L5", "LM", "Tm6", "FM1", "FM2", "FM3", "TQ1", "Tv1", "Tv2", "Tv3", "L7", "Tv4", "Tv5", "Tv6", "AP1", "AP2", "AP3", "AP4"):
        b = M.PIECES[k].box; d = dims3(k)
        items.append((k, ((b[0] + b[1]) / 2, -(b[2] + b[3]) / 2))); ent.append((k, f"{d[2]:g}×{d[1]:g}, L {d[0]:g}mm : {M.PIECES[k].desc}"))
    Rs = lib.rects("DESSUS", [k for k, _ in items])
    lib.cotes(pg, a, [(r[0], r[1], r[2]) for r in Rs.values()], -880, -40, minlen=100, maxrows=2, fs=5.4)
    lib.cotes(pg, a, [(r[2], r[3], r[1]) for r in Rs.values()], 1290, 40, horiz=False, minlen=100, maxrows=2, fs=5.4)
    lib.positions(a, [v for r in Rs.values() for v in r[:2]], [v for r in Rs.values() for v in r[2:]], fy=FMT_Y, tol=28, tolx=34)
    mg = lib.marge(lib.PLAN, (1620, 1900)); lib.clip(a, xw, yw, (mg, mg))
    a.set_position([0.045, 0.165, 0.66, 0.715])
    lib.side_labels(pg, a, items, xl=xw[0] - 45, xr=xw[1] + 45)
    lib.legend(pg, lib.LEG, ent, "4.3", n, note="orange : ossature du mur ; bleu pâle : évier")
    return [pg]

@chap("4.4", "Renforts : perspective depuis le sud-est", late=True)
def c44(n):
    pg = Page("Renforts : perspective depuis le sud-est (sapin et platines)", "4.4", n, sub="Position des renforts, cornière TQ1 (L réel), PL1/PL2 soudées et taquets"); a = pg.ax(lib.PLAN)
    keys = [k for k in sapin_keys() if k not in M.ENVIRONNEMENT]
    iso.draw_iso(pg, a, "SE", keys=keys + ["M8"], ossature=True, fenetres=False, mezzanine=False, zmax=2200, alpha_keys={"M8": 0.45})
    iso.triad_iso(pg, a, "SE")
    ids = iso.label_ids(pg, a, "SE", ["FM1", "FM2", "FM3", "Tm6", "TQ1", "PL1", "PL2", "L7", "Tv4", "Tv5", "Tv6", "AP1", "AP2", "AP3", "AP4", "LM", "L1", "L2", "Ta14"])
    lib.legend(pg, lib.LEG, [(k, M.PIECES[k].desc) for k in ids], "4.4", n, note="orange : ossature ; M8 transparente (TQ1 en L réel)")
    return [pg]

@chap("4.5", "Tableau des éléments")
def c45(n):
    def ligne(k):
        if k in TIROIRS:
            mat, desc, (a_, b_, c_) = TIROIRS[k]
            return [k, desc + " (indicatif)", mat, f"{a_:g} × {b_:g} × {c_:g}mm", "—", "—", "—"]
        p = M.PIECES[k]; d = dims3(k)
        if k == "J6":
            bx = [M.PIECES[j].box for j in JOUE]
            return [k, "Joue unique en gradins C6-C8", p.mat, f"{d[0]:g} × {d[1]:g} × {d[2]:g}mm", f"{bx[0][0]:g}–{bx[0][1]:g}mm", f"{min(b[2] for b in bx):.0f}–{max(b[3] for b in bx):.0f}mm", f"{min(b[4] for b in bx):g}–{max(b[5] for b in bx):g}mm"]
        return [k, p.desc, p.mat, f"{d[0]:g} × {d[1]:g} × {d[2]:g}mm", f"{p.box[0]:g}–{p.box[1]:g}mm", f"{p.box[2]:.0f}–{p.box[3]:.0f}mm", f"{p.box[4]:g}–{p.box[5]:g}mm"]
    rows, ens_de = [], {}
    for nom, desc, ids in ENSEMBLES:                       # lot D : groupé par ensemble, pas par caisson
        titre = f"§ {nom} : {desc}"; rows.append([titre] + [""] * 6); ens_de[titre] = nom
        for k in ids: rows.append(ligne(k)); ens_de[k] = nom
    out = table_pages("4.5", "Tableau des éléments", n, ["ID", "Désignation", "Matériau", "Dim. (emprise)", "X", "Y", "Z"], rows, [.08, .26, .17, .17, .10, .11, .11], fs=6.6, sub="Pièces regroupées par ensemble : matériau, dimensions et position", grp=lambda r: ens_de[r[0]])
    for i, pg in enumerate(out):
        for t in pg.texts:
            if t.get_text() in M.PIECES: lib.CTX["elem"][t.get_text()] = n + i
    return out

def evier_page(n):
    """4.6 : évier et robinet (D15 / D19, positions validées le 20/12) : dessus et coupe au droit du robinet"""
    from matplotlib.patches import Circle
    E = M.EVIER; R = E["robinet"]; kx0, kx1, ky0, ky1 = E["contour"]; cx0, cx1, cy0, cy1 = E["decoupe"]; rb = E["rainure"]
    pg = Page("Évier et robinet : position, découpe et rainure", "4.6", n, sub="Évier posé sur le plan : découpe sous le bac, rainure sous la paillasse")
    # ---- dessus
    a = pg.fig.add_axes((0.04, 0.13, 0.40, 0.75)); a.set_aspect("equal", adjustable="box")
    def rect(b, **k): a.add_patch(Rectangle((b[0], -b[3]), b[1] - b[0], b[3] - b[2], **k))
    rect(M.PIECES["PT"].box, fc="#8d9096", ec="#222", lw=0.6, zorder=2)
    for k in ("L7", "Tv4", "FRIGO"):
        rect(M.PIECES[k].box, fc="none", ec="#000", lw=0.7, ls=(0, (3, 2)), zorder=6)
    a.add_patch(Rectangle((kx0, -ky1), kx1 - kx0, ky1 - ky0, fc="#e6e6e6", ec="#000", lw=0.9, zorder=4))
    a.add_patch(Rectangle((cx0, -cy1), cx1 - cx0, cy1 - cy0, fc="white", ec="#000", lw=1.3, zorder=5))
    e = 8                                   # largeur de rainure dessinée : schématique, la cote réelle est à relever
    for r in ((cx0, -rb["y"][1], e, rb["y"][1] - rb["y"][0]), (cx1 - e, -rb["y"][1], e, rb["y"][1] - rb["y"][0]), (cx0, -rb["y"][1], cx1 - cx0, e)):
        a.add_patch(Rectangle(r[:2], r[2], r[3], fc="#bbb", ec="#000", lw=0.6, hatch="....", zorder=5))
    a.add_patch(Circle((R["x"], -R["y"]), R["socle_max"] / 2, fc="white", ec="#000", lw=0.9, zorder=6))
    a.add_patch(Circle((R["x"], -R["y"]), R["percage"] / 2, fc="#bbb", ec="#000", lw=0.6, hatch="////", zorder=7))
    pg.text(a, (cx0 + cx1) / 2, -(cy0 + cy1) / 2, "bac : découpe traversante", ha="center", va="center", fontsize=6.4, zorder=8)
    pg.text(a, (cx0 + cx1) / 2, -(rb["y"][0] + rb["y"][1]) / 2, "paillasse : à plat sur le plan\nrainure en U (largeur non à l'échelle)", ha="center", va="center", fontsize=6.0, zorder=8, bbox=dict(fc="#e6e6e6", ec="none", pad=1))
    xs = [0, 45, 75, kx0, cx0, cx1, kx1, M.PIECES["Tv4"].box[0], 600]
    segs = [(0, R["x"], -ky1), (kx1, 600, -ky1), (cx0, cx1, -ky1), (kx0, kx1, -ky1), (0, 600, -ky1)]
    for i, sg in enumerate(sorted(segs, key=lambda q: q[1] - q[0])): lib.cotes(pg, a, [sg], 100 - 24 * i, 1, minlen=10, fs=5.4)
    fr = M.PIECES["FRIGO"].box
    lib.cotes(pg, a, [(-M.PIECES["PT"].box[2], -ky0, 600), (-cy1, -cy0, 600), (-ky1, -ky0, 600), (-rb["y"][1], -rb["y"][0], 600), (-cy1, -fr[2], 600)], 625, 24, horiz=False, minlen=10, maxrows=5, fs=5.4)
    lib.positions(a, xs, [-ky1, -rb["y"][1], -fr[2], -cy0, -cy1, -ky0, -M.PIECES["PT"].box[2], -R["y"]], fy=FMT_Y, tol=30, tolx=30, rot=90)
    a.set_xlim(-230, 800); a.set_ylim(-300, 1000)
    pg.text(a, 0.5, 1.02, "vue de dessus (cloison SDB en haut) ; en tirets : L7, Tv4 et frigo sous le plan", transform=a.transAxes, ha="center", fontsize=7, weight="bold")
    items = [("PT", (585, 700)), ("L7", (22, 520)), ("Tv4", (586, 220)), ("FRIGO", (330, 100)), ("EVIER", (kx0 + 6, 300)), ("ROBINET", (R["x"], -R["y"]))]
    lib.side_labels(pg, a, items, xl=-100)
    pg.triad(a, None, [(1, 0, "X"), (0, 1, "−Y")], 0, cote="gauche")
    # ---- coupe au droit du robinet (plan Y = axe du bac)
    b = pg.fig.add_axes((0.47, 0.13, 0.32, 0.75)); b.set_aspect("equal", adjustable="box")
    yc = R["y"]
    for k, bx in lib.cut_rects(1, yc):
        b.add_patch(Rectangle((bx[0], bx[4]), bx[1] - bx[0], bx[5] - bx[4], fc=M.GROUPES[M.PIECES[k].grp][0], ec="#000", lw=0.7, hatch="////", zorder=3))
    z0, z1 = E["bac_z"]
    b.add_patch(Rectangle((cx0, z0), cx1 - cx0, 900 - z0, fc="white", ec="#000", lw=1.0, zorder=4))
    b.plot([kx0, kx1], [900, 900], color="#000", lw=2.0, zorder=5)
    b.add_patch(Rectangle((R["x"] - 12, 900), 24, R["hauteur"], fc="white", ec="#000", lw=0.8, zorder=5))
    b.plot([0, 0], [540, 1700], color="#000", lw=1.6, zorder=4)
    zf = M.FENETRES["Fen-C"][2]
    b.plot([0, 420], [zf, zf + 0.84 * 420], color="#3b8aa3", lw=1.0, ls=(0, (4, 2)), zorder=4)
    b.plot([0, 420], [900 + 302, 900 + 302 + 0.84 * 420], color="#444", lw=0.7, ls=":", zorder=4)
    b.add_patch(Rectangle((-110, zf), 110, M.FENETRES["Fen-C"][3] - zf, fc=lib.BLEU, ec="#3b8aa3", lw=0.6, zorder=2))
    pg.label(b, "ouvrant de Fen-C à 50°", (330, zf + 0.84 * 330), (470, 1540), fs=6.2)
    pg.label(b, "limite du robinet : h ≤ 302 + 0,84·x", (250, 900 + 302 + 0.84 * 250), (470, 1400), fs=6.2)
    pg.label(b, "robinet (enveloppe 300, bec non dessiné)", (R["x"], 1100), (330, 1190), fs=6.2)
    pg.label(b, "bac : dessous ≈ Z 650", ((cx0 + cx1) / 2, z0 + 40), (335, 715), fs=6.2)
    pg.label(b, "mur (X = 0)", (0, 1650), (90, 1660), fs=6.2)
    for i, sg in enumerate(sorted([(0, R["x"], 882), (kx1, 600, 882), (cx0, cx1, 882), (kx0, kx1, 882)], key=lambda q: q[1] - q[0])): lib.cotes(pg, b, [sg], 622 - 22 * i, 1, minlen=10, fs=5.4)
    dim(pg, b, (640, z0), (640, 900), 0, f"{E['bac_profondeur']}", fs=5.8, horiz=False)
    dim(pg, b, (150, 900), (150, 900 + R["hauteur"]), 0, f"{R['hauteur']}", fs=5.8, horiz=False)
    dim(pg, b, (-60, 900), (-60, zf), 0, f"{zf - 900:g}", fs=5.8, horiz=False)
    b.set_xlim(-130, 700); b.set_ylim(510, 1700)
    b.set_xticks([0, 75, 122, 548, 600]); b.set_yticks([650, 882, 900, 1222]); b.tick_params(labelsize=5.4)
    b.set_xlabel("X (mm)", fontsize=6.5); b.set_ylabel("Z (mm)", fontsize=6.5)
    pg.text(b, 0.5, 1.02, f"coupe à Y = {yc:g} (axe du bac et du robinet)", transform=b.transAxes, ha="center", fontsize=7, weight="bold")
    pg.triad(b, None, [(1, 0, "X"), (0, 1, "Z")], 0)
    ent = [("PT", M.PIECES["PT"].desc), ("L7", M.PIECES["L7"].desc), ("Tv4", M.PIECES["Tv4"].desc), ("FRIGO", "Frigo Beldeko 595 × 545 × 818mm"),
           ("EVIER", "Évier 757 × 450mm, bac 437 / paillasse 320"), ("ROBINET", "Robinet, 300mm de haut")]
    lib.legend(pg, (0.80, 0.34, 0.19, 0.54), ent, "4.6", n, note="rainure : largeur et profondeur à relever", xn=0.34)
    pg.note("INFO", f"Évier à 40mm de la cloison SDB et du chant avant. Ouvrant Fen-C ép. {M.FENETRES_OUVRANT_EP['Fen-C']}mm vérifié IRL (passage OK). Découpe du bac : contour −12mm/côté.")
    return pg

def cadre_cuisine_page(n):
    """4.6 (p.2) : cadre autoportant cuisine isolé — vue EST + perspective NE (PT, FRIGO et EVIER en repère)"""
    pg = Page("Cadre autoportant cuisine : AP1–AP4, Tv4–Tv6, L7", "4.6", n, sub="Structure sapin 27×45 isolée (3:A) — PT en pointillés, frigo et évier visibles")
    cadre = ["L7", "Tv4", "Tv5", "Tv6", "AP1", "AP2", "AP3", "AP4"]
    # ---- gauche : vue EST du cadre isolé
    a = pg.fig.add_axes((0.055, 0.16, 0.39, 0.70)); a.set_aspect("equal", adjustable="box")
    lib.draw_vue(pg, a, "EST", pieces=set(cadre), evier=True)
    # contours pointillés de PT, FRIGO et CL2 pour le contexte sans masquer le cadre
    for k_, ec_, ls_, fc_ in (("PT", "#222", (0, (4, 2)), "none"), ("FRIGO", "#666", (0, (2, 2)), "#efefef")):
        b = M.PIECES[k_].box
        a.add_patch(Rectangle((-b[3], b[4]), b[3] - b[2], b[5] - b[4], fc=fc_, ec=ec_, lw=0.75, ls=ls_, alpha=0.55 if k_ == "FRIGO" else 1.0, zorder=1.8))
    fr = M.PIECES["FRIGO"].box
    pg.text(a, -(fr[2] + fr[3]) / 2, 420, "FRIGO\n595×818\n(niche 600)", fontsize=5.3, ha="center", va="center", color="#444", zorder=3)
    dim(pg, a, (-250, 120), (350, 120), 0, "600", fs=5.8)
    dim(pg, a, (-300, -65), (920, -65), 0, "1220", fs=5.8)
    dim(pg, a, (965, 0), (965, 837), 0, "837", fs=5.4, horiz=False)
    dim(pg, a, (965, 837), (965, 882), 25, "45", fs=5.0, horiz=False)
    dim(pg, a, (-210, 818), (-210, 837), -20, "19", fs=5.0, horiz=False)
    ticks(a, [-300, 0, 250, 350, 600, 920], [0, 250, 650, 818, 837, 855, 882, 900, 1200], "Y (mm) : salon à gauche, SDB à droite", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    lib.positions(a, [-300, -250, 350, 893, 920], [0, 818, 837, 855, 882, 900], fx=lambda v: f"{-v:g}", tol=28, tolx=48)
    lib.clip(a, (-420, 1020), (-110, 1260), (140, 140))
    items_e = []
    for k in cadre:
        b = M.PIECES[k].box; items_e.append((k, (-(b[2] + b[3]) / 2, (b[4] + b[5]) / 2)))
    lib.side_labels(pg, a, items_e, xl=-460, xr=1080, mid=250, fs=5.6)
    pg.text(a, 0.5, 1.02, "vue EST isolée (PT et frigo en pointillés, évier en bleu)", transform=a.transAxes, ha="center", fontsize=6.9, weight="bold")
    pg.triad(a, None, [(-1, 0, "Y"), (0, 1, "Z")], 0, cote="gauche")
    # ---- droite : perspective NE du cadre isolé
    b_ax = pg.fig.add_axes((0.475, 0.16, 0.30, 0.70)); b_ax.set_aspect("equal", adjustable="box"); b_ax.axis("off")
    iso.draw_iso(pg, b_ax, "NE", keys=cadre, color_mode="bois", ossature=True, fenetres=False, mezzanine=False, ylim=(-960, 360), zmax=1260, evier=True)
    # silhouette pointillée du plan PT et du frigo en perspective NE
    pt = M.PIECES["PT"].box
    b_ax.add_patch(Polygon([iso.proj("NE", x, y, pt[5]) for x, y in ((0, -920), (600, -920), (600, 300), (450, 300), (450, 250), (0, 250))],
                           fc="#d9e0e8", ec="#333", lw=0.7, ls="--", alpha=0.22, zorder=3.4))
    iso.solid(b_ax, "NE", [(fr[0], fr[2]), (fr[1], fr[2]), (fr[1], fr[3]), (fr[0], fr[3])], 0, fr[5], "#d8d8d8", ec="#555", lw=0.45, z=1.8, alpha=0.35)
    iso.triad_iso(pg, b_ax, "NE")
    iso.label_ids(pg, b_ax, "NE", cadre + ["FRIGO"])
    pg.text(b_ax, 0.5, 1.02, "perspective NE (depuis la cuisine)", transform=b_ax.transAxes, ha="center", fontsize=6.9, weight="bold")
    # ---- légende à droite
    ent = [(k, M.PIECES[k].desc) for k in cadre] + [("FRIGO", "Frigo 595×545×818 (jeu 19mm sous Tv4)"), ("EVIER", "Évier 757×450 (bac Z 650–882)")]
    lib.legend(pg, (0.785, 0.24, 0.205, 0.62), ent, "4.6", n, note="cadre sapin 27×45 autoportant (3:A)", xn=0.28)
    pg.note("INFO", "AP1/AP2/AP3 (Z 0–837) portent Tv4 sur chant (Z 837–882) ; AP4 (Z 0–855) reprend L7 côté SDB ; Tv5 (X 435–462) reprend le retour. Niche frigo : 600mm (Y −350 → 250), jeu ≥ 19mm sous Tv4.")
    return pg

@chap("4.6", "Plan de travail", late=True)
def c46(n):
    pg = Page("Plan de travail et ses appuis : dessus et vue EST", "4.6", n, sub="Plan de travail, appuis, évier et jeu au-dessus du frigo")
    seen = []
    def pointilles(a, k, r):
        a.add_patch(Rectangle((r[0], r[2]), r[1] - r[0], r[3] - r[2], fc="none", ec="#000", lw=0.7, ls=(0, (3, 2)), zorder=6))
    a = pg.fig.add_axes((0.045, 0.13, 0.27, 0.75)); a.set_aspect("equal", adjustable="box")
    lib.draw_dessus(pg, a, evier=True)
    ticks(a, list(range(0, 801, 200)), list(range(-400, 1101, 200)), "X (mm)", "Y (mm) : mezzanine en haut", yfmt=FMT_Y)
    pg.text(a, 0.5, 1.02, "vue de dessus", transform=a.transAxes, ha="center", fontsize=7.5, weight="bold")
    items = []
    for k in ("PT", "PTa", "L7", "Tv4", "Tv6", "AP2", "FRIGO", "Ta14", "J6"):
        x0, x1, y0, y1, *_ = M.PIECES[k].box; p = lib.visible("DESSUS", k)
        if p is None:
            r = (x0, x1, max(-y1, -400), min(-y0, 1100)); pointilles(a, k, r); p = ((r[0] + r[1]) / 2, r[2] + (r[3] - r[2]) * 0.3)
        items.append((k, p)); seen.append(k)
    E = M.EVIER; items.append(("EVIER", ((E["decoupe"][0] + E["decoupe"][1]) / 2, -(E["decoupe"][2] + E["decoupe"][3]) / 2)))
    Rd = lib.rects("DESSUS", ("PT", "PTa", "L7", "Tv4", "Tv6"))
    lib.cotes(pg, a, [(r[0], r[1], r[2]) for r in Rd.values()], -330, -35, minlen=40, maxrows=3, fs=5.4)
    lib.cotes(pg, a, [(max(r[2], -400), min(r[3], 1100), r[1]) for r in Rd.values()], 650, 45, horiz=False, minlen=40, maxrows=3, fs=5.4)
    lib.positions(a, [v for r in Rd.values() for v in r[:2]], [v for r in Rd.values() for v in r[2:]], fy=FMT_Y, tol=25, tolx=80, rot=0)
    lib.clip(a, (-100, 800), (-400, 1100), (230, 0))
    lib.side_labels(pg, a, items, xl=-160)
    b = pg.fig.add_axes((0.365, 0.13, 0.385, 0.75)); b.set_aspect("equal", adjustable="box")
    lib.draw_vue(pg, b, "EST", pieces=set(M.PIECES) - {"CT1", "CT2", "CT3"}, evier=True)
    ticks(b, list(range(-400, 1001, 200)), list(range(0, 1501, 250)), "Y (mm)", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    pg.text(b, 0.5, 1.02, "vue EST (salon à gauche, mezzanine à droite)", transform=b.transAxes, ha="center", fontsize=7.5, weight="bold")
    items = []
    for k in ("PT", "L7", "Tv4", "Tv5", "Tv6", "AP1", "AP2", "AP3", "AP4", "FRIGO", "CL2"):
        h0, h1, z0, z1 = lib.box_rect("EST", M.PIECES[k].box); h0, h1 = max(h0, -400), min(h1, 1000); p = lib.visible("EST", k)
        if p is None: pointilles(b, k, (h0, h1, z0, z1))
        items.append((k, ((h0 + h1) / 2, (z0 + z1) / 2) if p is None or not -400 < p[0] < 1000 else p)); seen.append(k)
    items.append(("EVIER", (-(E["contour"][2] + E["contour"][3]) / 2, 906)))
    Re = lib.rects("EST", ("PT", "L7", "Tv4", "FRIGO", "CL2"))
    lib.cotes(pg, b, [(max(Re[k][0], -400), min(Re[k][1], 1000), 900) for k in ("PT", "L7", "Tv4", "FRIGO")], 1250, 45, minlen=40, maxrows=3, fs=5.4)
    lib.cotes(pg, b, [(Re[k][2], Re[k][3], Re[k][1]) for k in ("FRIGO", "CL2")], 420, 45, horiz=False, minlen=40, maxrows=2, fs=5.4)
    lib.positions(b, [v for r in Re.values() for v in (max(r[0], -400), min(r[1], 1000))], [0] + [v for r in Re.values() for v in r[2:]], tol=45, tolx=85, fx=lambda v: f"{-v:g}", rot=0)
    lib.clip(b, (-400, 1000), (-60, 1500), (0, 320))
    lib.side_labels(pg, b, items, xr=1070)
    ent = [(k, M.PIECES[k].desc) for k in M.PIECES if k in seen] + [("EVIER", "Évier 757×450 (bac + robinet)")]
    lib.legend(pg, (0.765, 0.36, 0.22, 0.52), ent, "4.6", n, note="tirets : cachée ; bleu pâle : évier")
    pg.triad(a, None, [(1, 0, "X"), (0, 1, "−Y")], 0, cote="gauche")
    pg.triad(b, None, [(-1, 0, "Y"), (0, 1, "Z")], 0)
    pg.ast("4.6"); pg.note("ATTENTION", "Jeu frigo : 64mm sous PT, 19mm sous Tv4 (sur chant). Voir page suivante : vue isolée du cadre autoportant AP1–AP4 / Tv4–Tv6 / L7.")
    rows = []
    for k in ("PT", "PTa", "L7", "Tv4", "Tv5", "Tv6", "AP1", "AP2", "AP3", "AP4", "Ta14", "FRIGO"):
        p = M.PIECES[k]; d = dims3(k); rows.append([k, p.desc, p.mat, f"{d[0]:g} × {d[1]:g} × {d[2]:g}mm", p.role])
    E = M.EVIER; R = E["robinet"]
    rows += [["EVIER", "Évier (bac + paillasse), posé sur le plan", "—", f"{E['contour'][3] - E['contour'][2]:g} × {E['contour'][1] - E['contour'][0]:g} × {E['bac_profondeur']:g}mm", "Bac côté cloison SDB, paillasse côté frigo ; hors liste des pièces"],
             ["ROBINET", "Robinet col de cygne", "—", f"ø{R['percage']:g} × {R['hauteur']:g}mm de haut", "Sur le plan, entre l'évier et le mur"]]
    pf = cadre_cuisine_page(n + 1)
    pe = evier_page(n + 2)
    tp = table_pages("4.6", "Plan de travail : pièces et appuis", n + 3, ["ID", "Désignation", "Matériau", "Dimensions", "Rôle"], rows, [.07, .24, .20, .17, .32], fs=7, sub="Dimensions et rôle de chaque pièce du plan")
    for i, g in enumerate(tp):
        for t in g.texts:
            if t.get_text() in ("EVIER", "ROBINET"): lib.CTX["elem"][t.get_text()] = n + 3 + i
    return [pg, pf, pe] + tp

@chap("4.7", "Meuble cuisine (OUVERT)")
def c47(n):
    zones = [["Escalier", "223 → 300mm", "Tv6 sur CL2 ; pied AP2 sous Tv4 (interstice 250 → 300) ; J8, J9, E3-E5, M4, PTa au-dessus", "aucune"],
             ["Frigo", "−345 → 250mm", "frigo Beldeko 595 × 545 × 818mm, jeu 64mm sous le plan, 19mm sous Tv4 (sur chant)", "Fen-C dès Y −195"],
             ["Meuble / évier", "−920 → −350mm (570mm)", "libre de Z 0 à 882 ; cavité vide derrière, MC2 en bout ; bac de l'évier de Z 650 à 882 (Y −868 → −455)", "Fen-C, appui Z 1222"]]
    kc = [["KC1", "TRANCHÉ 17/12, positions validées 20/12 — évier 757 × 450 acheté, bac de 437 côté cloison SDB (jeu 40), paillasse de 320 côté frigo ; découpe sous le bac seulement, rainure sous la paillasse ; voir 4.6"],
          ["KC2", "TRANCHÉ 17/12 — Fen-C ouvrante limitée à 50°, sans tablette ni store ; robinet col de cygne à vérifier avant achat (V26)"],
          ["KC3", "TRANCHÉ 18/12 + 3:A — cadre sapin 27×45 autoportant modélisé (AP1, AP3, AP4 sous L7, Tv5 sous J8/J9)"],
          ["KC4", "TRANCHÉ 18/12 — façade à deux portes (ni tiroirs ni ouvert) ; 4 charnières à acheter (aucune en stock)"], ["KC5", "RÉGLÉ 3:A — AP1 modélisé à Y −377→−350 (niche frigo 600mm)"],
          ["KC6", "Crédence : matériau, hauteur, étanchéité"], ["KC7", "TRANCHÉ 17/12 — eau et évacuation par le bas de la cloison SDB (double paroi de 50, CP 5, renforts non repérés) ; plomberie et électricité hors dossier"]]
    p1 = table_pages("4.7", "Meuble cuisine : zones sous le plan", n, ["Zone", "Y", "Sous le plan", "Fenêtre au-dessus"], zones, [.14, .16, .50, .20], fs=7.5, ast="4.7", sub="Trois zones sous le plan de travail")
    p2 = table_pages("4.7", "Meuble cuisine : décisions (KC1 à KC7)", n + 1, ["Réf.", "État / question"], kc, [.08, .92], fs=7.5, sub="Suivi du meuble cuisine",
                     note=("INFO", "Cadre sapin 27×45 modélisé (AP1, AP3, AP4, Tv5 — 3:A) ; restent ouverts KC6 (crédence), languette évier, référence robinet et 4 charnières des 2 portes."))
    return p1 + p2

# ------------------------------------------------------------------ chapitre 5 : débit et calepinage
KERF = 4
FORMATS = {"CP Twin Okoumé CTBX 18": (2500, 1220)}; DEFAULT_FMT = (2500, 1220)

def panel_pieces():
    out = collections.defaultdict(list)
    for k, p in M.PIECES.items():
        if not (p.mat.startswith("CP") or p.mat in ("P9", "P6")): continue
        if k == "PTa" or k in ZONES: continue
        if k in M.OBLIQUES:
            xs = [x for x, y in iso.piece_poly(k)]; ys = [y for x, y in iso.piece_poly(k)]
            d = sorted((max(xs) - min(xs), max(ys) - min(ys), p.box[5] - p.box[4]), reverse=True)
        elif k == "PT":
            d = sorted((600, 1220, 18), reverse=True)           # PT + PTa en une seule pièce en L (emprise)
        else: d = dims3(k)
        out[p.mat].append((k if k != "PT" else "PT+PTa", d[0], d[1]))
    for k, mat, desc, (a, b, c) in M.tiroirs():
        out["CP 12" if mat == "CP 12 (hyp.)" else mat].append((k, max(a, b), min(a, b)))
    return out

def shelf(pieces, fmt):
    """rangées avec essai de rotation 90° pour optimiser la mise en panneau"""
    Lp, Wp = fmt; panels = []; big = []
    # Pré-rotation : on choisit l'orientation (L, W) qui tient dans fmt, en privilégiant W <= Wp et la plus petite hauteur si elle reste <= Wp
    norm = []
    for k, L, W in pieces:
        if L <= Lp and W <= Wp: norm.append((k, L, W, False))
        elif W <= Lp and L <= Wp: norm.append((k, W, L, True))
        else: big.append(k)
    for k, L, W, rot0 in sorted(norm, key=lambda t: (-t[2], -t[1])):
        cands = [(L, W, rot0)]
        if W != L and W <= Lp and L <= Wp: cands.append((W, L, not rot0))
        placed = False
        for pn in panels:
            for Lc, Wc, rc in cands:
                for row in pn["rows"]:
                    if Wc <= row["h"] and row["x"] + Lc <= Lp:
                        pn["items"].append((k, row["x"], row["y"], Lc, Wc)); row["x"] += Lc + KERF; placed = True; break
                if placed: break
            if placed: break
            for Lc, Wc, rc in sorted(cands, key=lambda t: t[1]):
                if pn["y"] + Wc <= Wp:
                    row = {"y": pn["y"], "h": Wc, "x": 0}; pn["rows"].append(row); pn["y"] += Wc + KERF
                    pn["items"].append((k, 0, row["y"], Lc, Wc)); row["x"] = Lc + KERF; placed = True; break
            if placed: break
        if not placed:
            Lc, Wc, _ = sorted(cands, key=lambda t: (0 if t[1] <= Wp and t[0] <= Lp else 1, -t[0]))[0]
            pn = {"rows": [], "items": [], "y": 0}; row = {"y": 0, "h": Wc, "x": Lc + KERF}; pn["rows"].append(row); pn["y"] = Wc + KERF
            pn["items"].append((k, 0, 0, Lc, Wc)); panels.append(pn)
    return panels, big

def tasseaux():
    g = collections.defaultdict(list)
    for k, p in M.PIECES.items():
        if not p.mat.startswith("Sapin"): continue
        d = dims3(k); sec = f"{max(d[2], d[1]):g}×{min(d[2], d[1]):g}" if False else None
        a_, b_ = sorted((d[1], d[2]), reverse=True)
        sect = {(27, 45): "27×45", (45, 27): "27×45", (30, 27): "27×30", (27, 27): "27×27", (84, 27): "27×84", (70, 27): "27×70", (18, 18): "18×18"}.get((round(a_), round(b_)), f"{b_:g}×{a_:g}")
        g[sect].append((k, d[0]))
    return g

def ffd(items, L=2400):
    bars = []
    for k, l in sorted(items, key=lambda t: -t[1]):
        for b in bars:
            if b["used"] + l + KERF <= L: b["items"].append((k, l)); b["used"] += l + KERF; break
        else: bars.append({"items": [(k, l)], "used": l + KERF})
    return bars

@chap("5.1", "Récapitulatif du débit")
def c51(n):
    rows = []
    for mat, items in panel_pieces().items():
        if mat == "CP Twin Okoumé CTBX 18":
            items_ext = list(items) + [("Plan rés.1", 760, 500), ("Plan rés.2", 1000, 450)]
            fmt = FORMATS[mat]; panels, big = shelf(items_ext, fmt)
            surf = sum(L * W for k, L, W in items_ext) / 1e6; tot = len(panels) * fmt[0] * fmt[1] / 1e6
            rows.append([mat, f"{fmt[0]} × {fmt[1]}mm", f"{len(items)} (+2 rés.)", f"{surf:.2f} m²", len(panels), f"{tot - surf:.2f} m² ({(tot - surf) / tot * 100:.0f} %)", ", ".join(big)])
            continue
        fmt = FORMATS.get(mat, DEFAULT_FMT); panels, big = shelf(items, fmt)
        surf = sum(L * W for k, L, W in items) / 1e6; tot = len(panels) * fmt[0] * fmt[1] / 1e6
        rows.append([mat, f"{fmt[0]} × {fmt[1]}mm", len(items), f"{surf:.2f} m²", len(panels), f"{tot - surf:.2f} m² ({(tot - surf) / tot * 100:.0f} %)" if tot else "", ", ".join(big)])
    t1 = table_pages("5.1", "Débit : panneaux (trait de scie 4mm, rotation 90°)", n, ["Panneau", "Format", "Pièces", "Surface", "Panneaux", "Chute", "Trop grandes"], rows, [.20, .12, .10, .10, .09, .22, .17], fs=7.0, sub="Nombre de panneaux et chutes (sens du fil non bloquant sauf finition)",
                     note=("CONSEIL", "Vérifier le sens du fil avant débit sur les pièces visibles (marches, façades, plan). Chute FM1/FM2 : délignage possible dans un tasseau 27mm standard pour éviter des barres larges peu exploitées."))
    rows2 = []
    for sect, items in tasseaux().items():
        bars = ffd(items); tl = sum(l for k, l in items) / 1000
        rows2.append([f"Sapin {sect}", len(items), f"{tl:.2f} m", len(bars), f"{len(bars) * 2.4 - tl:.2f} m"])
    rows2 += [["Platines acier 40×3 (PL1/PL2)", 2, "0,5 m", "1 barre de 500mm", "—"],
              ["Cornière acier 40×40×3 (TQ1)", 1, "0,39 m", "1 barre de 400mm", "—"]]
    t2 = table_pages("5.1", "Débit : tasseaux et acier (barres sapin 2400mm, trait 4mm)", n + len(t1), ["Section", "Pièces", "Longueur utile", "Barres", "Chute"], rows2, [.34, .10, .20, .20, .16], fs=7.1, sub="Barres nécessaires par section")
    tot = collections.Counter()
    for r, v, q, e, c, nt in M.FIXATIONS: tot[v] += q
    rows3 = [[f"Fixation {v}", str(q), "selon tableau 3.4"] for v, q in tot.items()] + [
        ["Vis taquets, caissons, façades & équerres", "≈ 130 (marge)", "4×30 / 4×40 / 3,5×30 (dont plat V3 des 4 équerres)"],
        ["Mastic-colle MS-polymère", "1–2 cartouches", "lisses au sol LM, L1–L5 (4:C) + pied AP2 bas (3:A)"],
        ["Bande de joint Tescon Vana / butyle", "1 rouleau (≥ 2,5 m)", "largeur 50mm ; sous FM1, FM2, FM3 + patchs étanches"],
        ["Colle bois D3 (intérieure)", "1 bidon 500–750 ml", "assemblages caissons, marches, taquets"],
        ["Colle PU (polyuréthane)", "1 cartouche / flacon", "liaison PTa/M4, collage bois/métal si besoin"],
        ["Silicone sanitaire (translucide/blanc)", "1 cartouche", "joint périphérique évier et crédence"],
        ["Coulisses à billes 500mm sortie totale 45kg", "3 paires", "ép. 12,7mm, H 45mm (type KA4532 / DZ3832 / Emuca Silver 45 ; jeu 13,5mm/côté, 17:A)"],
        ["Tringle penderie Ø25mm + 2 supports", "1 tube L 408mm + 2 brides", "Z 1015mm, Y 620mm (58,5mm libres sous Ta12/Ta13)"],
        ["Poignées / loquets PP & T1–T3", "4 ens.", "porte penderie + 3 tiroirs (au choix)"],
        ["Charnières meuble cuisine (2 portes)", "4 charnières", "aucune en stock (D16) — à acheter"],
        ["Bande de chant thermocollante", "1 rouleau (≥ 10 m)", "chants visibles CP (marches, étagères, façades)"],
        ["Finition plan (huile dure / époxy / PU)", "1 L env.", "imprégnation chants découpe évier + 2–3 couches (V19, V22)"]]
    t3 = table_pages("5.1", "Fournitures et quincaillerie complètes", n + len(t1) + len(t2), ["Fourniture", "Quantité", "Remarque / usage"], rows3, [.35, .18, .47], fs=6.6, sub="Visserie, quincaillerie, étanchéité et finitions",
                     note=("CONSEIL", "Plan : panneau LM réf. 65508716 (2500 × 1220 × 18mm) ; les deux autres plans réservés (500 × 760 et 450 × 1000mm) tiennent sur le même panneau grâce à la rotation 90°."))
    outils = [["Scie circulaire plongeante + rail", "débit propre des panneaux CP, coupes droites et obliques 7,68°"],
              ["Scie sauteuse (lame fine bois)", "découpe bac d'évier, échancrures J6/PS/CL2/M5, angles arrondis"],
              ["Défonceuse (ou fraise à rainer)", "rainure en U sous paillasse d'évier, arrondis/chants"],
              ["Perceuse-visseuse + forets", "Ø2,0 / 2,5 / 3,5 / 4,5mm + fraise à ébavurer + scie cloche Ø35mm (robinet)"],
              ["Serre-joints (grands + petits)", "≥ 4 serre-joints 600–1200mm + sangles pour collage caissons"],
              ["Équerre, fausse équerre, niveau, mètre", "traçage nez oblique 7,68°/82,32° et aplomb de la pose"],
              ["Métal : scie / meuleuse + poste à souder", "cornière TQ1 40×40×3 + platines PL1/PL2 soudées (16:C) + forets HSS Ø4,5mm"],
              ["Finition : ponceuse, abrasifs 80–240, pinceau", "préparation chants, imprégnation évier, pistolet à cartouche"]]
    to = table_pages("5.1", "Outillage requis", n + len(t1) + len(t2) + len(t3), ["Outil", "Usage principal"], outils, [.34, .66], fs=7.0, sub="Matériel de coupe, perçage, collage et finition")
    E = M.EVIER; R = E["robinet"]; kx0, kx1, ky0, ky1 = E["contour"]; cx0, cx1, cy0, cy1 = E["decoupe"]; rb = E["rainure"]
    pt = M.PIECES["PT"].box
    rows4 = [["Évier (contour, repère)", f"X {kx0:g} → {kx1:g} ; Y {ky0:g} → {ky1:g}", f"{kx1 - kx0:g} × {ky1 - ky0:g}mm", f"jeu {ky0 - pt[2]:g}mm avec la cloison SDB (Y {pt[2]:g}), {pt[1] - kx1:g}mm avec le chant avant du plan"],
             ["Découpe du bac (traversante)", f"X {cx0:g} → {cx1:g} ; Y {cy0:g} → {cy1:g}", f"{cx1 - cx0:g} × {cy1 - cy0:g}mm", f"contour moins {E['appui']}mm par côté ; angles : rayon à relever ; {pt[1] - cx1:g}mm du chant avant"],
             ["Rainure de la paillasse (en U, 3 côtés)", f"X {rb['x'][0]:g} et {rb['x'][1]:g} ; Y {rb['y'][0]:g} → {rb['y'][1]:g}", f"{rb['y'][1] - rb['y'][0]:g}mm de long", f"bord extérieur sur la ligne de découpe ; largeur : {rb['largeur']} ; profondeur : {rb['profondeur']}"],
             ["Perçage du robinet", f"X {R['x']:g} ; Y {R['y']:g}", f"ø{R['percage']:g}mm", f"axe du bac ; socle ≤ ø{R['socle_max']:g}, fixation sous le plan ≤ ø{R['dessous_max']:g} (L7 à X {M.PIECES['L7'].box[1]:g})"]]
    t4 = table_pages("5.1", f"Découpes dans le plan de travail ({M.PIECES['PT'].mat})", n + len(t1) + len(t2) + len(t3) + len(to), ["Découpe", "Position (repère du modèle)", "Dimensions", "Remarques"], rows4, [.22, .26, .14, .38], fs=7.0,
                     sub="Évier et robinet : à tracer depuis la face de la cloison SDB et le chant avant du plan",
                     note=("ATTENTION", "Imprégner à cœur les chants de la découpe, de la rainure et du perçage avant la pose de l'évier (V19) ; silicone sous le rebord."))
    return t1 + t2 + t3 + to + t4

@chap("5.2", "Calepinage des panneaux")
def c52(n):
    pages = []; blocks = []
    for mat, items in panel_pieces().items():
        if mat == "CP Twin Okoumé CTBX 18":
            items = list(items) + [("Plan rés.1", 760, 500), ("Plan rés.2", 1000, 450)]
        fmt = FORMATS.get(mat, DEFAULT_FMT); panels, big = shelf(items, fmt)
        for i, pn in enumerate(panels): blocks.append((mat, fmt, i + 1, len(panels), pn))
    for j in range(0, len(blocks), 2):
        pg = Page("Calepinage des panneaux (rotation 90° optimisée)", "5.2", n + j // 2, sub="Placement réel : L de PT+PTa, découpe évier, coupes obliques et fenêtre N5")
        for i, (mat, fmt, idx, tot, pn) in enumerate(blocks[j:j + 2]):
            a = pg.fig.add_axes((0.05, 0.13 + (1 - i) * 0.375, 0.90, 0.33))
            a.set_xlim(-50, fmt[0] + 50); a.set_ylim(fmt[1] + 60, -80); a.set_aspect("equal", adjustable="box"); a.axis("off")
            a.add_patch(Rectangle((0, 0), fmt[0], fmt[1], fc="white", ec="#222", lw=0.8))
            for k, x, y, L, W in pn["items"]:
                hyp = "(hyp" in mat or (k[:1] == "T" and "-" in k)
                if k == "J6":                              # contour réel en gradins + fenêtre N5
                    bx = [M.PIECES[j_].box for j_ in JOUE]; z0 = min(b[4] for b in bx); y0 = min(b[2] for b in bx)
                    a.add_patch(Rectangle((x, y), L, W, fc="none", ec="#999", lw=0.4, ls=":"))
                    Z = sorted({b[i_] for b in bx for i_ in (4, 5)}); haut, bas = [], []
                    for za, zb in zip(Z, Z[1:]):
                        act = [b for b in bx if b[4] <= za and b[5] >= zb]
                        lo, hi = min(b[2] for b in act) - y0, max(b[3] for b in act) - y0
                        bas += [(x + za - z0, y + lo), (x + zb - z0, y + lo)]; haut += [(x + za - z0, y + hi), (x + zb - z0, y + hi)]
                    a.add_patch(Polygon(bas + haut[::-1], fc="#e6e6e6", ec="#333", lw=0.7))
                    wy0, wy1 = M.PIECES["CM7"].box[3] + 15, M.PIECES["CM6"].box[2] - 15
                    wz0, wz1 = M.PIECES["M5"].box[5] + 15, M.PIECES["M6"].box[4] - 15
                    a.add_patch(Rectangle((x + wz0 - z0, y + wy0 - y0), wz1 - wz0, wy1 - wy0, fc="white", ec="#c0504d", lw=0.6))
                    pg.text(a, x + L * 0.65, y + W * 0.3, f"J6 gradins + N5\n({L:g}×{W:g})", fontsize=5.3, ha="center", va="center")
                    continue
                if k == "PT+PTa":                          # vrai L + découpe évier + rainure U + robinet (orienté L=600, W=1220)
                    rot = (W > L)
                    def pt_xy(mx, my):
                        return (x + mx, y + (my + 920)) if rot else (x + (my + 920), y + mx)
                    pts = [pt_xy(0, -920), pt_xy(600, -920), pt_xy(600, 300), pt_xy(450, 300), pt_xy(450, 250), pt_xy(0, 250)]
                    a.add_patch(Rectangle((x, y), L, W, fc="none", ec="#999", lw=0.4, ls=":"))
                    a.add_patch(Polygon(pts, fc="#e6e6e6", ec="#222", lw=0.8))
                    cx0, cx1, cy0, cy1 = M.EVIER["decoupe"]
                    dp = [pt_xy(cx0, cy0), pt_xy(cx1, cy0), pt_xy(cx1, cy1), pt_xy(cx0, cy1)]
                    a.add_patch(Polygon(dp, fc="white", ec="#c0504d", lw=0.7))
                    rb = M.EVIER["rainure"]
                    for a1, a2 in ((pt_xy(rb["x"][0], rb["y"][0]), pt_xy(rb["x"][0], rb["y"][1])),
                                   (pt_xy(rb["x"][1], rb["y"][0]), pt_xy(rb["x"][1], rb["y"][1])),
                                   (pt_xy(rb["x"][0], rb["y"][1]), pt_xy(rb["x"][1], rb["y"][1]))):
                        a.plot([a1[0], a2[0]], [a1[1], a2[1]], color="#1f4fd8", lw=0.7, ls="--")
                    rx, ry = pt_xy(M.EVIER["robinet"]["x"], M.EVIER["robinet"]["y"])
                    from matplotlib.patches import Circle
                    a.add_patch(Circle((rx, ry), 17.5, fc="white", ec="#c0504d", lw=0.6))
                    pg.text(a, x + L / 2, y + W * 0.78, "PT+PTa (L)\n600×1220", fontsize=5.2, ha="center", va="center")
                    continue
                if k in ("M8", "E3", "E4", "E5"):
                    b = M.PIECES[k].box; dx = b[1] - b[0]; dy = b[3] - b[2]
                    d_ob = M.pi(dx, 3) - M.pi(0, 3)
                    pts = [(x, y), (x + L, y + d_ob * (L / max(dx, 1))), (x + L, y + W), (x, y + W)] if abs(L - dx) < 2 else [(x, y), (x + L, y), (x + L, y + W), (x + d_ob, y + W)]
                    a.add_patch(Rectangle((x, y), L, W, fc="none", ec="#999", lw=0.3, ls=":"))
                    a.add_patch(Polygon(pts, fc="#e6e6e6", ec="#c0504d", lw=0.7))
                    pg.text(a, x + L / 2, y + W / 2, f"{k} obl.\n{L:g}×{W:g}", fontsize=5.0, ha="center", va="center")
                    continue
                if k == "M5":                              # entaille 15 × 199,5 mm pour la joue J6 (19:A)
                    a.add_patch(Rectangle((x, y), L, W, fc="#e6e6e6", ec="#333", lw=0.6))
                    if L >= W:
                        a.add_patch(Rectangle((x, y + W - 15), 199.5, 15, fc="white", ec="#c0504d", lw=0.7))
                    else:
                        a.add_patch(Rectangle((x + L - 15, y), 15, 199.5, fc="white", ec="#c0504d", lw=0.7))
                    pg.text(a, x + L / 2, y + W / 2, f"M5 + ent.\n{L:g}×{W:g}", fontsize=5.0, ha="center", va="center")
                    continue
                fc = "#f7f3e4" if k.startswith("Plan rés.") else "#e6e6e6"
                a.add_patch(Rectangle((x, y), L, W, fc=fc, ec="#333", lw=0.5, hatch="//" if hyp else None))
                if L > 140 and W > 65: pg.text(a, x + L / 2, y + W / 2, f"{k}\n{L:g}×{W:g}", fontsize=5.3, ha="center", va="center")
            petites = [f"{k} {L:g}×{W:g}mm" for k, x, y, L, W in pn["items"] if not (L > 140 and W > 65) and k not in ("J6", "PT+PTa", "M8", "E3", "E4", "E5")]
            pg.text(a, 0, -50, f"{mat} — {fmt[0]} × {fmt[1]}mm — panneau {idx}/{tot}" + (f"   (petites : {' ; '.join(petites)})" if petites else ""), fontsize=7.3, weight="bold", va="center")
        pages.append(pg)
    return pages

@chap("5.3", "Calepinage des tasseaux")
def c53(n):
    blocks = []
    for sect, items in tasseaux().items():
        for i, b in enumerate(ffd(items)): blocks.append((sect, i + 1, b))
    per = 9; pages = []
    for j in range(0, len(blocks), per):
        pg = Page("Calepinage des tasseaux (barres de 2400mm)", "5.3", n + j // per, sub="Découpe des tasseaux dans les barres")
        a = pg.fig.add_axes((0.04, 0.13, 0.92, 0.77)); a.set_xlim(-60, 2480); a.set_ylim(per + 0.5, -0.5); a.axis("off")
        for i, (sect, idx, b) in enumerate(blocks[j:j + per]):
            a.add_patch(Rectangle((0, i), 2400, 0.7, fc="white", ec="#222", lw=0.7)); x = 0
            for k, l in b["items"]:
                a.add_patch(Rectangle((x, i), l, 0.7, fc="#d9d9d9", ec="#333", lw=0.5))
                if l > 120: pg.text(a, x + l / 2, i + 0.35, f"{k} {l:g}", fontsize=5.5, ha="center", va="center")
                x += l + KERF
            pg.text(a, 0, i - 0.1, f"Sapin {sect} — barre {idx}", fontsize=6.5, va="bottom")
        pages.append(pg)
    return pages

@chap("5.4", "Plans d'atelier : pièces complexes")
def c54(n):
    from matplotlib.patches import Circle
    # ---- Page 1 : J6 en gradins + fenêtre N5
    p1 = Page("Atelier 1/5 : Joue J6 en gradins et fenêtre N5", "5.4", n, sub="Profil réel (X 435–450mm, CP 15mm, pièce unique) — cotes à tracer avant découpe")
    a = p1.fig.add_axes((0.07, 0.16, 0.62, 0.70)); a.set_aspect("equal", adjustable="box")
    bx = [M.PIECES[j_].box for j_ in JOUE]; y0, y1 = min(b[2] for b in bx), max(b[3] for b in bx)
    z0, z1 = min(b[4] for b in bx), max(b[5] for b in bx)
    Z = sorted({b[i_] for b in bx for i_ in (4, 5)}); haut, bas = [], []
    for za, zb in zip(Z, Z[1:]):
        act = [b for b in bx if b[4] <= za and b[5] >= zb]
        lo, hi = min(b[2] for b in act), max(b[3] for b in act)
        bas += [(-hi, za), (-hi, zb)]; haut += [(-lo, za), (-lo, zb)]
    a.add_patch(Polygon(bas + haut[::-1], fc="#e6e6e6", ec="#000", lw=1.0, zorder=2))
    wy0, wy1 = M.PIECES["CM7"].box[3] + 15, M.PIECES["CM6"].box[2] - 15
    wz0, wz1 = M.PIECES["M5"].box[5] + 15, M.PIECES["M6"].box[4] - 15
    a.add_patch(Rectangle((-wy1, wz0), wy1 - wy0, wz1 - wz0, fc="white", ec="#c0504d", lw=1.0, hatch="///", zorder=3))
    p1.text(a, -(wy0 + wy1) / 2, (wz0 + wz1) / 2, f"Fenêtre N5\n{wy1 - wy0:g} × {wz1 - wz0:g}", fontsize=6.0, ha="center", va="center", color="#c0504d", weight="bold", bbox=dict(fc="white", ec="none", pad=1.0), zorder=4)
    p1.text(a, -405, 560, "J6\n(pièce unique\nCP 15mm)", fontsize=6.6, ha="center", va="center", weight="bold", zorder=4)
    dim(p1, a, (-y1, z0), (-y0, z0), -110, f"Y tot {y1 - y0:g}", fs=6.0)
    dim(p1, a, (-y1, 900), (-250, 900), -50, f"{y1 - 250:g}", fs=5.8)
    dim(p1, a, (-250, 900), (-y0, 900), -50, f"{250 - y0:g}", fs=5.8)
    dim(p1, a, (-y1, z0), (-y1, z1), -70, f"H {z1 - z0:g}", fs=6.0, horiz=False)
    dim(p1, a, (-y0, 900), (-y0, z1), 65, f"{z1 - 900:g}", fs=5.8, horiz=False)
    dim(p1, a, (-wy1, wz0), (-wy0, wz0), -40, f"{wy1 - wy0:g}", fs=5.5)
    ticks(a, [-562.5, -535.5, -390, -375, -250, -187.5, -63], [27, 900, 1140, 1314, 1329, 1554, 1779], "Y (mm) : salon à gauche", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    lib.positions(a, [-562.5, -390, -250, -63], [27, 900, 1140, 1314, 1554, 1779], fx=lambda v: f"{-v:g}", tol=22, tolx=48, rot=0)
    a.set_xlim(-670, 50); a.set_ylim(-140, 1870)
    t1 = p1.fig.add_axes((0.72, 0.16, 0.25, 0.70)); t1.set_xlim(0, 1); t1.set_ylim(0, 1); t1.axis("off")
    p1.sec(t1, 0, 0.96, "Repères de tracé J6")
    lignes_j6 = [("Panneau", "CP 15mm, 1 seule pièce"), ("Emprise Y", f"{y0:g} → {y1:g}mm ({y1 - y0:g}mm)"),
                 ("Emprise Z", f"{z0:g} → {z1:g}mm ({z1 - z0:g}mm)"), ("Base au sol", "Y 250 → 562,5mm (Z 27mm)"),
                 ("Appui sur PT", "Y 63 → 250mm (Z 900mm)"), ("Fenêtre N5 Y", f"{wy0:g} → {wy1:g}mm ({wy1 - wy0:g}mm)"),
                 ("Fenêtre N5 Z", f"{wz0:g} → {wz1:g}mm ({wz1 - wz0:g}mm)"), ("Linteau haut", f"{M.PIECES['M6'].box[4] - wz1:g}mm (V7 : fragile)")]
    yy = 0.88
    for k_, v_ in lignes_j6: p1.kv(t1, 0, yy, k_, v_, xv=0.45, fs=6.8, fil=0.032); yy -= 0.085
    p1.note("ATTENTION", "Percer les 4 angles de la fenêtre N5 avant de scier à la scie sauteuse ; laisser le linteau de 15mm en appui continu sous M6 (V7).")

    # ---- Page 2 : Pièces obliques (M8, E3-E5, TQ1)
    p2 = Page("Atelier 2/5 : Pièces obliques (M8, E3, E4, E5, TQ1)", "5.4", n + 1, sub="Vrais polygones vus de dessus — angle 7,68° / 82,32° et canal +3mm")
    ang = f"{math.degrees(math.atan(M.K)):.2f}".replace(".", ",")
    angc = f"{90 - math.degrees(math.atan(M.K)):.2f}".replace(".", ",")
    specs = [("M8", "CP bouleau 21", (0.045, 0.50, 0.43, 0.36)),
             ("E3", "CP 12 (identique E4 : 250)", (0.525, 0.50, 0.43, 0.36)),
             ("E5", "CP 12 (187,5)", (0.045, 0.14, 0.43, 0.31)),
             ("TQ1", "Cornière acier 40×40×3 (soudée)", (0.525, 0.14, 0.43, 0.31))]
    for k, sub_, rect in specs:
        ax = p2.fig.add_axes(rect); ax.set_aspect("equal", adjustable="box"); ax.axis("off")
        b = M.PIECES[k].box; poly = iso.piece_poly(k)
        pts = [(x, -y) for x, y in poly]
        ax.add_patch(Polygon(pts, fc="#e6e6e6", ec="#000", lw=0.9))
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        xlo, xhi, ylo, yhi = min(xs), max(xs), min(ys), max(ys)
        y_n0 = -poly[0][1]; y_n1 = -poly[1][1]
        dim(p2, ax, (xlo, ylo), (xhi, ylo), -26, f"L {xhi - xlo:g}mm", fs=5.8)
        if k == "TQ1":
            d0, d1 = poly[3][1] - poly[0][1], poly[2][1] - poly[1][1]
            dim(p2, ax, (xlo, ylo), (xlo, yhi), -22, f"{d0:g}mm", fs=5.4, horiz=False)
            p2.text(ax, (xlo + xhi) / 2, (ylo + yhi) / 2, f"TQ1 : {sub_}\nangle {ang}° / {angc}°\nY0={poly[0][1]:.1f} → Y1={poly[1][1]:.1f}mm\n(haut : {poly[3][1]:.1f} → {poly[2][1]:.1f}mm)".replace(".", ","), fontsize=5.4, ha="center", va="center", bbox=dict(fc="#fbf8ec", ec="none", pad=1.0))
        else:
            d0 = b[3] - poly[0][1]; d1 = b[3] - poly[1][1]
            dim(p2, ax, (xlo, ylo), (xlo, y_n0), -22, f"{d0:.1f}".replace(".", ","), fs=5.4, horiz=False)
            dim(p2, ax, (xhi, ylo), (xhi, y_n1), 22, f"{d1:.1f}".replace(".", ","), fs=5.4, horiz=False)
            p2.text(ax, (xlo + xhi) / 2, (ylo + yhi) / 2 - 8, f"{k} — {sub_}\nbord nord : nez + 3mm (angle {ang}° / {angc}°)\nY={poly[0][1]:.1f} à X={b[0]:g} → Y={poly[1][1]:.1f} à X={b[1]:g}".replace(".", ","), fontsize=5.5, ha="center", va="center", bbox=dict(fc="#fbf8ec", ec="none", pad=1.0))
        ax.set_xlim(xlo - 65, xhi + 65); ax.set_ylim(ylo - 55, yhi + 28)
    p2.note("CONSEIL", f"Pente unique : {ang}° (complément {angc}°). Régler la scie une seule fois pour M8, E3–E5 et la cornière acier TQ1 ; vérifier le canal de 3mm. M5 prolongée (19:A) : entaille 15×199,5mm pour J6.")

    # ---- Page 3 : Pièces entaillées (PT+PTa, PS, CL2)
    p3 = Page("Atelier 3/5 : Pièces entaillées (PT+PTa, PS, CL2)", "5.4", n + 2, sub="Cotes de L, découpe évier, rainure U, trou robinet et échancrures")
    # PT+PTa
    a1 = p3.fig.add_axes((0.05, 0.16, 0.34, 0.70)); a1.set_aspect("equal", adjustable="box")
    pts_pt = [(0, 920), (600, 920), (600, -300), (450, -300), (450, -250), (0, -250)]
    a1.add_patch(Polygon(pts_pt, fc="#e6e6e6", ec="#000", lw=0.9))
    cx0, cx1, cy0, cy1 = M.EVIER["decoupe"]; rb = M.EVIER["rainure"]; R = M.EVIER["robinet"]
    a1.add_patch(Rectangle((cx0, -cy1), cx1 - cx0, cy1 - cy0, fc="white", ec="#c0504d", lw=0.9))
    a1.plot([rb["x"][0], rb["x"][0], rb["x"][1], rb["x"][1]], [-rb["y"][0], -rb["y"][1], -rb["y"][1], -rb["y"][0]], color="#1f4fd8", lw=0.9, ls="--")
    a1.add_patch(Circle((R["x"], -R["y"]), R["percage"] / 2, fc="white", ec="#c0504d", lw=0.8))
    p3.text(a1, (cx0 + cx1) / 2, -(cy0 + cy1) / 2, f"Bac\n{cx1 - cx0:g}×{cy1 - cy0:g}", fontsize=5.3, ha="center", va="center", color="#c0504d")
    p3.text(a1, (cx0 + cx1) / 2, -(rb["y"][0] + rb["y"][1]) / 2, "Rainure U\n(à relever)", fontsize=5.0, ha="center", va="center", color="#1f4fd8")
    p3.text(a1, 225, 0, "PT+PTa\nCP Okoumé 18\n600×1220", fontsize=5.5, ha="center", va="center")
    dim(p3, a1, (0, 920), (600, 920), 60, "600", fs=5.5)
    dim(p3, a1, (450, -300), (600, -300), -55, "150", fs=5.3)
    dim(p3, a1, (600, -300), (600, 920), 70, "1220", fs=5.5, horiz=False)
    a1.set_xlim(-80, 740); a1.set_ylim(-410, 1040); a1.axis("off")
    # PS (plancher penderie/tiroirs)
    a2 = p3.fig.add_axes((0.43, 0.50, 0.52, 0.34)); a2.set_aspect("equal", adjustable="box"); a2.axis("off")
    ps = M.PIECES["PS"].box; a2.add_patch(Rectangle((ps[0], -ps[3]), ps[1] - ps[0], ps[3] - ps[2], fc="#e6e6e6", ec="#000", lw=0.9))
    a2.add_patch(Rectangle((0, -850), 27, 45, fc="white", ec="#c0504d", lw=0.7, ls="--"))
    p3.text(a2, 215, -535, f"PS — CP 9mm\n{ps[1] - ps[0]:g} × {ps[3] - ps[2]:g}mm\nÉchancrure FM3 :\n27 × 45mm (si Y 850)", fontsize=5.3, ha="center", va="center")
    dim(p3, a2, (0, -805), (435, -805), -45, "435", fs=5.5)
    dim(p3, a2, (435, -805), (435, -265), 65, "540", fs=5.5, horiz=False)
    a2.set_xlim(-60, 560); a2.set_ylim(-900, -210)
    # CL2 (cloison séparatrice avec entaille FM2)
    a3 = p3.fig.add_axes((0.43, 0.14, 0.52, 0.34)); a3.set_aspect("equal", adjustable="box"); a3.axis("off")
    cl = M.PIECES["CL2"].box; fm2 = M.PIECES["FM2"].box
    a3.add_patch(Rectangle((cl[0], cl[4]), cl[1] - cl[0], cl[5] - cl[4], fc="#e6e6e6", ec="#000", lw=0.9))
    a3.add_patch(Rectangle((fm2[0], fm2[4]), fm2[1] - fm2[0], fm2[5] - fm2[4], fc="white", ec="#c0504d", lw=0.9, hatch="///"))
    p3.text(a3, 217, 760, f"CL2 — CP 15\n{cl[1] - cl[0]:g} × {cl[5] - cl[4]:g}\nEntaille FM2\n27 × {fm2[5] - fm2[4]:g}mm\n(Z {fm2[4]:g}–{fm2[5]:g})", fontsize=5.0, ha="center", va="center")
    dim(p3, a3, (0, 27), (435, 27), -90, "435", fs=5.5)
    dim(p3, a3, (435, 27), (435, 1554), 90, f"{cl[5] - cl[4]:g}", fs=5.5, horiz=False)
    a3.set_xlim(-80, 610); a3.set_ylim(-140, 1660)
    p3.note("INFO", "PT+PTa : découper le L, puis bac (scie sauteuse) + robinet Ø35mm + rainure U (défonceuse) ; imprégner à cœur avant pose (V19). CL2 : entaille FM2 avant collage.")

    # ---- Page 4 : Détails d'assemblage validés (PTa↔M4, TQ1+PL1/PL2 soudés, caisse tiroir 45kg)
    p4 = Page("Atelier 4/5 : Détails d'assemblage validés", "5.4", n + 3, sub="Zoom W1/W2 (17°), ensemble soudé TQ1+PL1/PL2 (5:A + 16:C) et caisse tiroir 45kg (17:A)")
    # Zoom W1/W2
    z1 = p4.fig.add_axes((0.045, 0.20, 0.28, 0.64)); z1.set_aspect("equal", adjustable="box"); z1.axis("off")
    z1.add_patch(Rectangle((250, 882), 50, 18, fc="#c7c9cf", ec="#000", lw=0.8))   # PTa Y 250..300 Z 882..900
    z1.add_patch(Rectangle((300, 879), 65, 21, fc="#d9d0bd", ec="#000", lw=0.8))   # M4 Y 300.. Z 879..900
    z1.add_patch(Rectangle((300, 861), 18, 18, fc="#c9b48a", ec="#000", lw=0.7))   # Ta14
    z1.plot([280, 327.8], [900, 885.4], color="#e0218a", lw=1.6)
    z1.plot([280], [900], marker="|", ms=5, color="#e0218a")
    z1.text(275, 916, "PTa (18)", fontsize=5.8, ha="center")
    z1.text(333, 916, "M4 (21)", fontsize=5.8, ha="center")
    z1.text(309, 852, "Ta14", fontsize=5.3, ha="center", va="top")
    p4.text(z1, 305, 832, "W1/W2 : 4×50 à ≈ 17° (de l'horiz.)\nY 280 → 328 ; pointe Z 885\nmarge 6,4mm sous M4 + colle PU (V3)", fontsize=5.2, ha="center", va="top")
    z1.set_xlim(235, 380); z1.set_ylim(810, 930)
    # Ensemble soudé TQ1 (cornière 40×40×3) + PL1/PL2 (alignées X 35–75 / 375–415, 0 débord)
    z2 = p4.fig.add_axes((0.36, 0.20, 0.28, 0.64)); z2.set_aspect("equal", adjustable="box"); z2.axis("off")
    z2.add_patch(Rectangle((0, 0), 40, 250, fc="#c5c5c5", ec="#000", lw=0.9))
    z2.add_patch(Rectangle((-5, -1), 50, 40, fc="#8f8f8f", ec="#000", lw=0.9, zorder=1))   # portion cornière TQ1 soudée
    for zv in (215, 240):
        z2.add_patch(Circle((20, zv), 2.3, fc="white", ec="#c0504d", lw=0.9))
    z2.plot([0, 40], [2, 2], color="#d62728", lw=2.0, zorder=4)
    z2.plot([0, 40], [39, 39], color="#d62728", lw=1.2, ls="--", zorder=4)
    z2.plot([-15, 55], [60, 60], color="#333", lw=0.7, ls="--")
    p4.text(z2, 20, 266, "PL1 / PL2 (40×3, L 250)\nSOUDÉES SUR TQ1 (16:C)", fontsize=5.4, ha="center", va="bottom", color="#1a5e2a", weight="bold")
    p4.text(z2, 50, 20, "Cornière TQ1\n40×40×3 (soudée)\n0 débord X", fontsize=4.8, ha="left", va="center")
    p4.text(z2, 50, 50, "M8 (4×25)", fontsize=4.8, ha="left", va="center")
    p4.text(z2, 50, 227, "S1\n(Z 1955/1980)", fontsize=4.8, ha="left", va="center")
    z2.set_xlim(-35, 130); z2.set_ylim(-15, 290)
    # Caisse tiroir CT1–CT3 (validée 17:A : 361mm, jeu 13,5mm/côté, coulisses 500mm 45kg)
    z3 = p4.fig.add_axes((0.68, 0.20, 0.28, 0.64)); z3.set_aspect("equal", adjustable="box"); z3.axis("off")
    z3.add_patch(Rectangle((0, 0), 388, 180, fc="#fafafa", ec="#666", lw=0.7, ls="--"))
    z3.add_patch(Rectangle((13.5, 0), 361, 175, fc="#e6e6e6", ec="#000", lw=0.9))
    z3.add_patch(Rectangle((0, 30), 12.7, 45, fc="#bbb", ec="#333", lw=0.5))
    z3.add_patch(Rectangle((375.3, 30), 12.7, 45, fc="#bbb", ec="#333", lw=0.5))
    p4.text(z3, 194, 196, "Caisse tiroir CT1–CT3\nJ5 → CM3 = 388mm", fontsize=5.6, ha="center", va="bottom", weight="bold")
    p4.text(z3, 194, 92, "Largeur caisse : 361mm\nJeu 13,5mm/côté\ncoulisse 500mm 45kg\nép. 12,7mm (cale ≤ 0,8mm)", fontsize=5.1, ha="center", va="center")
    z3.set_xlim(-30, 420); z3.set_ylim(-25, 240)
    p4.note("INFO", "PL1/PL2 (X 35–75 et 375–415) alignées dans TQ1 (X 30–420, 0 débord) et soudées (16:C) ; 4 vis 4×25 dans M8. Tiroirs : coulisses à billes 500mm sortie totale 45kg ép. 12,7mm H 45mm (17:A).")

    # ---- Page 5 : Cornière acier TQ1 40×40×3 + M8 + PL1/PL2 + dégagement au-dessus de E5 (vue cuisine NORD)
    p5 = Page("Atelier 5/5 : Cornière acier TQ1 + PL1/PL2 + M8 (vue cuisine)", "5.4", n + 4,
              sub="Vue NORD depuis la cuisine (mur à droite) et coupe de profil EST — dégagement libre au-dessus d'E5")
    m8 = M.PIECES["M8"].box; tq1 = M.PIECES["TQ1"].box; pl1 = M.PIECES["PL1"].box; pl2 = M.PIECES["PL2"].box
    e5 = M.PIECES["E5"].box; ta5 = M.PIECES["Ta5"].box; ta6 = M.PIECES["Ta6"].box
    s1z0, s1z1 = M.MEZZANINE["S1_z"]; pz0, pz1 = M.MEZZANINE["plancher_z"]
    gap_tq = tq1[4] - e5[5]   # 1739 - 1566 = 173 mm
    gap_m8 = m8[4] - e5[5]    # 1779 - 1566 = 213 mm

    # Gauche : vraie vue NORD (depuis la cuisine, axe horizontal -X : mur X=0 à droite)
    an = p5.fig.add_axes((0.06, 0.16, 0.50, 0.70)); an.set_aspect("equal", adjustable="box")
    # Mur à droite (X < 0 => h > 0)
    an.add_patch(Rectangle((0, 1460), 35, 620, fc="#e2e2e2", ec="#666", lw=0.6, hatch="//", zorder=0.5))
    # Mezzanine + S1 (derrière/au-dessus)
    an.add_patch(Rectangle((-490, pz0), 490, pz1 - pz0, fc="#d6d6d6", ec="#555", lw=0.6, hatch="\\\\", zorder=1.0))
    an.add_patch(Rectangle((-490, s1z0), 490, s1z1 - s1z0, fc="#c2c2c2", ec="#444", lw=0.7, zorder=1.5))
    # CM8 (au fond, derrière E5/TQ1)
    an.add_patch(Rectangle((-435, 1566), 435, 213, fc="#f2f2f2", ec="#999", lw=0.5, ls=":", zorder=1.2))
    # Ta5 / Ta6 et étagère du haut E5
    an.add_patch(Rectangle((-ta6[1], ta6[4]), ta6[1] - ta6[0], ta6[5] - ta6[4], fc="#cfa968", ec="#333", lw=0.6, zorder=2.5))
    an.add_patch(Rectangle((-ta5[1], ta5[4]), ta5[1] - ta5[0], ta5[5] - ta5[4], fc="#cfa968", ec="#333", lw=0.6, zorder=2.5))
    an.add_patch(Rectangle((-e5[1], e5[4]), e5[1] - e5[0], e5[5] - e5[4], fc="#dfc596", ec="#222", lw=0.9, zorder=3.0))
    # M8 (CP bouleau 21)
    an.add_patch(Rectangle((-m8[1], m8[4]), m8[1] - m8[0], m8[5] - m8[4], fc="#e9d1a3", ec="#111", lw=0.9, zorder=3.2))
    # Cornière acier TQ1 (vue de face côté cuisine)
    an.add_patch(Rectangle((-tq1[1], tq1[4]), tq1[1] - tq1[0], tq1[5] - tq1[4], fc="#7d838a", ec="#111", lw=1.0, zorder=3.5))
    # Platines PL1 et PL2 soudées sur la face nord de TQ1
    for plk, plb in (("PL1", pl1), ("PL2", pl2)):
        an.add_patch(Rectangle((-plb[1], plb[4]), plb[1] - plb[0], plb[5] - plb[4], fc="#aeb5bc", ec="#111", lw=0.95, zorder=4.2))
        # Cordons de soudure rouges (bas + haut de TQ1)
        an.plot([-plb[1], -plb[0]], [1741, 1741], color="#d62728", lw=2.2, zorder=4.6)
        an.plot([-plb[1], -plb[0]], [1778, 1778], color="#d62728", lw=1.6, ls="--", zorder=4.6)
        # 2 vis 4×30 dans S1
        pxc = -(plb[0] + plb[1]) / 2
        for zv in (1955, 1980):
            an.add_patch(Circle((pxc, zv), 3.0, fc="white", ec="#c0504d", lw=0.9, zorder=4.8))
        p5.text(an, pxc, 1865, plk, fontsize=5.8, ha="center", va="center", weight="bold",
                bbox=dict(fc="white", ec="#333", lw=0.4, pad=0.8), zorder=5)
    # 4 vis 4×25 vers le haut (TQ1 -> M8)
    for vx in M.TQ1_VIS_X:
        an.plot([-vx, -vx], [1772, 1796], color="#1f4fd8", lw=1.3, zorder=4.7)
        an.plot([-vx], [1772], marker="^", ms=3.2, color="#1f4fd8", zorder=4.7)
    # Repères pièces
    p5.text(an, -235, 1789.5, "M8 (bouleau 21)", fontsize=5.3, ha="center", va="center", weight="bold",
            bbox=dict(fc="#e9d1a3", ec="none", pad=0.5), zorder=5.2)
    p5.text(an, -225, 1759, "TQ1 : cornière acier 40×40×3", fontsize=5.5, ha="center", va="center", color="white", weight="bold", zorder=5)
    p5.text(an, -217, 1560, "E5 (étagère haut, CP 12)", fontsize=5.2, ha="center", va="center", zorder=5)
    p5.text(an, -225, 1975, "S1 (nez mezz.)", fontsize=5.8, ha="center", va="center", weight="bold", zorder=5)
    p5.text(an, -225, 1650, "CM8\n(fond)", fontsize=5.0, ha="center", va="center", color="#666", zorder=2)
    p5.text(an, 17, 1660, "mur\nX=0", fontsize=5.0, ha="center", va="center", rotation=90, color="#444")
    # Cotes de dégagement libre au-dessus d'E5 (le point clé pour Henri !)
    dim(p5, an, (-458, e5[5]), (-458, tq1[4]), 0, f"{gap_tq:g} mm", fs=6.2, horiz=False)
    dim(p5, an, (-515, e5[5]), (-515, m8[4]), 0, f"{gap_m8:g} mm", fs=5.9, horiz=False)
    dim(p5, an, (-tq1[1], 1715), (-tq1[0], 1715), 0, "390", fs=5.3)
    ticks(an, [-450, -415, -375, -280, -190, -100, -75, -35, 0], [1536, 1566, 1739, 1779, 1800, 1934, 1990, 2030],
          "−X (mm) : mur à droite", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    lib.positions(an, [-450, -415, -375, -75, -35, 0], [1554, 1566, 1739, 1779, 1800, 1934, 1990, 2016], fx=lambda v: f"{-v:g}", tol=18, tolx=24)
    an.set_xlim(-555, 55); an.set_ylim(1460, 2080)
    p5.text(an, 0.5, 1.02, "vue NORD depuis la cuisine (X 0–450, mur à droite)", transform=an.transAxes, ha="center", fontsize=6.9, weight="bold")
    p5.triad(an, None, [(-1, 0, "X"), (0, 1, "Z")], 0, cote="gauche")

    # Droite : coupe de profil perpendiculaire à TQ1 (salon à gauche, cuisine/mezzanine à droite)
    ap = p5.fig.add_axes((0.60, 0.16, 0.21, 0.70)); ap.set_aspect("equal", adjustable="box")
    # S1 (35mm) + plancher mezzanine côté droit (cuisine)
    ap.add_patch(Rectangle((0, pz0), 65, pz1 - pz0, fc="#d6d6d6", ec="#555", lw=0.6, hatch="\\\\", zorder=1.0))
    ap.add_patch(Rectangle((0, s1z0), 35, s1z1 - s1z0, fc="#c2c2c2", ec="#444", lw=0.7, zorder=1.5))
    # PL1/PL2 (3mm, canal Y=0..3 => h=-3..0)
    ap.add_patch(Rectangle((-3, 1740), 3, 250, fc="#aeb5bc", ec="#111", lw=0.9, zorder=3.8))
    # Vis 4×30 horizontales dans S1
    for zv in (1955, 1980):
        ap.plot([-4, 27], [zv, zv], color="#c0504d", lw=1.3, zorder=4.5)
    # Vrai profil en L (40×40×3) de la cornière acier TQ1 soudée contre PL1/PL2
    l_pts = [(-3, 1739), (-6, 1739), (-6, 1776), (-43, 1776), (-43, 1779), (-3, 1779)]
    ap.add_patch(Polygon(l_pts, fc="#6f767d", ec="#111", lw=0.95, zorder=4.0))
    # Cordon de soudure rouge
    ap.add_patch(Circle((-3.2, 1740.5), 2.4, fc="#d62728", ec="#800", lw=0.5, zorder=4.8))
    ap.add_patch(Circle((-3.2, 1777.5), 2.0, fc="#d62728", ec="#800", lw=0.5, zorder=4.8))
    # M8 au-dessus (Y=3..187 => tronquée à -120)
    ap.add_patch(Rectangle((-120, 1779), 117, 21, fc="#e9d1a3", ec="#111", lw=0.9, zorder=3.2))
    # Vis 4×25 vers le haut à travers l'aile horizontale de TQ1
    ap.plot([-16.5, -16.5], [1774, 1798], color="#1f4fd8", lw=1.4, zorder=4.6)
    ap.plot([-16.5], [1774], marker="^", ms=3.2, color="#1f4fd8", zorder=4.6)
    # Étagère E5 en dessous
    ap.add_patch(Rectangle((-120, 1554), 117, 12, fc="#dfc596", ec="#222", lw=0.9, zorder=3.0))
    # Cotes verticales 40, 173 et 213
    dim(p5, ap, (-56, 1739), (-56, 1779), 0, "40", fs=5.2, horiz=False)
    dim(p5, ap, (-86, 1566), (-86, 1739), 0, f"{gap_tq:g}", fs=5.8, horiz=False)
    dim(p5, ap, (-110, 1566), (-110, 1779), 0, f"{gap_m8:g}", fs=5.4, horiz=False)
    p5.text(ap, -60, 1812, "M8 (21)", fontsize=5.2, ha="center", va="bottom", weight="bold")
    p5.text(ap, -25, 1720, "TQ1\nL 40×40×3", fontsize=4.8, ha="center", va="top", color="#333", weight="bold")
    p5.text(ap, -22, 1890, "PL1/PL2\n(3mm)", fontsize=4.9, ha="right", va="center", weight="bold")
    p5.text(ap, 18, 1975, "S1", fontsize=5.0, ha="center", va="center", weight="bold")
    p5.text(ap, -60, 1538, "E5 (12)", fontsize=5.2, ha="center", va="top", weight="bold")
    ap.set_xlim(-132, 72); ap.set_ylim(1460, 2080)
    ap.set_xticks([-43, 0, 35]); ap.set_xticklabels(["43", "0", "−35"], fontsize=5.0)
    ap.set_yticks([1554, 1566, 1739, 1779, 1800, 1934, 2016]); ap.tick_params(axis="y", labelsize=5.0)
    ap.set_xlabel("Y' (mm) : escalier ← | → cuisine", fontsize=5.5)
    p5.text(ap, 0.5, 1.02, "coupe de profil EST (L réel)", transform=ap.transAxes, ha="center", fontsize=6.7, weight="bold")

    # Encart synthèse à droite
    tp5 = p5.fig.add_axes((0.835, 0.16, 0.15, 0.70)); tp5.set_xlim(0, 1); tp5.set_ylim(0, 1); tp5.axis("off")
    p5.sec(tp5, 0, 0.96, "Cotes clés")
    kvs = [("Sous TQ1", f"{gap_tq:g} mm libres"), ("Sous M8", f"{gap_m8:g} mm libres"),
           ("Haut E5", f"Z {e5[5]:g} mm"), ("Bas TQ1", f"Z {tq1[4]:g} mm"),
           ("Bas M8", f"Z {m8[4]:g} mm"), ("TQ1 L", "40×40×3 acier"),
           ("Long. TQ1", "390 mm (X 30–420)"), ("PL1/PL2", "40×3, L 250 mm"),
           ("Vis M8", "4× 4×25 (bleu)"), ("Vis S1", "4× 4×30 (rouge)"),
           ("Soudures", "cordons rouges")]
    yy = 0.89
    for k_, v_ in kvs:
        p5.kv(tp5, 0, yy, k_, v_, xv=0.44, fs=5.8, fil=0.025); yy -= 0.068
    p5.note("INFO", f"Hauteur libre réelle sur l'étagère du haut E5 : {gap_tq:g}mm sous la cornière TQ1 (X 30–420) et {gap_m8:g}mm sous M8. Aucune gêne pour ranger ; soudure PL1/PL2 alignée, 0 débord X (16:C).")
    return [p1, p2, p3, p4, p5]

# ------------------------------------------------------------------ chapitre 6, 7
PHASES = [("A", "Atelier (pré-débit)", "Débiter panneaux (5.2 : dont M5 entaillée 15×199,5), tasseaux (5.3) et pièces complexes (5.4). Souder PL1/PL2 alignées sur cornière acier TQ1 40×40×3 (16:C). Imprégner chants évier (V19)."),
          ("0", "Repérage", "Repérer V1, V3, TR2, TR3, MC1 et MC2 sur la membrane (cotes depuis Y = 0 et Z = 0) ; trous tests Ø2mm ; tracer le nez oblique sur le plancher de la mezzanine (7,68°)."),
          ("1", "Mur", "Bande de joint Tescon/butyle ; poser FM1 et FM2 (F1–F9, 5×80) puis Tm6 (F14–F15) ; poser FM3 avec les 4 équerres plates 40×40×2 sur le plat de V3 (F10–F13, 2:B) ; patch étanche sur chaque vis."),
          ("2", "Sol", "Appliquer un cordon continu de mastic-colle MS-polymère sous LM et L1–L5 puis visser en 5×70 (4:C). Sur L1 et L2, reculer la vis d'extrémité à X 1200mm (marge 38mm avant le bout bois à X 1238mm pour éviter l'éclatement) ; poser le plancher PS."),
          ("3", "Volée 1", "Assembler C1 à C4 à blanc ; contrôler l'équerrage et la rigidité (V4) avant collage définitif de M1 à M4."),
          ("4a", "CL2 et L7", "Poser CL2 étayée (tasseaux de chantier au sol et sur FM2). Visser L7 dans MC1/MC2 (4 vis 5×80, V21) AVANT d'installer le frigo et le plan."),
          ("4b", "Appuis du plan", "Poser cadre sapin 27×45 (3:A) : Tv6 sur CL2, AP1 (Y −377→−350), AP3 (Y −920→−893), AP4 (sous L7 sans percer le pare-vapeur), AP2 (2 vis 4×40 haut + pion/colle MS bas), Tv4 sur chant, reprise Tv5."),
          ("4c", "Plan et frigo", "Poser PT+PTa (évier découpé, chants imprégnés et finition FAITS avant pose) ; coller/visser W1/W2 (17° PU, essai préalable) ; glisser frigo (jeu ≥ 19mm sous Tv4, pieds au plus bas)."),
          ("4d", "Volée 2", "Poser M5 prolongée (19:A, entaille 15×199,5 sur J6), C5–C6 (sur PT), puis C7–C8 autoporteurs ; contrôler la rigidité latérale AVANT de coller au mur ; retirer l'étai de CL2."),
          ("5", "Nez", "Poser M8 puis l'ensemble soudé cornière acier TQ1 + platines PL1/PL2 (4 vis 4×25 sous M8 + 4 vis 4×30 dans S1 ; 5:A + 16:C)."),
          ("6", "Finitions", "Porte PP 418mm (jeu 3mm côté FM3, 3 paumelles surface, 18:A), tringle Ø25 (Z 1015mm), tiroirs CT1–CT3 361mm sur coulisses 500mm 45kg (17:A), silicone évier ; test final sans jeu.")]
@chap("6", "Mise en œuvre")
def c6(n):
    rows = [["☐ " + a, b, c] for a, b, c in PHASES]
    p1 = table_pages("6", "Ordre de pose : fiches pas à pas (Atelier, phases 0 à 6)", n, ["Phase", "Étape", "Pièces, actions et contrôles avant collage"], rows, [.07, .18, .75], fs=6.9, ast="6", sub="Phase 4 découpée en 4a–4d pour un montage sûr en solo")
    tips = [["À sec d'abord", "assembler à blanc avant tout collage ; vérifier les équerrages (diagonales)"],
            ["Repérer tout", "cotes depuis le nez Y = 0 et le plancher Z = 0"],
            ["Membrane", "ne jamais ouvrir le pare-vapeur : bande de joint + patch sous chaque tête de vis"],
            ["Pré-percer", "avant-trous obligatoires (tableau 3.4), jamais de vis directe dans un chant"],
            ["Nez oblique", "tracer le nez oblique (Y = 6, 30, 55, 61mm à X 45, 225, 405, 450) avant de couper M8 et E3–E5"],
            ["Frigo et plan", "L7 se visse avant le frigo ; jeu de 19mm sous Tv4 (sur chant), pieds du frigo au plus bas (818mm)"],
            ["Colle & métal", "D3 bois ; PU PTa/M4 ; MS-polymère au sol (4:C) ; cordons soudés PL1/PL2 sur TQ1 (16:C)"],
            ["Points ouverts", "V22 (finition plan), V15 (garde-corps cordes, plus tard), languette évier, robinet, 4 charnières cuisine et crédence (KC6)"]]
    p2 = table_pages("6", "Conseils de chantier", n + len(p1), ["Thème", "Conseil"], tips, [.2, .8], fs=7.3, sub="Rappels essentiels pour le chantier")
    return p1 + p2

def _short(s, n=300):
    s = s.replace("**", "").strip()
    if len(s) <= n: return s
    cut = s[:n]; i = max(cut.rfind(". "), cut.rfind("; "))
    return (cut[:i + 1] if i > n * 0.5 else cut.rstrip()) + " …"
@chap("7", "Vigilances V1 à V26", late=True)
def c7(n):
    V = json.load(open(os.path.join(os.path.dirname(__file__), "..", "model", "vigilances.json"), encoding="utf-8"))
    rows = []
    for v in V:
        ref = M.ANCRES.get(v["code"]); g = CTX["pages"].get(ref); pg_ = lib.folio(g, n) if g else "?"
        rows.append([v["code"], v["titre"], v["texte"].replace("**", ""), v["statut"], pg_])
    return table_pages("7", "Points de vigilance", n, ["Réf.", "Sujet", "Texte intégral", "Statut", "Astérisque"], rows, [.05, .14, .64, .09, .08], fs=6.6, ratio=0.90, sub="Texte, statut et page de chaque astérisque",
                       note=("INFO", "Chaque repère *Vn apparaît une seule fois dans le dossier ; la dernière colonne donne sa page."))
