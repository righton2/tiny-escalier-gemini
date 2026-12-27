"""Chapitres : 3 (suite), 4 (éléments), 5 (débit), 6 (mise en œuvre), 7 (vigilances)."""
import json, os, math, collections, re
import lib, iso
from lib import M, Page, Rectangle, Polygon, plt, auto_label, dim, ticks, CTX, table_pages
from reg import chap
from chapters_a import ossature_est, KEYS_ESC, FMT_Y, nom_oss
from ens import JOUE, ZONES, REELLES, joue_emprise, dims3, ENSEMBLES, ENS_DE, TIROIRS

# ------------------------------------------------------------------ chapitre 3 (suite)
R1, R2, RL = (0.045, 0.13, 0.335, 0.75), (0.405, 0.13, 0.335, 0.75), (0.755, 0.235, 0.228, 0.665)    # deux coupes + légende

def small_cut(pg, rect, axis, val, mode, xw, yw, xt, yt, xl, yl, xf, title, mz=None, avant=None, extra=(), sol=False, mz_z=2.8, m=None, inline=()):
    """coupe avec toutes les pièces coupées étiquetées en marge ou sur la pièce ; retourne la liste (ID, point) étiquetée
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
                      fx=lambda v: xf(v) if xf else f"{v:g}", tol=max(24, (yw[1] - yw[0]) / 45), tolx=max(55, w / 10.5), rot=0)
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
    placed = {k for k, pos in inline if lib.inline_label(pg, a, k, *pos, fs=5.7, fc=lib.PALE, pad=0.6)}
    lib.side_labels(pg, a, [i for i in items if i[0] not in placed], xl=xw[0] - 45, xr=xw[1] + 45)
    return items

def legende_coupes(pg, listes, ref, n, note=""):
    """légende commune à plusieurs coupes : chaque ID une fois, dans l'ordre du modèle"""
    ids = [k for k in list(M.PIECES) + list(M.OSSATURE) + list(M.FENETRES) + ["Mezz."] if any(k == i for lst in listes for i, _ in lst)]
    lib.legend(pg, RL, [(k, nom_oss(k)) for k in ids], ref, n, note=note)

@chap("C:1.5", "Coupes A et B (Y 200 et Y 700)", late=True)
def c15(n):
    sudx = (-100, 1400); yw = (-100, 2300); zt = list(range(0, 2800, 500))
    mzS = [(0, 1400, *M.MEZZANINE["plancher_z"]), (0, 1400, *M.MEZZANINE["S1_z"])]
    xt = list(range(0, 1400, 250))
    p1 = Page("Coupes A (Y 200mm) et B (Y 700mm) — vue SUD, on regarde vers le nord", "C:1.5", n, sub="Volées 1 et 2, frigo et penderie")
    i1 = small_cut(p1, R1, 1, 200, "Y", sudx, yw, xt, zt, "X (mm)", "Z (mm)", None, "Coupe A à Y 200mm : volée 2 et frigo", mz=mzS, sol=True, mz_z=1,
                   inline=[("FRIGO", (330, 410))])
    i2 = small_cut(p1, R2, 1, 700, "Y", sudx, yw, xt, zt, "X (mm)", "Z (mm)", None, "Coupe B à Y 700mm : volée 1 et penderie", mz=mzS, sol=True, mz_z=1,
                   inline=[("CT1", (640, 127)), ("CT2", (640, 345)), ("CT3", (640, 568))])
    legende_coupes(p1, (i1, i2), "C:1.5", n)
    p1.triad(p1.fig.axes[0], None, [(1, 0, "X"), (0, 1, "Z")], 0, cote="gauche"); p1.triad(p1.fig.axes[1], None, [(1, 0, "X"), (0, 1, "Z")], 0)
    return [p1]

@chap("C:1.6", "Coupes C et D (X 405 et Y −600)", late=True)
def c16(n):
    yw = (-100, 2300); zt = list(range(0, 2800, 500))
    p2 = Page("Coupes C (X 405mm, vue EST) et D (Y −600mm, vue NORD)", "C:1.6", n, sub="Nez, platines, tiroirs, mur, cavité et fenêtre")
    def mur(a):                                                       # ossature coupée à Y −600 et Fen-C : mode YN (plot = −X), donc 0..45 = X −45..0 (dans le mur)
        for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
            if y0 <= -600 <= y1: a.add_patch(Rectangle((0, z0), 45, z1 - z0, fc=lib.ORANGE, ec="#a55a00", lw=0.4, alpha=0.6, zorder=2))
        fy0, fy1, fz0, fz1 = M.FENETRES["Fen-C"]; a.add_patch(Rectangle((0, fz0), 45, fz1 - fz0, fc=lib.BLEU, ec="#3b8aa3", lw=0.5, zorder=2.5))
        a.plot([0, 0], [-100, 2300], color="#222", lw=0.9, ls="-", zorder=2.6)
        p2.text(a, 22, 200, "mur\nX<0", fontsize=5.2, ha="center", va="center", rotation=90, color="#555", zorder=5)
    extra = [(k, (22, (v[3] + v[4]) / 2)) for k, v in M.OSSATURE.items() if v[1] <= -600 <= v[2]] + [("Fen-C", (22, (M.FENETRES["Fen-C"][2] + M.FENETRES["Fen-C"][3]) / 2))]
    i3 = small_cut(p2, R1, 0, 405, "X", (-1000, 950), yw, list(range(-1000, 951, 250)), zt, "Y (mm)", "Z (mm)", lambda v: f"{-v:g}", "Coupe C à X 405mm : nez, platines, tiroirs (section réelle)", mz=lib.mezz_cut(405), sol=True,
                   inline=[("FRIGO", (40, 410))])
    i4 = small_cut(p2, R2, 1, -600, "YN", (-1400, 150), yw, list(range(-1250, 101, 250)), zt, "−X (mm) : mur à droite", "Z (mm)", lambda v: f"{-v:g}", "Coupe D à Y −600mm : mur (X<0), cavité, plan, Fen-C",
                   mz=[(-1400, 0, *M.MEZZANINE["plancher_z"]), (-1400, 0, *M.MEZZANINE["S1_z"])], avant=mur, extra=extra, sol=True)
    legende_coupes(p2, (i3, i4), "C:1.6", n, note="orange : ossature ; bleu : fenêtre")
    p2.triad(p2.fig.axes[0], None, [(-1, 0, "Y"), (0, 1, "Z")], 0, cote="gauche"); p2.triad(p2.fig.axes[1], None, [(-1, 0, "X"), (0, 1, "Z")], 0)
    p2.note("INFO", "Coupe C : vraies sections obliques (TQ1 = cornière acier 40×40×3, détail B:4.5). Coupe D : mur/ossature/Fen-C à X = −45..0mm (à droite de X = 0) ; traits à 45 et 600 = L7 et PT/Tv4.")
    return [p2]

@chap("C:2.1", "Tableau des fixations")
def c21(n):
    rows = [[r, v, q, e, c, nt] for r, v, q, e, c, nt in M.FIXATIONS]
    tot = collections.Counter()
    for r, v, q, e, c, nt in M.FIXATIONS: tot[v] += q
    rows.append(["Total", " ; ".join(f"{v} : {q}" for v, q in tot.items()), "", "", "", "hors vis de liaison de Tv4, de AP2 et tourillons, pas encore définies"])
    out = table_pages("C:2.1", "Tableau des fixations", n, ["Réf.", "Vis", "Qté", "Élément", "Fixé sur", "Position et remarque"], rows, [.10, .13, .05, .12, .14, .46], fs=6.8, ast="C:2.1",
                      sub="Vis par fixation, élément fixé et position (voir schémas C:1.1 à C:1.4)")
    for i, pg in enumerate(out):                                   # page du tableau de chaque vis F (légendes de C:1.1 à C:1.3)
        for t in pg.texts:
            m = re.fullmatch(r"F(\d+)(?:-F(\d+))?", t.get_text())
            if m: lib.CTX["elem"].update({f"F{j}": n + i for j in range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1)})
    lib.CTX["elem"].update({f"EQ{j}": n for j in range(1, 5)})
    return out

@chap("C:2.2", "Avant-trous et contrôles")
def c22(n):
    pt = [["5×80", "Ø3,5mm", "Ø5mm (tête fraisée)", "FM1–FM2, Tm6, L7 → ossature (traverser bande Tescon/butyle ; L7 : 80−45−5 = 30mm prise ; C:1.2, C:3.2–C:3.3)"],
          ["Équerre L 25×20×2", "Ø2,5mm", "—", "EQ1–EQ4 (F10–F13) : aile 25 sur chant sud FM3 + aile 20 sur plat V3 (Z 220, 445, 670, 890 ; 4 vis 4×30/éq. ; C:1.3)"],
          ["5×70 + MS", "Ø3,5mm", "Ø5mm", "LM, L1–L5 → plancher peuplier 24mm + mastic-colle MS (4:C) ; bouts L1/L2 à X 1200mm (marge 38mm ; C:3.2)"],
          ["4×50", "Ø2,5mm", "Ø4mm", "W1/W2 (PTa → M4 en biais ≈ 17°, essai chute préalable ; B:4.4) et Tv2 → Tv1"],
          ["4×40", "Ø2,5mm", "Ø4mm", "M5 → FM1 (colle D3 + vis) et AP2-haut → Tv4 (3:A ; A:4.2)"],
          ["4×30", "Ø2,5mm", "—", "Platine PL1/PL2 (Ø4,5mm) → S1 (35mm) ; voir B:4.5"],
          ["4×25 (métal/bois)", "Ø2,0–2,5mm", "Ø4,5mm (acier)", "Cornière TQ1 40×40×3 → M8 bouleau 21mm par dessous (5:A ; B:4.5)"],
          ["Soudure", "—", "—", "PL1/PL2 alignées (0 débord X) soudées sur cornière TQ1 (16:C ; B:4.4–B:4.5) ; meuler proprement"],
          ["Trous tests", "Ø2,0mm", "—", "Repérage des montants et traverses avant toute fixation murale (C:3.2)"]]
    return table_pages("C:2.2", "Tableau des avant-trous et contrôles", n, ["Vis / opération", "Avant-trou", "Perçage traversant", "Précaution / contrôle"], pt, [.17, .12, .16, .55], fs=6.9,
                       sub="Diamètres de perçage recommandés (sapin, contreplaqué et acier)",
                       note=("NE PAS OUBLIER", "Contrôles avant serrage : aplomb mur, jeu frigo ≥ 19mm sous Tv4 (A:4.1), jeu coulisses 13,5mm/côté (45kg, ép. 12,7mm ; B:4.4), marge L1/L2 = 38mm du bout (C:3.2)."))

@chap("C:2.3", "Éléments de fixation")
def c23(n):
    rows = []
    for k in ("FM1", "FM2", "FM3", "Tm6", "TQ1", "PL1", "PL2", "L7", "Tv4", "Tv5", "Tv6", "AP1", "AP2", "AP3", "AP4"):
        p = M.PIECES[k]; d = dims3(k); b = p.box
        rows.append([k, p.desc, p.mat, f"{d[0]:g} × {d[1]:g} × {d[2]:g}mm", f"X {b[0]:g}–{b[1]:g} ; Y {b[2]:.0f}–{b[3]:.0f} ; Z {b[4]:g}–{b[5]:g}", p.role])
    rows += [["EQ1–EQ4", "4 équerres d'angle L 25×20×2", "Acier zingué", "25 × 20 × 2mm (larg. 20)", "Z 220, 445, 670, 890 (chant sud FM3 / V3)", "F10–F13 (voir C:1.3) ; 4 vis 4×30/éq."],
             ["Mastic-colle MS", "MS-polymère continu", "—", "1 cartouche", "sous LM et L1–L5 (+ AP2 bas)", "4:C / 3:A (voir C:3.2–C:3.3)"],
             ["Bande de joint", "Tescon Vana ou butyle, 50mm", "—", "≈ 2 m", "sous FM1 (400mm), FM2 (400mm), FM3 (1104mm)", "vis 5×80 à travers, patch sous chaque tête"],
             ["Paumelles", "3 de surface", "—", "—", "Z 180, 565, 950 sur FM3 et PP", "PP jeu 3mm côté FM3 (18:A, V9)"]]
    return table_pages("C:2.3", "Éléments de fixation", n, ["ID", "Désignation", "Matériau", "Dimensions", "Position", "Rôle"], rows, [.08, .20, .13, .15, .22, .22], fs=6.5, sub="Tasseaux, platines, bande de joint et paumelles")

# ------------------------------------------------------------------ Document A, chap. 3 : Éléments et aménagement
@chap("A:3.1", "Penderie et tiroirs", late=True)
def c31a(n):
    from matplotlib.patches import Circle
    pg = Page("Penderie (coupe Y-Z à X 100mm) et tiroirs T1-T3 (coupe à X 580mm)", "A:3.1", n, sub="Penderie, tringle, étagères E3–E4 prolongées (CL2 ajourée), niches, tiroirs et frigo")
    def tringle(a):
        tr = M.TRINGLE
        a.add_patch(Circle((-tr["y"], tr["z"]), tr["diam"] / 2, fc="#888", ec="#000", lw=0.8, zorder=5))
    i1 = small_cut(pg, R1, 0, 100, "X", (-950, 100), (-100, 2100), list(range(-750, 101, 250)), list(range(0, 2001, 250)), "Y (mm)", "Z (mm)", lambda v: f"{-v:g}",
                   f"Coupe à X 100mm : penderie P, E3–E4 (tringle Z {M.TRINGLE['z']}mm)", avant=tringle, extra=[("Tringle", (-M.TRINGLE["y"], M.TRINGLE["z"]))],
                   inline=[("FRIGO", (50, 410))])
    i2 = small_cut(pg, R2, 0, 580, "X", (-950, 100), (-100, 1300), list(range(-750, 101, 250)), list(range(0, 1301, 250)), "Y (mm)", "Z (mm)", lambda v: f"{-v:g}",
                   "Coupe à X 580mm : N4, tiroirs, PT/PTa, Tv4, FRIGO",
                   inline=[("FRIGO", (50, 410)), ("CT1", (-460, 127)), ("CT2", (-460, 345)), ("CT3", (-460, 568))])
    legende_coupes(pg, (i1, i2), "A:3.1", n)
    pg.triad(pg.fig.axes[0], None, [(-1, 0, "Y"), (0, 1, "Z")], 0, cote="gauche")
    pg.triad(pg.fig.axes[1], None, [(-1, 0, "Y"), (0, 1, "Z")], 0)
    pg.ast("A:3.1"); pg.note("ATTENTION", f"Tringle Ø{M.TRINGLE['diam']}mm à Z {M.TRINGLE['z']}mm (58,5mm libres sous Ta12/Ta13). Joue murale J10/J10b/J10h (CP marine 5, X 0–5, PT→M8, passage FM2 Z 975–1045) ;\nE3–E5 en CP 10 à X 5–435 (430mm), E3 Y 363 / E4 Y 365mm via CL2 ajourée. Tiroirs : jeu 13,5/15,5mm (17:A), vis coulisses CM3 ≤ 10mm.")
    return [pg]

@chap("A:3.2", "Niches et étagères", late=True)
def c32a(n):
    pg = Page("Niches N1 à N4 (vue SUD) et étagères", "A:3.2", n, sub="Position des niches et de leurs étagères")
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
    for nm in ("N1", "N2", "N3", "N4", "N5"): lib.CTX["elem"][nm] = n
    for k, p in M.PIECES.items():
        if p.grp != "E" and k not in ("M1", "M2", "M4", "CM1", "CM2", "CM3", "CM4"): continue
        v = lib.visible("SUD", k)
        if k.startswith("CM"):
            b = M.PIECES[k].box; v = ((b[0] + b[1]) / 2, {"CM1": 102, "CM2": 320, "CM3": 550, "CM4": 770}[k])
        if v and xw[0] < v[0] < xw[1] and yw[0] < v[1] < yw[1]: items.append((k, v)); ent.append((k, p.desc))
    mg = lib.marge(rect, (940, 1020)); lib.clip(a, xw, yw, (mg, mg))
    placed = {nm for nm, pos in items if nm in ("N1", "N2", "N3", "N4") and lib.inline_label(pg, a, nm, *pos, fs=6.0, fc=None)}
    lib.side_labels(pg, a, [i for i in items if i[0] not in placed], xl=xw[0] - 45, xr=xw[1] + 45, fs=5.7)
    lib.legend(pg, (0.725, 0.41, 0.265, 0.49), ent, "A:3.2", n)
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
    pg.text(t, 0, 0.115, lib.u("N5 : Y 375–562,5, Z 1125–1329 ; repose sur M5 prolongée (E6 supprimée, 19:A), fermée au sud (CM6), fenêtre ouverte dans J6 (Z 1140–1314, B:4.1)."), fontsize=6.8, va="center")
    pg.text(t, 0, 0.04, lib.u("N4 : fermée côté cuisine (nord, Y 300–305) par FN4 en CP marine 5 (188 × 197 × 5mm, collé D3 sous Ta14). Étagères C7–C8 (CP 10, 430mm, X 5–435) : E3 Y 363 / E4 Y 365 sur Ta15/Ta16 ; CL2 ajourée (B:4.3)."), fontsize=6.5, va="center")
    pg.ast("A:3.2"); pg.note("ATTENTION", "Fonds de N1/N2 sur planchers E7/E8 (V1) ; stabilité de la volée 1 sans J1, J2, J4 : à contrôler avant collage (V4, C:3.3).")
    return [pg]

def sapin_keys(): return [k for k, p in M.PIECES.items() if p.mat.startswith("Sapin") or p.grp in ("PL", "FM", "TQ")]

@chap("A:3.3", "Renforts en sapin (vue de dessus)", late=True)
def c33a(n):
    pg = Page("Renforts en sapin : vue de dessus (sapin gris foncé, panneaux transparents)", "A:3.3", n, sub="Sections et longueurs des tasseaux de renfort"); a = pg.ax(lib.PLAN)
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
    lib.legend(pg, lib.LEG, ent, "A:3.3", n, note="orange : ossature du mur ; bleu pâle : évier")
    return [pg]

@chap("A:3.4", "Renforts : perspective depuis le sud-est", late=True)
def c34a(n):
    pg = Page("Renforts : perspective depuis le sud-est (sapin et platines)", "A:3.4", n, sub="Position des renforts, cornière TQ1 (L réel), PL1/PL2 soudées et taquets"); a = pg.ax(lib.PLAN)
    keys = [k for k in sapin_keys() if k not in M.ENVIRONNEMENT]
    iso.draw_iso(pg, a, "SE", keys=keys + ["M8"], ossature=True, fenetres=False, mezzanine=False, zmax=2200, alpha_keys={"M8": 0.45})
    iso.triad_iso(pg, a, "SE")
    ids = iso.label_ids(pg, a, "SE", ["FM1", "FM2", "FM3", "Tm6", "TQ1", "PL1", "PL2", "L7", "Tv3", "Tv4", "Tv5", "Tv6", "AP1", "AP2", "AP3", "AP4", "LM", "L1", "L2", "L3", "L4", "L5", "Ta14", "Ta15", "Ta16"], fs=5.8)
    lib.legend(pg, lib.LEG, [(k, M.PIECES[k].desc) for k in ids], "A:3.4", n, note="orange : ossature ; M8 transparente (TQ1 en L réel, détail B:4.5)")
    return [pg]

# ------------------------------------------------------------------ Document B, chap. 1 : Nomenclature
@chap("B:1.1", "Tableau des éléments")
def c11b(n):
    def ligne(k):
        if k in TIROIRS:
            mat, desc, (a_, b_, c_) = TIROIRS[k]
            return [k, desc + " (indicatif)", mat, f"{a_:g} × {b_:g} × {c_:g}mm", "—", "—", "—"]
        p = M.PIECES[k]; d = dims3(k)
        if k == "J6":
            bx = [M.PIECES[j].box for j in JOUE]
            return [k, "Joue unique en gradins C6-C8 (fenêtre N5)", p.mat, f"{d[0]:g} × {d[1]:g} × {d[2]:g}mm", f"{bx[0][0]:g}–{bx[0][1]:g}mm", f"{min(b[2] for b in bx):.0f}–{max(b[3] for b in bx):.0f}mm", f"{min(b[4] for b in bx):g}–{max(b[5] for b in bx):g}mm"]
        return [k, p.desc, p.mat, f"{d[0]:g} × {d[1]:g} × {d[2]:g}mm", f"{p.box[0]:g}–{p.box[1]:g}mm", f"{p.box[2]:.0f}–{p.box[3]:.0f}mm", f"{p.box[4]:g}–{p.box[5]:g}mm"]
    rows, ens_de = [], {}
    for nom, desc, ids in ENSEMBLES:                       # lot D : groupé par ensemble, pas par caisson
        titre = f"§ {nom} : {desc}"; rows.append([titre] + [""] * 6); ens_de[titre] = nom
        for k in ids: rows.append(ligne(k)); ens_de[k] = nom
    out = table_pages("B:1.1", "Tableau des éléments", n, ["ID", "Désignation", "Matériau", "Dim. (emprise)", "X", "Y", "Z"], rows, [.08, .26, .17, .17, .10, .11, .11], fs=6.6, sub="Pièces regroupées par ensemble : matériau, dimensions et position", grp=lambda r: ens_de[r[0]])
    for i, pg in enumerate(out):
        for t in pg.texts:
            if t.get_text() in M.PIECES: lib.CTX["elem"][t.get_text()] = n + i
    return out

@chap("A:4.3", "Évier et robinet")
def evier_page(n):
    """A:4.3 : évier et robinet (D15 / D19, positions validées le 20/12) : dessus et coupe au droit du robinet"""
    from matplotlib.patches import Circle
    E = M.EVIER; R = E["robinet"]; kx0, kx1, ky0, ky1 = E["contour"]; cx0, cx1, cy0, cy1 = E["decoupe"]; rb = E["rainure"]
    pg = Page("Évier et robinet : position, découpe et rainure", "A:4.3", n, sub="Évier posé sur le plan : découpe sous le bac, rainure sous la paillasse (découpes B:2.5)")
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
    lib.legend(pg, (0.80, 0.34, 0.19, 0.54), ent, "A:4.3", n, note="rainure : largeur et profondeur à relever", xn=0.34)
    pg.note("INFO", f"Évier à 40mm de la cloison SDB et du chant avant. Ouvrant Fen-C ép. {M.FENETRES_OUVRANT_EP['Fen-C']}mm vérifié IRL (passage OK). Découpe du bac : contour −12mm/côté (voir B:2.5 et B:4.3).")
    return [pg]

@chap("A:4.2", "Cadre autoportant cuisine", late=True)
def cadre_cuisine_page(n):
    """A:4.2 : cadre autoportant cuisine isolé — vue EST + perspective NE (PT, FRIGO et EVIER en repère)"""
    pg = Page("Cadre et meuble évier affleurant X 600", "A:4.2", n, sub="Cadre sapin 27×45 reculé 15mm (3:A) + façade affleurante PEv/BTv/FAP2, JEv, FTk (15 cm), PlEv et Plth")
    cadre = ["L7", "Tv4", "Tv5", "Tv6", "AP1", "AP2", "AP3", "AP4"]
    habillage = ["PEv", "BTv", "FAP2", "JEv", "FTk", "PlEv", "Plth"]
    # ---- gauche : vue EST du cadre + meuble évier (PEv/BTv/FAP2 en repère contour, cadre plein derrière)
    a = pg.fig.add_axes((0.055, 0.16, 0.39, 0.70)); a.set_aspect("equal", adjustable="box")
    lib.draw_vue(pg, a, "EST", pieces=set(cadre + ["PlEv", "JEv", "FTk", "Plth"]), evier=True)
    # contours pointillés de PT, FRIGO et façades affleurantes PEv/BTv/FAP2
    for k_, ec_, ls_, fc_ in (("PT", "#222", (0, (4, 2)), "none"), ("FRIGO", "#666", (0, (2, 2)), "#efefef"),
                              ("PEv", "#1f4fd8", (0, (3, 1.5)), "none"), ("BTv", "#1f4fd8", (0, (3, 1.5)), "none"),
                              ("FAP2", "#1f4fd8", (0, (3, 1.5)), "none")):
        b = M.PIECES[k_].box
        a.add_patch(Rectangle((-b[3], b[4]), b[3] - b[2], b[5] - b[4], fc=fc_, ec=ec_, lw=0.8 if ec_ == "#1f4fd8" else 0.75, ls=ls_, alpha=0.55 if k_ == "FRIGO" else 1.0, zorder=1.9 if ec_ == "#1f4fd8" else 1.8))
    fr = M.PIECES["FRIGO"].box
    pg.text(a, -(fr[2] + fr[3]) / 2, 420, "FRIGO\n595×818\n(niche 600)", fontsize=5.3, ha="center", va="center", color="#444", zorder=3)
    dim(pg, a, (-250, 120), (350, 120), 0, "600", fs=5.8)
    dim(pg, a, (-300, -65), (920, -65), 0, "1220", fs=5.8)
    dim(pg, a, (965, 0), (965, 837), 0, "837", fs=5.4, horiz=False)
    dim(pg, a, (965, 837), (965, 882), 25, "45", fs=5.0, horiz=False)
    dim(pg, a, (-210, 818), (-210, 837), -20, "19", fs=5.0, horiz=False)
    ticks(a, [-300, 0, 250, 350, 600, 920], [0, 67, 250, 650, 818, 837, 855, 882, 900, 1200], "Y (mm) : salon à gauche, SDB à droite", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    lib.positions(a, [-300, -250, 350, 893, 920], [0, 70, 650, 818, 837, 855, 882, 900], fx=lambda v: f"{-v:g}", tol=28, tolx=48)
    lib.clip(a, (-420, 1020), (-110, 1260), (140, 140))
    items_e = []
    for k in cadre:
        b = M.PIECES[k].box; items_e.append((k, (-(b[2] + b[3]) / 2, (b[4] + b[5]) / 2)))
    for k, pt_ in (("PEv", (636, 475)), ("BTv", (50, 860)), ("FAP2", (-275, 440)), ("PlEv", (636, 61)), ("Plth", (636, 35)), ("FTk", (636, 330))):
        items_e.append((k, pt_))
    E = M.EVIER; ev_pt = (-(E["contour"][2] + E["contour"][3]) / 2, 906)
    if not lib.inline_label(pg, a, "EVIER", 661, 766, fs=5.5, fc=None):
        items_e.append(("EVIER", ev_pt))
    lib.side_labels(pg, a, items_e, xl=-460, xr=1080, mid=250, fs=5.2)
    pg.text(a, 0.5, 1.02, "vue EST (cadre reculé 15mm, façades affleurantes en bleu)", transform=a.transAxes, ha="center", fontsize=6.6, weight="bold")
    pg.triad(a, None, [(-1, 0, "Y"), (0, 1, "Z")], 0, cote="gauche")
    # ---- droite : perspective NE du cadre + meuble évier (PEv en contour semi-transparent pour voir FTk/PlEv/JEv)
    b_ax = pg.fig.add_axes((0.475, 0.16, 0.30, 0.70)); b_ax.set_aspect("equal", adjustable="box"); b_ax.axis("off")
    iso.draw_iso(pg, b_ax, "NE", keys=cadre + ["JEv", "FTk", "PlEv", "Plth", "BTv", "FAP2"], color_mode="bois", ossature=True, fenetres=False, mezzanine=False, ylim=(-960, 360), zmax=1260, evier=True)
    pv = M.PIECES["PEv"].box
    iso.solid(b_ax, "NE", [(pv[0], pv[2]), (pv[1], pv[2]), (pv[1], pv[3]), (pv[0], pv[3])], pv[4], pv[5], "#d8d0c0", ec="#1f4fd8", lw=0.65, z=3.1, alpha=0.22)
    pt = M.PIECES["PT"].box
    b_ax.add_patch(Polygon([iso.proj("NE", x, y, pt[5]) for x, y in ((0, -920), (600, -920), (600, 300), (450, 300), (450, 250), (0, 250))],
                           fc="#d9e0e8", ec="#333", lw=0.7, ls="--", alpha=0.22, zorder=3.4))
    iso.solid(b_ax, "NE", [(fr[0], fr[2]), (fr[1], fr[2]), (fr[1], fr[3]), (fr[0], fr[3])], 0, fr[5], "#d8d8d8", ec="#555", lw=0.45, z=1.8, alpha=0.35)
    iso.triad_iso(pg, b_ax, "NE")
    iso.label_ids(pg, b_ax, "NE", cadre + ["BTv", "FAP2", "JEv", "FTk", "PlEv", "FRIGO"], fs=5.2)
    auto_label(pg, b_ax, "EVIER", iso.proj("NE", (E["decoupe"][0] + E["decoupe"][1]) / 2, (E["decoupe"][2] + E["decoupe"][3]) / 2, 912), fs=5.5)
    pg.text(b_ax, 0.5, 1.02, "perspective NE (PEv translucide : intérieur visible)", transform=b_ax.transAxes, ha="center", fontsize=6.6, weight="bold")
    # ---- légende à droite
    ent = [(k, M.PIECES[k].desc) for k in cadre + habillage] + [("FRIGO", "Frigo 595×545×818 (jeu 19mm)"), ("EVIER", "Évier 757×450 (bac Z 650–882)")]
    lib.legend(pg, (0.785, 0.19, 0.205, 0.69), ent, "A:4.2", n, note="affleurant X 600 — CP marine 5 / CP 10", xn=0.28)
    pg.note("INFO", "Cadre reculé 15mm (Tv4 X 558–585, AP1–AP3 X 540–585) : PEv (charnières Ø35 côté frigo Y −354, jeu 4mm), BTv et FAP2 affleurants X 600. Poubelle coulissante utile : 511 × 435 × 583mm (FTk à 15 cm, Z 0–650) — plan rapproché porte ouverte en A:4.5.")
    return [pg]

@chap("A:4.1", "Plan de travail et appuis", late=True)
def c41a(n):
    pg = Page("Plan de travail et ses appuis : dessus et vue EST", "A:4.1", n, sub="Plan de travail, appuis, évier et jeu au-dessus du frigo")
    seen = []
    def pointilles(a, k, r):
        a.add_patch(Rectangle((r[0], r[2]), r[1] - r[0], r[3] - r[2], fc="none", ec="#000", lw=0.7, ls=(0, (3, 2)), zorder=6))
    a = pg.fig.add_axes((0.045, 0.13, 0.27, 0.75)); a.set_aspect("equal", adjustable="box")
    lib.draw_dessus(pg, a, evier=True)
    ticks(a, list(range(0, 801, 200)), list(range(-400, 1101, 200)), "X (mm)", "Y (mm) : mezzanine en haut", yfmt=FMT_Y)
    pg.text(a, 0.5, 1.02, "vue de dessus", transform=a.transAxes, ha="center", fontsize=7.5, weight="bold")
    items = []
    for k in ("PT", "PTa", "L7", "Tv4", "Tv6", "AP2", "FRIGO", "FTk", "JEv", "PlEv", "Ta14", "J6"):
        x0, x1, y0, y1, *_ = M.PIECES[k].box; p = lib.visible("DESSUS", k)
        if p is None:
            r = (x0, x1, max(-y1, -400), min(-y0, 1100)); pointilles(a, k, r)
            p = ((r[0] + r[1]) / 2, (r[2] + r[3]) / 2 if k in ("FTk", "JEv", "PlEv") else r[2] + (r[3] - r[2]) * 0.3)
        items.append((k, p)); seen.append(k)
    E = M.EVIER; items.append(("EVIER", ((E["decoupe"][0] + E["decoupe"][1]) / 2, -(E["decoupe"][2] + E["decoupe"][3]) / 2)))
    Rd = lib.rects("DESSUS", ("PT", "PTa", "L7", "Tv4", "Tv6"))
    lib.cotes(pg, a, [(r[0], r[1], r[2]) for r in Rd.values()], -330, -35, minlen=40, maxrows=3, fs=5.4)
    lib.cotes(pg, a, [(max(r[2], -400), min(r[3], 1100), r[1]) for r in Rd.values()], 650, 45, horiz=False, minlen=40, maxrows=3, fs=5.4)
    lib.positions(a, [v for r in Rd.values() for v in r[:2]], [v for r in Rd.values() for v in r[2:]], fy=FMT_Y, tol=25, tolx=80, rot=0)
    lib.clip(a, (-100, 800), (-400, 1100), (230, 0))
    placed_d = set()
    for k, pos in (("EVIER", (335, 661)), ("FRIGO", (270, -100)), ("PT", (260, 40))):
        if lib.inline_label(pg, a, k, *pos, fs=5.7, fc=lib.PALE if k == "EVIER" else None, pad=0.6):
            placed_d.add(k)
    lib.side_labels(pg, a, [i for i in items if i[0] not in placed_d], xl=-160)
    b = pg.fig.add_axes((0.365, 0.13, 0.385, 0.75)); b.set_aspect("equal", adjustable="box")
    lib.draw_vue(pg, b, "EST", pieces=set(M.PIECES) - {"CT1", "CT2", "CT3"}, evier=True)
    ticks(b, list(range(-400, 1001, 200)), list(range(0, 1501, 250)), "Y (mm)", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    pg.text(b, 0.5, 1.02, "vue EST (salon à gauche, mezzanine à droite)", transform=b.transAxes, ha="center", fontsize=7.5, weight="bold")
    items = []
    for k in ("PT", "L7", "Tv4", "Tv5", "Tv6", "BTv", "FAP2", "PEv", "Plth", "AP1", "AP2", "AP3", "AP4", "FRIGO", "CL2"):
        h0, h1, z0, z1 = lib.box_rect("EST", M.PIECES[k].box); h0, h1 = max(h0, -400), min(h1, 1000); p = lib.visible("EST", k)
        if p is None: pointilles(b, k, (h0, h1, z0, z1))
        items.append((k, ((h0 + h1) / 2, (z0 + z1) / 2) if p is None or not -400 < p[0] < 1000 else p)); seen.append(k)
    items.append(("EVIER", (-(E["contour"][2] + E["contour"][3]) / 2, 906)))
    Re = lib.rects("EST", ("PT", "L7", "Tv4", "FRIGO", "CL2"))
    lib.cotes(pg, b, [(max(Re[k][0], -400), min(Re[k][1], 1000), 900) for k in ("PT", "L7", "Tv4", "FRIGO")], 1250, 45, minlen=40, maxrows=3, fs=5.4)
    lib.cotes(pg, b, [(Re[k][2], Re[k][3], Re[k][1]) for k in ("FRIGO", "CL2")], 420, 45, horiz=False, minlen=40, maxrows=2, fs=5.4)
    lib.positions(b, [v for r in Re.values() for v in (max(r[0], -400), min(r[1], 1000))], [0] + [v for r in Re.values() for v in r[2:]], tol=45, tolx=85, fx=lambda v: f"{-v:g}", rot=0)
    lib.clip(b, (-400, 1000), (-60, 1500), (0, 320))
    placed_e = set()
    for k, pos in (("FRIGO", (80, 420)), ("PEv", (636, 475)), ("Plth", (636, 35)), ("BTv", (50, 859.5)), ("EVIER", (680, 766))):
        if lib.inline_label(pg, b, k, *pos, fs=5.2 if k == "BTv" else 5.7, fc="white" if k == "BTv" else None, pad=0.25):
            placed_e.add(k)
    pg.texts.append(b.text(-275, 610, "FAP2", fontsize=5.1, ha="center", va="center", weight="bold", color="#111", rotation=90, zorder=9.2))
    placed_e.add("FAP2")
    lib.side_labels(pg, b, [i for i in items if i[0] not in placed_e], xr=1070)
    ent = [(k, M.PIECES[k].desc) for k in M.PIECES if k in seen] + [("EVIER", "Évier 757×450 (bac + robinet)")]
    lib.legend(pg, (0.765, 0.22, 0.22, 0.66), ent, "A:4.1", n, note="tirets : cachée ; bleu pâle : évier")
    pg.triad(a, None, [(1, 0, "X"), (0, 1, "−Y")], 0, cote="gauche")
    pg.triad(b, None, [(-1, 0, "Y"), (0, 1, "Z")], 0)
    pg.ast("A:4.1"); pg.note("ATTENTION", "Jeu frigo : 64mm sous PT, 19mm sous Tv4 (masqué par BTv). Façade affleurante X 600 (PEv, BTv, FAP2, Plth) ; voir A:4.2 (cadre isolé + intérieur), A:4.3 (évier/robinet) et A:4.4.")
    return [pg]

@chap("A:4.4", "Tableau plan de travail et appuis")
def c44a(n):
    rows = []
    for k in ("PT", "PTa", "L7", "Tv4", "Tv5", "Tv6", "AP1", "AP2", "AP3", "AP4", "PEv", "BTv", "FAP2", "JEv", "FTk", "PlEv", "Plth", "Ta14", "FRIGO"):
        p = M.PIECES[k]; d = dims3(k); rows.append([k, p.desc, p.mat, f"{d[0]:g} × {d[1]:g} × {d[2]:g}mm", p.role])
    E = M.EVIER; R = E["robinet"]
    rows += [["EVIER", "Évier (bac + paillasse), posé sur le plan", "—", f"{E['contour'][3] - E['contour'][2]:g} × {E['contour'][1] - E['contour'][0]:g} × {E['bac_profondeur']:g}mm", "Bac côté cloison SDB, paillasse côté frigo ; voir A:4.3"],
             ["ROBINET", "Robinet col de cygne", "—", f"ø{R['percage']:g} × {R['hauteur']:g}mm de haut", "Sur le plan, entre l'évier et le mur (voir A:4.3)"]]
    tp = table_pages("A:4.4", "Plan de travail : pièces, appuis et meuble évier", n, ["ID", "Désignation", "Matériau", "Dimensions", "Rôle"], rows, [.07, .24, .20, .17, .32], fs=6.3, sub="Cadre reculé 15mm et meuble évier affleurant X 600")
    for i, g in enumerate(tp):
        for t in g.texts:
            if t.get_text() in ("EVIER", "ROBINET"): lib.CTX["elem"][t.get_text()] = n + i
    return tp

@chap("A:4.5", "Détail porte PEv, charnières et poubelle", late=True)
def detail_pev_page(n):
    """A:4.5 : plan rapproché porte sous évier PEv ouverte, fixation des 2 charnières Ø35 (recouvrement 28mm) et poubelle coulissante en transparence."""
    import math
    from matplotlib.patches import Arc, Circle
    pg = Page("Porte sous évier PEv : charnières et poubelle coulissante", "A:4.5", n,
              sub="Plan rapproché porte ouverte (95°), détail fixation charnières Ø35 sur JEv/AP1 et pose poubelle sur PlEv")

    # Données géométriques issues du modèle
    pev = M.PIECES["PEv"].box      # (585, 600, -918, -354, 70, 880)
    ap1 = M.PIECES["AP1"].box      # (540, 585, -377, -350, 0, 837)
    ap3 = M.PIECES["AP3"].box      # (540, 585, -920, -893, 0, 837)
    jev = M.PIECES["JEv"].box      # (55, 585, -382, -377, 0, 837)
    ftk = M.PIECES["FTk"].box      # (145, 150, -893, -382, 0, 650)
    plev = M.PIECES["PlEv"].box    # (150, 585, -893, -382, 55, 67)
    plth = M.PIECES["Plth"].box    # (585, 590, -918, -354, 0, 70)
    tv4 = M.PIECES["Tv4"].box      # (558, 585, -920, 300, 837, 882)
    pt = M.PIECES["PT"].box        # (0, 600, -920, 250, 882, 900)
    fr = M.PIECES["FRIGO"].box     # (55, 600, -345, 250, 0, 818)
    E = M.EVIER; bz0, bz1 = E["bac_z"]; cx0, cx1, cy0, cy1 = E["decoupe"]

    # Enveloppe maxi poubelle coulissante (modèle commercial ≤ L 450 × P 425 × H 470 mm)
    # Posée sur PlEv (Z 67), centrée côté SDB avec marge charnière côté JEv (Y −382)
    pb_x0, pb_x1 = 155, 580        # P = 425 mm (sur 435 mm utiles PlEv)
    pb_y0, pb_y1 = -872, -422      # L = 450 mm (marge 40 mm côté charnières Y −382, 21 mm côté AP3)
    pb_z0, pb_z1 = 67, 537         # H = 470 mm (jeu 113 mm sous le bac évier Z 650)

    # Rotation porte PEv ouverte à 95° autour du pivot (592, -354) côté frigo
    ang = math.radians(95)
    piv = (590.0, -354.0)
    def rot_door(x, y):
        dx, dy = x - piv[0], y - piv[1]
        return (piv[0] + dx * math.cos(ang) - dy * math.sin(ang),
                piv[1] + dx * math.sin(ang) + dy * math.cos(ang))
    pev_open_xy = [rot_door(pev[0], pev[3]), rot_door(pev[1], pev[3]), rot_door(pev[1], pev[2]), rot_door(pev[0], pev[2])]
    hinge_zs = (190, 760)          # 120 mm des bords haut/bas de PEv (Z 70 et 880)

    # ================================================================
    # 1) HAUT-GAUCHE : Coupe horizontale à Z 190 mm (PEv ouverte à 95°)
    # ================================================================
    a1 = pg.fig.add_axes((0.045, 0.505, 0.375, 0.365)); a1.set_aspect("equal", adjustable="box")
    # Plan de dessus (−Y en haut : SDB en haut, frigo en bas)
    def rect_h(ax, x0, x1, y0, y1, **kw):
        ax.add_patch(Rectangle((x0, -y1), x1 - x0, y1 - y0, **kw))
    rect_h(a1, plev[0], plev[1], plev[2], plev[3], fc="#f5f3ee", ec="#777", lw=0.6, zorder=1.2)
    rect_h(a1, ftk[0], ftk[1], ftk[2], ftk[3], fc="#cfc8bc", ec="#222", lw=0.7, hatch="////", zorder=2.2)
    rect_h(a1, jev[0], jev[1], jev[2], jev[3], fc="#dfd7c8", ec="#222", lw=0.7, zorder=2.4)
    rect_h(a1, ap1[0], ap1[1], ap1[2], ap1[3], fc="#cfa968", ec="#222", lw=0.75, hatch="..", zorder=2.5)
    rect_h(a1, ap3[0], ap3[1], ap3[2], ap3[3], fc="#cfa968", ec="#222", lw=0.75, hatch="..", zorder=2.5)
    # Mur X=0 & cloison SDB Y=-920 (repères fins)
    a1.plot([0, 0], [220, 960], color="#f28c28", lw=2.2, alpha=0.7, zorder=1.0)
    a1.plot([0, 620], [920, 920], color="#555", lw=1.1, ls=(0, (5, 2)), zorder=1.5)
    # FRIGO (bord nord)
    rect_h(a1, fr[0], fr[1], fr[2], -250, fc="#e8e8e8", ec="#666", lw=0.7, ls=(0, (3, 2)), zorder=1.5)
    pg.text(a1, 355, 297, "FRIGO (Y −345)", fontsize=5.0, ha="center", va="center", color="#444", weight="bold", zorder=3)
    # Contour PT (X 600) et PEv fermée en pointillés
    a1.plot([600, 600], [240, 920], color="#333", lw=0.8, ls="--", zorder=2.0)
    rect_h(a1, pev[0], pev[1], pev[2], pev[3], fc="none", ec="#1f4fd8", lw=0.8, ls=(0, (3, 2)), zorder=2.8)
    # Arc d'ouverture 95° (fermée 90° -> ouverte −5° en repère écran X, −Y)
    a1.add_patch(Arc((piv[0], -piv[1]), 2 * 564, 2 * 564, angle=0, theta1=-5, theta2=90,
                     color="#1f4fd8", lw=0.65, ls=":", zorder=2.0))
    # Porte PEv ouverte à 95°
    a1.add_patch(Polygon([(x, -y) for x, y in pev_open_xy], fc="#d8c39b", ec="#1f4fd8", lw=1.0, zorder=3.6))
    # Poubelle coulissante en transparence + 2 rails + 4 vis de fixation sur PlEv
    rect_h(a1, pb_x0, pb_x1, pb_y0, pb_y1, fc="#78b7c9", ec="#1d5f75", lw=0.95, alpha=0.35, zorder=3.0)
    rect_h(a1, pb_x0, pb_x1, pb_y0, pb_y1, fc="none", ec="#1d5f75", lw=0.95, ls=(0, (4, 1.5)), zorder=3.1)
    for ry_ in (pb_y0 + 30, pb_y1 - 30):
        a1.plot([pb_x0 + 15, pb_x1 - 15], [-ry_, -ry_], color="#333", lw=1.2, zorder=3.2)
        for sx_ in (pb_x0 + 50, pb_x1 - 50):
            a1.add_patch(Circle((sx_, -ry_), 6, fc="#222", ec="white", lw=0.35, zorder=3.5))
    # Flèche de coulissement (+X)
    a1.annotate("", xy=(740, -(pb_y0 + pb_y1) / 2), xytext=(580, -(pb_y0 + pb_y1) / 2),
                arrowprops=dict(arrowstyle="->", color="#1d5f75", lw=1.1), zorder=4)
    pg.text(a1, 690, -(pb_y0 + pb_y1) / 2 + 24, "course ≈ 350", fontsize=4.8, ha="center", va="bottom", color="#1d5f75", weight="bold", zorder=4)
    # Charnière Ø35 (embase X 548 + bras vers porte ouverte)
    a1.add_patch(Rectangle((544, 377 - 4), 8, 8, fc="#333", ec="#111", lw=0.4, zorder=4.2))
    cup_o = rot_door(585, -376.5)
    a1.plot([548, cup_o[0]], [377, -cup_o[1]], color="#333", lw=1.5, zorder=4.1)
    a1.add_patch(Circle((cup_o[0], -cup_o[1]), 11, fc="#666", ec="#111", lw=0.5, zorder=4.3))
    # Cotes
    dim(pg, a1, (0, 955), (145, 955), 0, "145", fs=4.9)
    dim(pg, a1, (150, 955), (585, 955), 0, "435 (PlEv)", fs=4.9)
    dim(pg, a1, (155, 515), (580, 515), 0, "P ≤ 425", fs=4.9)
    dim(pg, a1, (90, -pb_y1), (90, -pb_y0), 0, "L ≤ 450", fs=4.9, horiz=False)
    dim(pg, a1, (515, 382), (515, 893), 0, "511 utile", fs=4.7, horiz=False)
    # Étiquettes propres
    auto_label(pg, a1, "FTk", (147.5, 820), unit=60, fs=5.0, offs=[(-1.1, 0.2), (-0.9, -0.7)])
    auto_label(pg, a1, "AP3", (562, 906), unit=60, fs=5.0, offs=[(1.1, 0.3), (0.2, 0.8)])
    auto_label(pg, a1, "JEv", (280, 379.5), unit=55, fs=5.0, offs=[(0.0, 0.9), (-1.0, 0.8)])
    auto_label(pg, a1, "PEv (95°)", (875, 295), unit=65, fs=5.0, offs=[(1.2, 0.7), (0.2, 1.3)])
    pg.text(a1, 355, -(pb_y0 + pb_y1) / 2 + 12, "poubelle\ntranslucide\n4 vis sur PlEv", fontsize=4.8, ha="center", va="center", color="#124658", weight="bold", zorder=4)
    pg.text(a1, 622, 780, "PEv\nfermée", fontsize=4.4, ha="left", va="center", color="#1f4fd8", zorder=4)
    ticks(a1, [0, 150, 400, 600, 800, 1000, 1150], [250, 400, 600, 800, 920], "X (mm)", "Y (mm) : SDB en haut", yfmt=FMT_Y)
    a1.set_xlim(-35, 1210); a1.set_ylim(210, 995)
    pg.text(a1, 0.5, 1.025, "coupe horizontale à Z 190 (PEv ouverte à 95°, poubelle en transparence)", transform=a1.transAxes, ha="center", fontsize=6.4, weight="bold")
    pg.triad(a1, None, [(1, 0, "X"), (0, 1, "−Y")], 0, cote="gauche")

    # ================================================================
    # 2) BAS-GAUCHE : Coupe verticale Y = −640 mm (hauteurs + fixation)
    # ================================================================
    a2 = pg.fig.add_axes((0.045, 0.13, 0.215, 0.305)); a2.set_aspect("equal", adjustable="box")
    a2.add_patch(Rectangle((0, 0), 640, 2, fc="#222", ec="none", zorder=1))
    a2.plot([0, 0], [0, 915], color="#f28c28", lw=2.2, alpha=0.7, zorder=1.0)
    # Pièces coupées
    for bx, fc_, ec_, ht_, zd_ in (
        (ftk, "#cfc8bc", "#222", "////", 2.2),
        (plev, "#dfd7c8", "#222", None, 2.3),
        (plth, "#dfd7c8", "#222", None, 2.3),
        (tv4, "#cfa968", "#222", "..", 2.4),
        (pt, "#8d9096", "#222", None, 2.5),
        (pev, "#d8c39b", "#1f4fd8", None, 2.6),
    ):
        a2.add_patch(Rectangle((bx[0], bx[4]), bx[1] - bx[0], bx[5] - bx[4], fc=fc_, ec=ec_, lw=0.7, hatch=ht_, zorder=zd_))
    # Bac évier (translucide bleu)
    a2.add_patch(Rectangle((cx0, bz0), cx1 - cx0, bz1 - bz0, fc="#c8e4ef", ec="#246680", lw=0.7, alpha=0.65, zorder=2.0))
    pg.text(a2, 285, (bz0 + bz1) / 2, "BAC ÉVIER\nZ 650–882", fontsize=4.4, ha="center", va="center", color="#1b4f64", weight="bold", zorder=3)
    # Poubelle coulissante en transparence + rail + vis traversantes dans PlEv
    a2.add_patch(Rectangle((pb_x0, pb_z0), pb_x1 - pb_x0, pb_z1 - pb_z0, fc="#78b7c9", ec="#1d5f75", lw=0.9, ls=(0, (4, 1.5)), alpha=0.35, zorder=2.5))
    a2.add_patch(Rectangle((pb_x0 + 10, pb_z0), pb_x1 - pb_x0 - 20, 14, fc="#444", ec="#111", lw=0.4, zorder=3.0))
    for sx_ in (pb_x0 + 50, pb_x1 - 50):
        a2.plot([sx_, sx_], [48, 80], color="#111", lw=1.0, zorder=3.5)
        a2.add_patch(Rectangle((sx_ - 6, 48), 12, 6, fc="#333", ec="none", zorder=3.6))  # écrou/rondelle sous PlEv
    pg.text(a2, 285, 315, "POUBELLE\nH ≤ 470\n(P ≤ 425)", fontsize=4.6, ha="center", va="center", color="#124658", weight="bold", zorder=3.2)
    # Repères charnières projetés sur le bord droit (Z 190 & Z 760)
    for hz in hinge_zs:
        a2.add_patch(Rectangle((540, hz - 14), 45, 28, fc="#666", ec="#111", lw=0.45, alpha=0.75, zorder=3.2))
        pg.text(a2, 526, hz, f"Ø35\nZ {hz}", fontsize=4.1, ha="right", va="center", color="#222", weight="bold", zorder=3.6)
    # Cotes verticales / horizontales
    dim(pg, a2, (0, 260), (145, 260), 0, "145", fs=4.7)
    dim(pg, a2, (460, 67), (460, 537), 0, "470", fs=4.5, horiz=False)
    dim(pg, a2, (460, 537), (460, 650), 0, "113", fs=4.5, horiz=False)
    dim(pg, a2, (625, 70), (625, 880), 0, "810", fs=4.7, horiz=False)
    dim(pg, a2, (46, 0), (46, 55), 0, "55", fs=4.2, horiz=False)
    auto_label(pg, a2, "FTk", (147.5, 480), unit=55, fs=4.6, offs=[(-1.1, 0.2), (-0.8, 1.0)])
    auto_label(pg, a2, "PlEv", (265, 61), unit=55, fs=4.5, offs=[(-0.5, -1.0), (0.8, -1.0)])
    auto_label(pg, a2, "Plth", (587.5, 35), unit=45, fs=4.4, offs=[(-1.1, 0.3), (-0.6, -0.8)])
    pg.text(a2, 72, 340, "zone\nsiphon\n15 cm", fontsize=4.2, ha="center", va="center", color="#665", zorder=3)
    ticks(a2, [0, 150, 300, 450, 600], [0, 70, 190, 537, 650, 760, 880], "X (mm)", "Z (mm)")
    a2.set_xlim(-35, 685); a2.set_ylim(-25, 960)
    pg.text(a2, 0.5, 1.03, "coupe verticale Y −640 (hauteurs)", transform=a2.transAxes, ha="center", fontsize=6.1, weight="bold")
    pg.triad(a2, None, [(1, 0, "X"), (0, 1, "Z")], 0)

    # ================================================================
    # 3) BAS-MILIEU : Zoom agrandi charnière Ø35 (porte fermée)
    # ================================================================
    a3 = pg.fig.add_axes((0.285, 0.13, 0.165, 0.305)); a3.set_aspect("equal", adjustable="box")
    # Coordonnées locales : X horizontal (525→618), −Y vertical (340→408)
    rect_h(a3, 525, 585, -382, -377, fc="#dfd7c8", ec="#222", lw=0.75, zorder=2.0)   # JEv 5 mm
    rect_h(a3, 540, 585, -377, -350, fc="#cfa968", ec="#222", lw=0.85, hatch="..", zorder=2.1)  # AP1 27×45
    rect_h(a3, 525, 600, -345, -340, fc="#e5e5e5", ec="#666", lw=0.7, ls="--", zorder=1.8)      # FRIGO
    rect_h(a3, 585, 600, -408, -354, fc="#d8c39b", ec="#1f4fd8", lw=1.0, zorder=2.5)            # PEv 15 mm
    # Cuvette Ø35 (prof. 12.5 mm, K = 5 mm -> Y −394 → −359, centre Y −376.5)
    rect_h(a3, 585, 597.5, -394, -359, fc="#8f969c", ec="#111", lw=0.65, zorder=3.0)
    # Embase verticale à X = 548 (37 mm derrière face interne PEv) + vis traversant JEv dans AP1
    rect_h(a3, 543, 553, -386, -382, fc="#555", ec="#111", lw=0.6, zorder=3.2)
    a3.plot([548, 548], [385, 360], color="#111", lw=1.4, zorder=3.3)              # vis 4×25 dans AP1
    a3.plot([548, 585], [384, 376.5], color="#333", lw=2.3, zorder=3.4)            # bras charnière
    a3.plot([585, 590], [376.5, 376.5], color="#111", lw=1.8, zorder=3.5)
    # Cotes précises
    dim(pg, a3, (548, 396), (585, 396), 0, "37", fs=4.9)
    dim(pg, a3, (609, 354), (609, 382), 0, "28", fs=4.9, horiz=False)
    dim(pg, a3, (609, 350), (609, 354), 0, "4", fs=4.5, horiz=False)
    dim(pg, a3, (531, 350), (531, 377), 0, "27", fs=4.5, horiz=False)
    dim(pg, a3, (531, 377), (531, 382), 0, "5", fs=4.2, horiz=False)
    # Repères texte
    pg.text(a3, 563, 363.5, "AP1", fontsize=4.9, ha="center", va="center", color="#222", weight="bold",
            bbox=dict(fc="#cfa968", ec="none", pad=0.4), zorder=3.5)
    pg.text(a3, 535, 388, "JEv", fontsize=4.5, ha="left", va="center", color="#333", weight="bold", zorder=3.5)
    pg.text(a3, 592.5, 401.5, "PEv\n15", fontsize=4.2, ha="center", va="center", color="#1f4fd8", weight="bold", zorder=3.5)
    pg.text(a3, 591, 356.5, "K=5", fontsize=3.8, ha="center", va="center", color="#111", zorder=3.6)
    pg.text(a3, 562, 342.5, "FRIGO", fontsize=4.2, ha="center", va="center", color="#555", zorder=3.0)
    pg.text(a3, 566, 389.5, "vis 4×25", fontsize=4.1, ha="center", va="center", color="#111", zorder=3.6)
    a3.set_xlim(522, 622); a3.set_ylim(337, 412)
    a3.set_xticks([540, 548, 585, 600]); a3.set_yticks([350, 354, 377, 382])
    a3.set_xticklabels(["540", "548", "585", "600"], fontsize=4.5); a3.set_yticklabels(["−350", "−354", "−377", "−382"], fontsize=4.4)
    a3.set_xlabel("X (mm)", fontsize=5.2, labelpad=1); a3.set_ylabel("Y (mm)", fontsize=5.2, labelpad=1)
    pg.text(a3, 0.5, 1.03, "zoom charnière Ø35 (recouvr. 28)", transform=a3.transAxes, ha="center", fontsize=6.1, weight="bold")

    # ================================================================
    # 4) CENTRE-DROIT : Perspective 3D NE rapprochée (PEv ouverte + poubelle translucide)
    # ================================================================
    b = pg.fig.add_axes((0.465, 0.145, 0.305, 0.725)); b.set_aspect("equal", adjustable="box"); b.axis("off")
    # Pièces pleines en fond / structure
    iso.solid(b, "NE", [(plev[0], plev[2]), (plev[1], plev[2]), (plev[1], plev[3]), (plev[0], plev[3])], plev[4], plev[5], "#dfd7c8", ec="#333", lw=0.5, z=1.6)
    iso.solid(b, "NE", [(ftk[0], ftk[2]), (ftk[1], ftk[2]), (ftk[1], ftk[3]), (ftk[0], ftk[3])], ftk[4], ftk[5], "#cfc8bc", ec="#333", lw=0.5, z=1.7, alpha=0.85, hatch="///")
    iso.solid(b, "NE", [(jev[0], jev[2]), (jev[1], jev[2]), (jev[1], jev[3]), (jev[0], jev[3])], jev[4], jev[5], "#dfd7c8", ec="#333", lw=0.5, z=1.9)
    iso.solid(b, "NE", [(ap1[0], ap1[2]), (ap1[1], ap1[2]), (ap1[1], ap1[3]), (ap1[0], ap1[3])], ap1[4], ap1[5], "#cfa968", ec="#333", lw=0.55, z=2.0)
    iso.solid(b, "NE", [(plth[0], plth[2]), (plth[1], plth[2]), (plth[1], plth[3]), (plth[0], plth[3])], plth[4], plth[5], "#cfc8bc", ec="#333", lw=0.5, z=2.2)
    # Tv4 + FRIGO repère translucide
    iso.solid(b, "NE", [(tv4[0], tv4[2]), (tv4[1], tv4[2]), (tv4[1], -300), (tv4[0], -300)], tv4[4], tv4[5], "#cfa968", ec="#333", lw=0.5, z=2.1, alpha=0.75)
    iso.solid(b, "NE", [(fr[0], fr[2]), (fr[1], fr[2]), (fr[1], -180), (fr[0], -180)], 0, fr[5], "#e0e0e0", ec="#666", lw=0.4, z=1.3, alpha=0.28)
    # Poubelle coulissante en transparence + 2 rails acier + 4 vis
    iso.solid(b, "NE", [(pb_x0, pb_y0), (pb_x1, pb_y0), (pb_x1, pb_y1), (pb_x0, pb_y1)], pb_z0, pb_z1, "#78b7c9", ec="#1d5f75", lw=0.75, z=2.4, alpha=0.34)
    for ry_ in (pb_y0 + 30, pb_y1 - 30):
        iso.solid(b, "NE", [(pb_x0 + 15, ry_ - 8), (pb_x1 - 15, ry_ - 8), (pb_x1 - 15, ry_ + 8), (pb_x0 + 15, ry_ + 8)], pb_z0, pb_z0 + 14, "#555555", ec="#111111", lw=0.35, z=2.55)
        for sx_ in (pb_x0 + 50, pb_x1 - 50):
            px_, py_ = iso.proj("NE", sx_, ry_, pb_z0 + 15)
            b.plot([px_], [py_], marker="o", ms=2.6, color="#111", mec="white", mew=0.3, zorder=2.65)
    # AP3 translucide (devant à droite en NE, pour ne pas masquer la poubelle)
    iso.solid(b, "NE", [(ap3[0], ap3[2]), (ap3[1], ap3[2]), (ap3[1], ap3[3]), (ap3[0], ap3[3])], ap3[4], ap3[5], "#cfa968", ec="#555", lw=0.5, z=2.8, alpha=0.28)
    # Bac évier translucide bleu + plan PT fantôme dessus
    iso.solid(b, "NE", [(cx0, cy0), (cx1, cy0), (cx1, cy1), (cx0, cy1)], bz0, bz1, "#c8e4ef", ec="#246680", lw=0.5, z=2.9, alpha=0.45)
    b.add_patch(Polygon([iso.proj("NE", x, y, pt[5]) for x, y in ((0, -920), (600, -920), (600, -250), (0, -250))],
                        fc="#d9e0e8", ec="#333", lw=0.65, ls="--", alpha=0.18, zorder=3.0))
    # Porte PEv ouverte à 95° (face interne visible avec 2 cuvettes Ø35!)
    iso.solid(b, "NE", pev_open_xy, pev[4], pev[5], "#d8c39b", ec="#1f4fd8", lw=0.85, z=3.2, alpha=0.92)
    # 2 charnières Ø35 en acier reliant AP1/JEv (X 548, Y −382) à PEv ouverte
    cup_o = rot_door(585, -376.5)
    for hz in hinge_zs:
        p_emb = iso.proj("NE", 548, -382, hz)
        p_cup = iso.proj("NE", cup_o[0], cup_o[1], hz)
        # embase sur JEv/AP1
        b.plot([p_emb[0]], [p_emb[1]], marker="s", ms=4.8, color="#444", mec="#111", mew=0.5, zorder=3.5)
        # bras articulé
        b.plot([p_emb[0], p_cup[0]], [p_emb[1], p_cup[1]], color="#222", lw=2.0, zorder=3.45)
        # cuvette Ø35 sur face interne de PEv
        b.plot([p_cup[0]], [p_cup[1]], marker="o", ms=5.8, color="#7d838a", mec="#111", mew=0.6, zorder=3.6)
    # Contour fantôme PEv fermée
    b.add_patch(Polygon([iso.proj("NE", 595, y, z) for y, z in ((pev[2], pev[4]), (pev[3], pev[4]), (pev[3], pev[5]), (pev[2], pev[5]))],
                        fc="none", ec="#1f4fd8", lw=0.6, ls=":", zorder=3.3))
    # Cadrage propre autour du meuble + porte ouverte
    pts_c = [iso.proj("NE", x, y, z) for x in (110, 1080) for y in (-940, -240) for z in (0, 920)]
    xs_, ys_ = [p[0] for p in pts_c], [p[1] for p in pts_c]
    b.set_xlim(min(xs_) - 40, max(xs_) + 40); b.set_ylim(min(ys_) - 35, max(ys_) + 35)
    iso.triad_iso(pg, b, "NE")
    # Étiquettes 3D lisibles
    lbls_3d = [
        ("PEv (95°)", rot_door(592, -720) + (470,), [(0.8, 0.8), (-1.2, 0.6)]),
        ("Charn. Ø35", (565, -382, 760), [(-1.3, 0.4), (-1.0, 1.0)]),
        ("Charn. Ø35 ", (565, -382, 190), [(-1.3, -0.3), (-1.0, -0.9)]),
        ("FTk", (147.5, -800, 460), [(-1.0, 0.6), (0.8, 0.9)]),
        ("JEv", (320, -380, 560), [(-1.1, 0.6), (-0.4, 1.1)]),
        ("AP1", (562, -363, 460), [(0.8, 0.9), (0.2, 1.3)]),
        ("PlEv", (380, -640, 61), [(0.8, -0.9), (0.0, -1.2)]),
        ("Plth", (587, -640, 35), [(1.1, -0.6), (0.4, -1.1)]),
        ("Poubelle", (365, -640, 330), [(1.4, 0.1), (1.1, -0.7)]),
        ("AP3", (562, -906, 520), [(1.3, 0.3), (1.1, -0.6)]),
        ("EVIER", ((cx0 + cx1) / 2, (cy0 + cy1) / 2, 760), [(1.1, 0.8), (0.0, 1.2)]),
    ]
    for txt, pt3, ofs in lbls_3d:
        auto_label(pg, b, txt.strip(), iso.proj("NE", *pt3), unit=95, fs=4.9, offs=ofs)
    pg.text(b, 0.5, 1.02, "perspective NE (PEv ouverte à 95°, AP3 et poubelle translucides)", transform=b.transAxes, ha="center", fontsize=6.2, weight="bold")

    # ================================================================
    # 5) LÉGENDE + FICHE QUINCAILLERIE À DROITE
    # ================================================================
    ent = [
        ("PEv", "Porte CP peuplier 15, 564×810 (jeu 4mm côté frigo)"),
        ("JEv", "Joue séparation CP marine 5, X 55–585, Y −382→−377"),
        ("AP1", "Pied sapin 27×45 (appui embases charnières)"),
        ("AP3", "Pied sapin 27×45 côté SDB (translucide en 3D)"),
        ("FTk", "Fond technique CP marine 5 démontable (15 cm)"),
        ("PlEv", "Plancher surélevé CP 10, 435×511 (Z 55–65)"),
        ("Plth", "Plinthe CP marine 5, retrait 10mm (Z 0–70)"),
        ("Tv4", "Rail avant sapin 27×45 sur chant (Z 837–882)"),
        ("EVIER", "Bac évier 413×426 (dessous Z 650)"),
        ("FRIGO", "Frigo Beldeko 595×545×818 (Y −345)"),
    ]
    lib.legend(pg, (0.785, 0.44, 0.205, 0.43), ent, "A:4.5", n, note="bleu : porte PEv / poubelle translucide", xn=0.26)
    # Encadré quincaillerie / cotes de pose
    bx = pg.fig.add_axes((0.785, 0.145, 0.205, 0.275)); bx.set_xlim(0, 1); bx.set_ylim(0, 1); bx.axis("off")
    bx.add_patch(Rectangle((0, 0), 1, 1, fc="#fbfaf6", ec="#ccc", lw=0.6))
    bx.add_patch(Rectangle((0, 0.87), 1, 0.13, fc="#222", ec="none"))
    pg.text(bx, 0.04, 0.935, "POSE CHARNIÈRES & POUBELLE", fontsize=5.3, color="white", weight="bold", va="center")
    specs = [
        ("Charnières", "2× invisibles Ø35 mm GRAND RECOUVREMENT (28 mm), ouv. 110°"),
        ("Cuvettes PEv", "Ø35, prof. 12–13 mm, K = 5 mm (axe à 22,5 mm), Z 190 & 760"),
        ("Embases", "En ligne verticale (32 mm) à X 548 (37 mm du nu), vis 4×25 dans AP1"),
        ("Poubelle", "Modèle ≤ L 450 (Y) × P 425 (X) × H 470 (Z), utile 511×435×583"),
        ("Fixation", "2 rails au fond : 4 vis M5/M6 + rondelles/écrous sous PlEv (CP 10)"),
        ("Accès siphon", "Retirer FTk (X 145–150, Z 0–650) avant intervention plomberie"),
    ]
    yy = 0.80
    for k_, v_ in specs:
        pg.text(bx, 0.035, yy, f"{k_} :", fontsize=4.8, weight="bold", va="top", color="#111")
        import textwrap
        w_ = "\n".join(textwrap.wrap(v_, 31))
        pg.text(bx, 0.34, yy, w_, fontsize=4.6, va="top", color="#333", linespacing=1.18)
        yy -= 0.125 if "\n" in w_ else 0.095
    pg.note("ATTENTION", "Point clé quincaillerie : JEv (5 mm) + AP1 (27 mm) = 32 mm, recouvrement porte = 28 mm (Y −382 → −354).\nPrendre des charnières Ø35 grand recouvrement (25–28 mm) avec embases EN LIGNE à X 548 (vis 4×25 dans AP1, jamais uniquement dans JEv CP marine 5).")
    return [pg]

# ------------------------------------------------------------------ Document D, chap. 1 : Suivi du meuble cuisine
@chap("D:1.1", "Meuble cuisine : zones sous le plan")
def c11d(n):
    zones = [["Escalier", "223 → 300mm", "Tv6 sur CL2 ; pied AP2 (X 540–585) masqué par fileur FAP2 (X 585–600) ; J8/J9, E3–E5, M4, PTa au-dessus (A:4.2)", "aucune"],
             ["Frigo", "−345 → 250mm", "frigo Beldeko 595 × 545 × 818mm, jeu 64mm sous le plan, 19mm sous Tv4 masqué par bandeau BTv (X 585–600 ; A:4.1)", "Fen-C dès Y −195"],
             ["Meuble / évier", "−920 → −350mm (570mm)", "porte PEv affleurante (X 585–600, charnières Ø35 côté frigo) ; FTk démontable à 15 cm (X 145–150, Z 0–650) ; PlEv Z 55–67 ; Plth en retrait ; bac évier Z 650–882 ; poubelle ≤ 450 × 425 × 470mm", "Fen-C, appui Z 1222"]]
    return table_pages("D:1.1", "Meuble cuisine : zones sous le plan", n, ["Zone", "Y", "Sous le plan", "Fenêtre au-dessus"], zones, [.14, .16, .50, .20], fs=7.3, ast="D:1.1", sub="Trois zones sous le plan de travail (façade affleurante X 600)")

@chap("D:1.2", "Meuble cuisine : décisions KC1 à KC7")
def c12d(n):
    kc = [["KC1", "TRANCHÉ 17/12, positions validées 20/12 — évier 757 × 450 acheté, bac 437 côté cloison SDB (jeu 40), paillasse 320 côté frigo ; découpe bac seule, rainure sous paillasse ; voir A:4.3 et B:2.5"],
          ["KC2", "TRANCHÉ 17/12 — Fen-C ouvrante limitée à 50°, sans tablette ni store ; robinet col de cygne à vérifier avant achat (D:2.1 V26)"],
          ["KC3", "TRANCHÉ 18/12 + 3:A + 27/12 — cadre sapin 27×45 reculé de 15mm (Tv4 X 558–585, AP1–AP3 X 540–585) + habillage affleurant X 600 (PEv, BTv, FAP2, JEv, FTk à 15 cm, PlEv, Plth ; voir A:4.2)"],
          ["KC4", "TRANCHÉ 27/12 — 1 porte PEv (CP 15, 564×810, charnières invisibles Ø35 côté frigo Y −354, jeu 4mm) + poubelle coulissante (utile 511×435×583 → modèle ≤ 450×425×470mm, ou ≤ 520 avec siphon déporté)"],
          ["KC5", "RÉGLÉ 3:A + 27/12 — AP1 reculé X 540–585, Y −377→−350 (niche frigo 600mm ; joue JEv CP marine 5 contre AP1)"],
          ["KC6", "Crédence : matériau, hauteur, étanchéité"], ["KC7", "TRANCHÉ 17/12 — eau et évacuation par le bas de la cloison SDB ; accès préservé derrière FTk démontable (15 cm du mur, Z 0–650) ; plomberie hors dossier"]]
    return table_pages("D:1.2", "Meuble cuisine : décisions (KC1 à KC7)", n, ["Réf.", "État / question"], kc, [.08, .92], fs=7.3, sub="Suivi du meuble cuisine",
                       note=("INFO", "Meuble évier affleurant X 600 modélisé (A:4.2) ; restent ouverts KC6 (crédence), languette évier, référence robinet, 2 charnières Ø35 et modèle de poubelle coulissante."))

# ------------------------------------------------------------------ chapitre 5 : débit et calepinage
KERF = 4
FORMATS = {"CP Twin Okoumé CTBX 18": (2500, 1220)}; DEFAULT_FMT = (2500, 1220)

def panel_pieces():
    out = collections.defaultdict(list)
    for k, p in M.PIECES.items():
        if not p.mat.startswith("CP"): continue
        if k == "PTa" or k in ZONES: continue
        if k in M.OBLIQUES:
            xs = [x for x, y in iso.piece_poly(k)]; ys = [y for x, y in iso.piece_poly(k)]
            d = sorted((max(xs) - min(xs), max(ys) - min(ys), p.box[5] - p.box[4]), reverse=True)
        elif k == "PT":
            d = sorted((600, 1220, 18), reverse=True)           # PT + PTa en une seule pièce en L (emprise)
        else: d = dims3(k)
        out[p.mat].append((k if k != "PT" else "PT+PTa", d[0], d[1]))
    for k, mat, desc, (a, b, c) in M.tiroirs():
        out[mat].append((k, max(a, b), min(a, b)))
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
    # Optimisation : si maxrects compacte en moins de panneaux (ex. CP 10 : 22 pièces sur 1 seul 2500×1220), on le retient
    if len(panels) > 1 and not big:
        keys = (
            lambda t: (-max(t[1], t[2]), -min(t[1], t[2])),
            lambda t: (-min(t[1], t[2]), -max(t[1], t[2])),
            lambda t: -(t[1] * t[2]),
            lambda t: -(t[1] + t[2]),
        )
        heurs = (
            lambda rx, ry, rw, rh, Lc, Wc: (ry, rx, min(rw - Lc, rh - Wc)),
            lambda rx, ry, rw, rh, Lc, Wc: (rx, ry, min(rw - Lc, rh - Wc)),
            lambda rx, ry, rw, rh, Lc, Wc: (min(rw - Lc, rh - Wc), max(rw - Lc, rh - Wc), ry, rx),
            lambda rx, ry, rw, rh, Lc, Wc: (max(rw - Lc, rh - Wc), min(rw - Lc, rh - Wc), ry, rx),
            lambda rx, ry, rw, rh, Lc, Wc: (rw * rh - Lc * Wc, min(rw - Lc, rh - Wc), ry, rx),
        )
        best_pack = None
        for key in keys:
            for heur in heurs:
                free = [(0, 0, Lp, Wp)]; placed = []
                ok = True
                for k, L, W in sorted(pieces, key=key):
                    best = None
                    for rx, ry, rw, rh in free:
                        for Lc, Wc in ([(L, W), (W, L)] if L != W else [(L, W)]):
                            if Lc <= rw and Wc <= rh:
                                sc = heur(rx, ry, rw, rh, Lc, Wc)
                                if best is None or sc < best[0]: best = (sc, (k, rx, ry, Lc, Wc))
                    if best is None: ok = False; break
                    _, (k, px, py, Lc, Wc) = best; placed.append((k, px, py, Lc, Wc))
                    ix, iy, iw, ih = px, py, Lc + KERF, Wc + KERF; nf = []
                    for rx, ry, rw, rh in free:
                        if ix >= rx + rw or ix + iw <= rx or iy >= ry + rh or iy + ih <= ry: nf.append((rx, ry, rw, rh))
                        else:
                            if ix > rx: nf.append((rx, ry, ix - rx, rh))
                            if ix + iw < rx + rw: nf.append((ix + iw, ry, rx + rw - (ix + iw), rh))
                            if iy > ry: nf.append((rx, ry, rw, iy - ry))
                            if iy + ih < ry + rh: nf.append((rx, iy + ih, rw, ry + rh - (iy + ih)))
                    free = [a for i, a in enumerate(nf) if not any(i != j and b[0] <= a[0] and b[1] <= a[1] and b[0] + b[2] >= a[0] + a[2] and b[1] + b[3] >= a[1] + a[3] for j, b in enumerate(nf))]
                if ok:
                    mx = max(x + L for _, x, _, L, _ in placed)
                    my = max(y + W for _, _, y, _, W in placed)
                    # Privilégier la plus grande marge globale vis-à-vis de (Lp, Wp)
                    score = (max(mx - Lp, my - Wp), -(Lp - mx) - (Wp - my))
                    if best_pack is None or score < best_pack[0]:
                        best_pack = (score, placed, my)
        if best_pack is not None:
            return [{"rows": [], "items": best_pack[1], "y": best_pack[2]}], []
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

# ------------------------------------------------------------------ Document B, chap. 2 : Débit, achats et outillage
@chap("B:2.1", "Débit : panneaux")
def c21b(n):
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
        rows.append([mat, f"{fmt[0]} × {fmt[1]}mm", len(items), f"{surf:.2f} m²", "0 (stock)" if mat == "CP marine 5" else len(panels), f"{tot - surf:.2f} m² ({(tot - surf) / tot * 100:.0f} %)" if tot else "", ", ".join(big)])
    out = table_pages("B:2.1", "Débit : panneaux (trait de scie 4mm, rotation 90°)", n, ["Panneau", "Format", "Pièces", "Surface", "À acheter", "Chute", "Trop grandes"], rows, [.20, .12, .10, .10, .10, .21, .17], fs=7.0, sub="Nombre de panneaux et chutes (calepinage B:3.1)",
                      note=("CONSEIL", "CP marine 5 : chutes déjà en stock (0 €). CP 10 : les 22 pièces tiennent sur 1 seule plaque 2500×1220 (12 % chute, B:3.1).\nVoir pages suivantes : comparatif Orléans complet classé par prix TTC croissant et astuces < 50 % de chutes."))
    comp_rows = [
        ["§ CP peuplier 15 — 11 pièces (3,29 m² utiles) · Trié par coût total TTC croissant"],
        ["Articonnex Orléans\n(Ingré) · déclassé", "1× Okoumé 250×122 déclassé\n+ 1× 153×59 déclassé (CL2)", "250×122 + 153×59\nchute 17 %", "81,00 €\n(63 + 18 €)", "~24–25 kg ut.\n(est. okoumé)", "Record de prix ; 17 % chute seulement ; CL2 encloisonnée", "Défaut visuel ; marge 3 mm sur CL2 (1527 mm) ; stock à vérif."],
        ["Articonnex Orléans\n(Ingré) · + déclassé", "1× 100 % peuplier 244×122\n+ 1× Okoumé 153×59 (CL2)", "244×122 + 153×59\nchute 15 %", "91,00 €\n(73 + 18 €)", "~21,8 kg ut.\n(est. 430–500)", "15 % chute ; léger ; prix imbattable hors déclassé intégral", "Marge 3 mm sur CL2 (vérif. cotes) ; collage/stock à vérif."],
        ["Articonnex + LM\nréf. 75120621", "1× peuplier 244×122 +\n1× LM 160×80 (euc./acacia)", "244×122 + 160×80\nchute 23 %", "119,99 €\n(73 + 46,99 €)", "~23,3 kg ut.\n(fiche 11,9 kg)", "23 % chute ; marge 73 mm sur CL2 ; sans défaut visuel", "LM 75120621 : 25 j de délai, int. sec, lourd sur la petite pl."],
        ["Articonnex Orléans\n(Ingré) · déclassé", "Okoumé (défaut visuel)\n2500×1220×15 (HT 52,50 €)", "250×122 × 2\nchute 46 %", "126,00 €\n(63 € / pl.)", "~24,7 kg ut.\n(est. ~500)", "2 plaques standard très abordables (20,66 €/m²)", "Défaut visuel (éviter faces visibles) ; +3,5 kg vs peuplier ; stock ?"],
        ["Articonnex + LM\nréf. 70754215", "1× peuplier 244×122 +\n1× LM 160×80 (ext. abrité)", "244×122 + 160×80\nchute 23 %", "136,99 €\n(73 + 63,99 €)", "~21,2 kg ut.\n(est. 8,26 kg)", "23 % chute ; marge 73 mm ; sans défaut ; LM en stock 2 h", "Vérifier stock/usage Articonnex ; mix deux essences"],
        ["Articonnex Orléans\n(Ingré) · sans défaut", "100 % peuplier 2440×1220\n×15 mm (HT 60,83 €/pl.)", "244×122 × 2\nchute 45 %", "146,00 €\n(73 € / pl.)", "~21,2–22,2 kg\nut. (est.)", "Meilleur compromis standard léger/prix (24,52 €/m²)", "Stock Orléans, classe collage et poids exact à vérifier"],
        ["Leroy Merlin\nréf. 75120613", "Naturel éco. eucalyptus/\nacacia Vietnam · int. sec", "250×122 × 2\nchute 46 %", "159,98 €\n(79,99 € / pl.)", "~29,9 kg ut.\n(est. 27,68/pl.)", "En stock / retrait 2 h ; prix bas en GSB", "Très lourd (+8–9 kg) ; intérieur sec ; qualité faces moyenne"],
        ["Bricomarché Chécy\nréf. 3663611313579", "CP intérieur 250×122×15\n(2 en stock, retrait 2 h)", "250×122 × 2\nchute 46 %", "163,00 €\n(81,50 € / pl.)", "À vérifier\n(ess. ? )", "2 plaques en stock immédiat ; prix correct (26,72 €/m²)", "Essence, poids et tenue humidité (cuisine) non précisés"],
        ["Point P Ingré\nréf. 6049373", "Poply tout peuplier II/III\ncl. 2 (code 2723J 15 P)", "310×153 × 1\nchute 31 %", "177,20 €\n(37,36 €/m²)", "~21,2–22,2 kg\nut. (pl. ~31 kg)", "1 seule plaque ; 31 % chute ; léger ; cl. 2 ; dispo à prox.", "Grande plaque difficile à transporter ; poids à confirmer"],
        ["Castorama\nréf. 7640327569007", "Eucalyptus Produx B/BB\nFSC · collage extérieur", "244×122 × 2\nchute 45 %", "179,80 €\n(89,90 € / pl.)", "~30,1 kg ut.\n(est. ~610)", "Collage extérieur ; finition B/BB ; prix contenu", "Très lourd (+8–9 kg vs peuplier) ; 45 % chute"],
        ["Brico Dépôt\n(listing national)", "Panneau contreplaqué\n244×122×15 (31,88 €/m²)", "244×122 × 2\nchute 45 %", "189,80 €\n(94,90 € / pl.)", "À vérifier\n(ess. ? )", "Format 244×122 courant ; prix moyen", "Essence, poids, collage et stock Saran à vérifier"],
        ["Articonnex Orléans\n(Ingré) · sans défaut", "Okoumé Marine (WBP)\n2440×1220×15 (HT 83,33 €)", "244×122 × 2\nchute 45 %", "200,00 €\n(100 € / pl.)", "~24,7 kg ut.\n(est. ~500)", "Vrai collage marine WBP ; sans défaut ; bel aspect", "Plus cher et +3,5 kg vs peuplier ; stock Orléans à vérif."],
        ["Leroy Merlin\nréf. 69126582", "CP peuplier ép. 15 mm\n(découpe sur mesure)", "Sur mesure\nchute 0 %", "203,95 €\n(61,99 €/m²)", "~21,2 kg ut.\n(est. ~430)", "Zéro chute ; tout peuplier léger ; transport facile", "Coût au m² élevé ; vérifier tolérances de coupe en magasin"],
        ["Leroy Merlin\nréf. 69124251", "CP naturel France · ext.\nabrité (en stock 2 h)", "250×122 × 2\nchute 46 %", "218,00 €\n(109 € / pl.)", "~21,2 kg ut.\n(est. 19,67/pl.)", "En stock 2 h ; léger ; France ; extérieur abrité", "+72 € vs Articonnex peuplier ; +41 € vs Point P 310×153"],
        ["Point P Ingré\nréf. 3589368", "Poply tout peuplier II/III\ncl. 2 (code 2723B 15 P)", "250×122 × 2\nchute 46 %", "233,14 €\n(116,57 € / pl.)", "~21,2–22,2 kg\nut. (est.)", "10 plaques en stock à Ingré ; tout peuplier cl. 2", "56 € plus cher que la même réf. Poply en 310×153 !"],

        ["§ CP 10 — 22 pièces (2,70 m² utiles) · Trié par coût total TTC croissant"],
        ["Leroy Merlin\nréf. 75120587", "Naturel éco. eucalyptus/\nacacia Vietnam · int. sec", "250×122 × 1\nchute 12 %", "59,99 €\n(19,67 €/m²)", "~16,7 kg ut.\n(fiche 18,91/pl.)", "Prix min. absolu ; 12 % chute ; en stock 2 h", "Très lourd (+5 kg vs peuplier) ; intérieur sec (PlEv !)"],
        ["Bricomarché Chécy\nréf. 3663611313562", "CP intérieur pin/peuplier\n(1 en stock, retrait 2 h)", "250×122 × 1\nchute 12 %", "60,90 €\n(19,97 €/m²)", "~12–13 kg ut.\n(à vérifier)", "TOP rapport prix/poids ; 12 % chute ; 1 seule plaque", "Usage intérieur (vernir chants PlEv) ; 1 seule en stock !"],
        ["Casto + Brico Dépôt\n7640327568987 + Saran", "1× Casto 9 mm euc. + 1×\nBD 81×40,5 9 mm (T3-arr.)", "244×122 + 81×40,5\nchute 18 %", "71,80 €\n(59,90 + 11,90)", "~15 kg ut.\n(est. euc.)", "18 % chute ; collage ext. Casto ; 9 mm (reprise cotes)", "Lourd (euc.) ; impose d'adapter CP 10 → 9 mm (jeu tiroirs)"],
        ["Leroy Merlin\nréf. 69123992", "CP naturel France · ext.\nabrité (en stock 2 h)", "250×122 × 1\nchute 12 %", "79,99 €\n(26,23 €/m²)", "~11,6 kg ut.\n(est. 13,12/pl.)", "12 % chute ; léger ; extérieur abrité (PlEv OK) ; stock", "+19 € vs Bricomarché (mais meilleure tenue humidité)"],
        ["Point P Ingré\nréf. 3589366", "Poply tout peuplier II/III\ncl. 2 (code 2723B 10 P)", "250×122 × 1\nchute 12 %", "82,62 €\n(27,09 €/m²)", "~11,6–12,2 kg\nut. (est.)", "12 % chute ; tout peuplier léger ; classe 2", "Délai annoncé : 32 jours"],
        ["Point P Ingré\nréf. 3504570", "Startplak faces okoumé\nII/III · cl. 1 (12S3B 10 P)", "250×122 × 1\nchute 12 %", "91,13 €\n(29,88 €/m²)", "~13,5 kg ut.\n(est. okoumé)", "12 % chute ; belles faces okoumé ; dispo à prox.", "Collage classe 1 (intérieur sec) ; +30 € vs Bricomarché"],
        ["Leroy Merlin\nréf. 63756056", "CP naturel France · ext.\nabrité (en stock 2 h)", "250×122 × 1\nchute 12 %", "109,00 €\n(35,74 €/m²)", "~11,6 kg ut.\n(est. 13,12/pl.)", "12 % chute ; léger ; extérieur abrité ; en stock", "+29 € vs réf. LM 69123992 sans avantage net"],
        ["Point P Ingré\nréf. 6049371", "Poply tout peuplier II/III\ncl. 2 (code 2723J 10 P)", "310×153 × 1\nchute 43 %", "126,73 €\n(26,72 €/m²)", "~11,6–12,2 kg\nut. (pl. ~21 kg)", "Regroupement Point P ; +2,05 m² chutes ; cl. 2 ; léger", "+47 € vs LM 69123992 ; plaque grand format encombrante"],
        ["Point P Ingré\nréf. 3504576", "Startplak okoumé II/III\ncl. 1 (29 en stock)", "310×153 × 1\nchute 43 %", "141,72 €\n(29,88 €/m²)", "~13,5 kg ut.\n(est. okoumé)", "29 en stock immédiat ; faces okoumé", "Classe 1 (intérieur sec) ; le plus cher du tableau"],

        ["§ CP 18 — Plan de travail PT (1,56 m² avec 2 plans rés.) · Trié par prix TTC croissant"],
        ["Leroy Merlin\nréf. 89657605", "CP naturel 250×122×18\n(en stock / retrait 2 h)", "250×122 × 1\nchute 49 %", "95,90 €\n(31,44 €/m²)", "À vérifier\n(ess. ? )", "Prix le plus bas en 18 mm ; en stock ; 49 % chute", "Essence, poids et classe collage non précisés (à vérifier)"],
        ["Castorama\nréf. 7640327569014", "Eucalyptus Produx B/BB\nFSC · collage extérieur", "244×122 × 1\nchute 48 %", "100,90 €\n(33,97 €/m²)", "~17,2 kg ut.\n(pl. ~33 kg est.)", "Collage extérieur ; prix bas ; bois dur résistant aux chocs", "Très lourd (~33 kg à manipuler) ; finition B/BB"],
        ["Bricomarché Chécy\n3663611312442 / 3838", "Peuplier (2 st.) ou pin/\npeuplier (1 st.) · intérieur", "250×122 × 1\nchute 49 %", "112,00 €\n(36,72 €/m²)", "~12–13 kg ut.\n(est.)", "En stock immédiat ; léger ; bon tarif", "Usage intérieur ; peuplier trop tendre pour plan d'évier"],
        ["Brico Dépôt\n(listing national)", "Panneau contreplaqué\n244×122×18 (37,79 €/m²)", "244×122 × 1\nchute 48 %", "112,50 €\n(37,79 €/m²)", "À vérifier\n(ess. ? )", "48 % chute ; format pratique", "Essence, poids, collage et stock Saran à vérifier"],
        ["Articonnex Orléans\n(Ingré) · sans défaut", "Okoumé Marine (WBP)\n2440×1220×18 (HT 100 €)", "244×122 × 1\nchute 48 %", "120,00 €\n(40,31 €/m²)", "~14,1 kg ut.\n(pl. ~27 kg est.)", "TOP plan d'évier : vrai marine WBP, sans défaut, −89 € vs LM", "Stock Orléans et poids exact à confirmer par tél."],
        ["Leroy Merlin\nréf. 69124265", "CP naturel France · ext.\nabrité (en stock 2 h)", "250×122 × 1\nchute 49 %", "129,00 €\n(42,30 €/m²)", "~12,1 kg ut.\n(est. 23,61/pl.)", "En stock 2 h ; léger ; extérieur abrité ; France", "Vérifier dureté de surface (essence exacte non précisée)"],
        ["Point P Ingré\nréf. 3589369", "Poply tout peuplier II/III\ncl. 2 (24 en stock)", "250×122 × 1\nchute 49 %", "136,88 €\n(44,88 €/m²)", "~12,1–12,6 kg\nut. (est.)", "24 en stock à Ingré ; léger ; cl. 2", "Peuplier tendre (se marque vite autour de l'évier)"],
        ["Point P Ingré\nréf. 3504572", "Startplak faces okoumé\nII/III · cl. 1 (12S3B 18 P)", "250×122 × 1\nchute 49 %", "146,92 €\n(48,17 €/m²)", "~14,1 kg ut.\n(est. okoumé)", "Faces okoumé ; dispo à prox.", "Collage classe 1 (déconseillé autour d'un évier)"],
        ["Leroy Merlin\nréf. 65508716", "CP naturel France · ext.\nabrité (en stock 2 h)", "250×122 × 1\nchute 49 %", "209,00 €\n(68,52 €/m²)", "~12,1 kg ut.\n(est. 23,61/pl.)", "En stock 2 h ; réf. historique validée", "+89 € vs Articonnex Okoumé Marine WBP !"],

        ["§ CP 21/22 — Marches M1–M8 (0,91 m² utiles) · Bouleau recommandé (absent du CSV)"],
        ["Brico Dépôt Saran\n(option alt. 18 mm)", "2× panneau prédécoupé\n122×61×18 (9 en stock)", "122×61 × 2\nchute 39 %", "71,80 €\n(35,90 € / pl.)", "À vérifier\n(ess. ? )", "39 % chute (< 50 % !) ; prix mini ; 9 en stock", "18 mm au lieu de 21 (flexion M5 + maj hauteurs marches !); ess. ?"],
        ["Bricomarché Chécy\nréf. 3663611313845", "CP intérieur 250×122×21\n(1 en stock, retrait 2 h)", "250×122 × 1\nchute 70 %", "125,00 €\n(40,98 €/m²)", "À vérifier\n(ess. ? )", "Vraie ép. 21 mm ; 1 en stock ; prix très doux", "70 % chute ; essence inconnue (vérifier si assez dur)"],
        ["Point P Ingré\nréf. 3589370", "Poply tout peuplier II/III\ncl. 2 · 250×122×22", "250×122 × 1\nchute 70 %", "145,45 €\n(47,69 €/m²)", "~8,6–9,0 kg\nut. (est.)", "Dispo à prox. ; léger ; cl. 2", "70 % chute ; peuplier trop tendre (poinçonnement marches)"],
        ["Leroy Merlin\nréf. 63836430", "CP naturel France · ext.\nabrité · 250×122×22", "250×122 × 1\nchute 70 %", "209,00 €\n(68,52 €/m²)", "~8,6 kg ut.\n(est. 28,85/pl.)", "En stock 2 h ; extérieur abrité ; France", "70 % chute ; essence non confirmée bouleau ; +84 € vs Chécy"],
        ["Point P Ingré\nréf. 3504579", "Startplak okoumé II/III\ncl. 1 · 310×153×22", "310×153 × 1\nchute 81 %", "274,05 €\n(57,78 €/m²)", "~10 kg ut.\n(est. okoumé)", "Dispo à prox. ; dureté supérieure au peuplier", "81 % chute (4,74 m² pour 0,91 m² !) ; prix élevé ; cl. 1"],

        ["§ CP marine 5 — 19 pièces (2,16 m² utiles) · Déjà en stock (dépannage si manque)"],
        ["Stock personnel\nCastorama", "Chutes CP marine 5 mm\ndéjà en stock", "Chutes\n—", "0,00 €\n(déjà payé)", "Existant", "Zéro dépense ; tenue humidité optimale (JEv, FTk, fonds)", "Vérifier que les 19 pièces rentrent avant découpe"],
        ["Articonnex Orléans\n(Ingré) · dépannage", "100 % peuplier 2440×1220\n×5 mm (114 en stock)", "244×122 × 1\nchute 27 %", "33,00 €\n(11,09 €/m²)", "~4,6 kg ut.\n(est. ~430)", "114 en stock ; ultra-léger ; prix mini (27 % chute)", "Non marine (éviter zones humides FTk/JEv sans vernis)"],
        ["Articonnex Orléans\n(Ingré) · dépannage", "Okoumé Marine (WBP)\n2440×1220×5 (HT 37,50 €)", "244×122 × 1\nchute 27 %", "45,00 €\n(15,12 €/m²)", "~5,4 kg ut.\n(est. ~500)", "Vrai marine WBP ; −30 € vs Casto Marine 5 mm", "Stock Orléans à vérifier avant déplacement"],
        ["Point P Ingré\nréf. 3589364", "Poply tout peuplier II/III\ncl. 2 (17 en stock)", "250×122 × 1\nchute 29 %", "51,88 €\n(17,01 €/m²)", "~4,6 kg ut.\n(est.)", "17 en stock ; léger ; classe 2", "Plus cher qu'Articonnex ; pas marine WBP"],
        ["Castorama\nréf. 5059340069661", "CP marine 5 mm\n244×122 (équiv. stock)", "244×122 × 1\nchute 27 %", "74,90 €\n(25,13 €/m²)", "À vérifier\n(marine)", "Même gamme que tes chutes actuelles (teinte identique)", "30 € plus cher qu'Articonnex Okoumé Marine WBP"],
    ]
    out += table_pages("B:2.1", "Comparatif achat panneaux — Orléans (prix TTC croissants)", n + len(out),
                       ["Enseigne / Réf.", "Produit (essence, usage)", "Format × Qté", "Total TTC", "Poids", "Points +", "Points −"],
                       comp_rows, [.155, .20, .105, .095, .095, .175, .175], fs=5.3,
                       sub="Base : comparatif Orléans (LM, Castorama, Point P, Articonnex, Brico Dépôt, Bricomarché). Poids « est. » = densité usuelle.",
                       note=("INFO", "Astuce < 50 % de chutes : CP 15 = 1 pl. 244×122 + 1 petite pl. pour CL2 seule (153×59 déclassé 18 € → 15 % chute, ou LM 160×80 → 23 %).\nMarches M1–M8 : un bouleau 21 mm en 160×80 (hors CSV) tomberait à 29 % de chute contre 70 % sur 250×122."))
    return out

@chap("B:2.2", "Débit : tasseaux et acier")
def c22b(n):
    rows2 = []
    for sect, items in tasseaux().items():
        bars = ffd(items); tl = sum(l for k, l in items) / 1000
        rows2.append([f"Sapin {sect}", len(items), f"{tl:.2f} m", len(bars), f"{len(bars) * 2.4 - tl:.2f} m"])
    rows2 += [["Platines acier 40×3 (PL1/PL2)", 2, "0,5 m", "1 barre de 500mm", "—"],
              ["Cornière acier 40×40×3 (TQ1)", 1, "0,39 m", "1 barre de 400mm", "—"]]
    return table_pages("B:2.2", "Débit : tasseaux et acier (barres sapin 2400mm, trait 4mm)", n, ["Section", "Pièces", "Longueur utile", "Barres", "Chute"], rows2, [.34, .10, .20, .20, .16], fs=7.1, sub="Barres nécessaires par section (calepinage B:3.2, cornière B:4.5)")

@chap("B:2.3", "Fournitures et quincaillerie")
def c23b(n):
    tot = collections.Counter()
    for r, v, q, e, c, nt in M.FIXATIONS: tot[v] += q
    rows3 = [[f"Fixation {v}", str(q), "selon C:2.1"] for v, q in tot.items()] + [
        ["Vis taquets, caissons, façades & équerres", "≈ 130 (marge)", "4×30 / 4×40 / 3,5×30 (dont plat V3 des 4 équerres, C:1.3)"],
        ["Mastic-colle MS-polymère", "1–2 cartouches", "lisses au sol LM, L1–L5 (4:C, C:3.2) + pied AP2 bas (3:A)"],
        ["Bande de joint Tescon Vana / butyle", "1 rouleau (≥ 2,5 m)", "largeur 50mm ; sous FM1, FM2, FM3 + patchs étanches (C:3.2)"],
        ["Colle bois D3 (intérieure)", "1 bidon 500–750 ml", "assemblages caissons, marches, taquets"],
        ["Colle PU (polyuréthane)", "1 cartouche / flacon", "liaison PTa/M4 (W1/W2, B:4.4), collage bois/métal si besoin"],
        ["Silicone sanitaire (translucide/blanc)", "1 cartouche", "joint périphérique évier et crédence"],
        ["Coulisses à billes 500mm sortie totale 45kg", "3 paires", "ép. 12,7mm, H 45mm (type KA4532 / DZ3832 / Emuca Silver 45 ; jeu 13,5mm/côté, B:4.4)"],
        ["Tringle penderie Ø25mm + 2 supports", "1 tube L 408mm + 2 brides", "Z 1015mm, Y 620mm (58,5mm libres sous Ta12/Ta13, A:3.1)"],
        ["Poignées / loquets PP & T1–T3", "4 ens.", "porte penderie + 3 tiroirs (au choix)"],
        ["Charnières meuble évier (porte PEv)", "2 charnières Ø35", "invisibles côté frigo Y −354 (D:1.2 KC4) — à acheter"],
        ["Poubelle coulissante sous évier", "1 ens.", "utile 511×435×583mm → modèle ≤ 450×425×470mm"],
        ["Bande de chant thermocollante", "1 rouleau (≥ 10 m)", "chants visibles CP (marches, étagères, façades)"],
        ["Finition plan (huile dure / époxy / PU)", "1 L env.", "imprégnation chants découpe évier + 2–3 couches (D:2.1 V19, V22)"]]
    return table_pages("B:2.3", "Fournitures et quincaillerie complètes", n, ["Fourniture", "Quantité", "Remarque / usage"], rows3, [.35, .18, .47], fs=6.6, sub="Visserie, quincaillerie, étanchéité et finitions",
                       note=("CONSEIL", "Plan : panneau LM réf. 65508716 (2500 × 1220 × 18mm) ; les deux autres plans réservés (500 × 760 et 450 × 1000mm) tiennent sur le même panneau grâce à la rotation 90° (B:3.1)."))

@chap("B:2.4", "Outillage requis")
def c24b(n):
    outils = [["Scie circulaire plongeante + rail", "débit propre des panneaux CP, coupes droites et obliques 7,68° (B:4.2)"],
              ["Scie sauteuse (lame fine bois)", "découpe bac d'évier, échancrures J6/PS/CL2/M5, angles arrondis (B:4.1, B:4.3)"],
              ["Défonceuse (ou fraise à rainer)", "rainure en U sous paillasse d'évier, arrondis/chants (B:2.5, B:4.3)"],
              ["Perceuse-visseuse + forets", "Ø2,0 / 2,5 / 3,5 / 4,5mm + fraise à ébavurer + scie cloche Ø35mm (robinet, C:2.2)"],
              ["Serre-joints (grands + petits)", "≥ 4 serre-joints 600–1200mm + sangles pour collage caissons"],
              ["Équerre, fausse équerre, niveau, mètre", "traçage nez oblique 7,68°/82,32° (A:2.4) et aplomb de la pose"],
              ["Métal : scie / meuleuse + poste à souder", "cornière TQ1 40×40×3 + platines PL1/PL2 soudées (B:4.5, 16:C) + forets HSS Ø4,5mm"],
              ["Finition : ponceuse, abrasifs 80–240, pinceau", "préparation chants, imprégnation évier, pistolet à cartouche"]]
    return table_pages("B:2.4", "Outillage requis", n, ["Outil", "Usage principal"], outils, [.34, .66], fs=7.0, sub="Matériel de coupe, perçage, collage et finition")

@chap("B:2.5", "Découpes dans le plan de travail")
def c25b(n):
    E = M.EVIER; R = E["robinet"]; kx0, kx1, ky0, ky1 = E["contour"]; cx0, cx1, cy0, cy1 = E["decoupe"]; rb = E["rainure"]
    pt = M.PIECES["PT"].box
    rows4 = [["Évier (contour, repère)", f"X {kx0:g} → {kx1:g} ; Y {ky0:g} → {ky1:g}", f"{kx1 - kx0:g} × {ky1 - ky0:g}mm", f"jeu {ky0 - pt[2]:g}mm cloison SDB (Y {pt[2]:g}), {pt[1] - kx1:g}mm chant avant (A:4.3)"],
             ["Découpe du bac (traversante)", f"X {cx0:g} → {cx1:g} ; Y {cy0:g} → {cy1:g}", f"{cx1 - cx0:g} × {cy1 - cy0:g}mm", f"contour moins {E['appui']}mm/côté ; angles : rayon à relever ; {pt[1] - cx1:g}mm du chant avant"],
             ["Rainure de la paillasse (en U, 3 côtés)", f"X {rb['x'][0]:g} et {rb['x'][1]:g} ; Y {rb['y'][0]:g} → {rb['y'][1]:g}", f"{rb['y'][1] - rb['y'][0]:g}mm de long", f"bord extérieur sur découpe ; largeur : {rb['largeur']} ; profondeur : {rb['profondeur']}"],
             ["Perçage du robinet", f"X {R['x']:g} ; Y {R['y']:g}", f"ø{R['percage']:g}mm", f"axe du bac ; socle ≤ ø{R['socle_max']:g}, fixation sous plan ≤ ø{R['dessous_max']:g} (L7 à X {M.PIECES['L7'].box[1]:g})"]]
    return table_pages("B:2.5", f"Découpes dans le plan de travail ({M.PIECES['PT'].mat})", n, ["Découpe", "Position (repère du modèle)", "Dimensions", "Remarques"], rows4, [.22, .26, .14, .38], fs=7.0,
                       sub="Évier et robinet : à tracer depuis la face de la cloison SDB et le chant avant du plan (A:4.3, B:4.3)",
                       note=("ATTENTION", "Imprégner à cœur les chants de la découpe, de la rainure et du perçage avant la pose de l'évier (D:2.1 V19) ; silicone sous le rebord."))

@chap("B:3.1", "Calepinage des panneaux")
def c31b(n):
    pages = []; blocks = []
    for mat, items in panel_pieces().items():
        if mat == "CP Twin Okoumé CTBX 18":
            items = list(items) + [("Plan rés.1", 760, 500), ("Plan rés.2", 1000, 450)]
        fmt = FORMATS.get(mat, DEFAULT_FMT); panels, big = shelf(items, fmt)
        for i, pn in enumerate(panels): blocks.append((mat, fmt, i + 1, len(panels), pn))
    for j in range(0, len(blocks), 2):
        pg = Page("Calepinage des panneaux (rotation 90° optimisée)", "B:3.1", n + j // 2, sub="Placement réel : L de PT+PTa, découpe évier, coupes obliques, J6/N5 et CL2 ajourée")
        for i, (mat, fmt, idx, tot, pn) in enumerate(blocks[j:j + 2]):
            a = pg.fig.add_axes((0.05, 0.13 + (1 - i) * 0.375, 0.90, 0.33))
            a.set_xlim(-50, fmt[0] + 50); a.set_ylim(fmt[1] + 60, -80); a.set_aspect("equal", adjustable="box"); a.axis("off")
            a.add_patch(Rectangle((0, 0), fmt[0], fmt[1], fc="white", ec="#222", lw=0.8))
            for k, x, y, L, W in pn["items"]:
                hyp = k[:1] == "T" and "-" in k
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
                if k == "CL2":
                    cl = M.PIECES["CL2"].box; fm2 = M.PIECES["FM2"].box
                    horiz = (L >= W)
                    def cl_rect(x0, x1, z0, z1):
                        return (x + (z0 - cl[4]), y + x0, z1 - z0, x1 - x0) if horiz else (x + x0, y + (z0 - cl[4]), x1 - x0, z1 - z0)
                    a.add_patch(Rectangle((x, y), L, W, fc="#e6e6e6", ec="#333", lw=0.6))
                    for rx, ry, rw, rh in (cl_rect(fm2[0], fm2[1], fm2[4], fm2[5]),
                                           cl_rect(45, 405, 1110, 1314),
                                           cl_rect(45, 405, 1332, 1524)):
                        a.add_patch(Rectangle((rx, ry), rw, rh, fc="white", ec="#c0504d", lw=0.7))
                    cx, cy = (x + 480, y + W / 2) if horiz else (x + L / 2, y + 480)
                    pg.text(a, cx, cy, f"CL2 ajourée + FM2\n{L:g}×{W:g}", fontsize=5.1, ha="center", va="center")
                    continue
                if k in ("M8", "E3", "E4", "E5"):
                    poly = iso.piece_poly(k)
                    xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
                    mx0, my0 = min(xs), min(ys); dx = max(xs) - mx0; dy = max(ys) - my0
                    rot = abs(L - dx) >= 2
                    pts = [(x + (py - my0), y + (px - mx0)) if rot else (x + (px - mx0), y + (py - my0)) for px, py in poly]
                    a.add_patch(Rectangle((x, y), L, W, fc="none", ec="#999", lw=0.3, ls=":"))
                    a.add_patch(Polygon(pts, fc="#e6e6e6", ec="#c0504d", lw=0.7))
                    cx, cy = (x + (155 if rot else 217.5), y + (217.5 if rot else 155)) if k in ("E3", "E4") else (x + L / 2, y + W / 2)
                    pg.text(a, cx, cy, f"{k} {'enc.' if k in ('E3', 'E4') else 'obl.'}\n{L:g}×{W:g}", fontsize=4.9, ha="center", va="center")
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
                if L > 140 and W > 100: pg.text(a, x + L / 2, y + W / 2, f"{k}\n{L:g}×{W:g}", fontsize=4.6 if L < 200 else 5.3, ha="center", va="center")
            petites = [f"{k} {L:g}×{W:g}mm" for k, x, y, L, W in pn["items"] if not (L > 140 and W > 100) and k not in ("J6", "PT+PTa", "CL2", "M8", "E3", "E4", "E5")]
            pg.text(a, 0, -50, f"{mat} — {fmt[0]} × {fmt[1]}mm — panneau {idx}/{tot}" + (f"   (petites : {' ; '.join(petites)})" if petites else ""), fontsize=7.0 if len(petites) > 3 else 7.3, weight="bold", va="center")
        pages.append(pg)
    return pages

@chap("B:3.2", "Calepinage des tasseaux")
def c32b(n):
    blocks = []
    for sect, items in tasseaux().items():
        for i, b in enumerate(ffd(items)): blocks.append((sect, i + 1, b))
    per = 9; pages = []
    for j in range(0, len(blocks), per):
        pg = Page("Calepinage des tasseaux (barres de 2400mm)", "B:3.2", n + j // per, sub="Découpe des tasseaux dans les barres (résumé B:2.2)")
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

@chap("B:4.1", "Atelier : joue J6 et fenêtre N5")
def c41b(n):
    from matplotlib.patches import Circle
    # ---- J6 en gradins + fenêtre N5
    p1 = Page("Atelier B:4.1 : Joue J6 en gradins et fenêtre N5", "B:4.1", n, sub="Profil réel (X 435–450mm, CP 15mm, pièce unique) — cotes à tracer avant découpe")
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
    p1.note("ATTENTION", "Percer les 4 angles de la fenêtre N5 avant de scier à la scie sauteuse ; laisser le linteau de 15mm en appui continu sous M6 (D:2.1 V7).")
    return [p1]

@chap("B:4.2", "Atelier : pièces obliques")
def c42b(n):
    # ---- Pièces obliques (M8, E3, E4, E5, TQ1)
    p2 = Page("Atelier B:4.2 : Pièces obliques (M8, E3, E4, E5, TQ1)", "B:4.2", n, sub="Vrais polygones vus de dessus — angle 7,68° / 82,32° et canal +3mm")
    ang = f"{math.degrees(math.atan(M.K)):.2f}".replace(".", ",")
    angc = f"{90 - math.degrees(math.atan(M.K)):.2f}".replace(".", ",")
    specs = [("M8", "CP bouleau 21", (0.035, 0.50, 0.29, 0.36)),
             ("E3", "CP 10 (430 ; Y 363 ; enc. CL2 40×15 / 30×15)", (0.355, 0.50, 0.29, 0.36)),
             ("E4", "CP 10 (430 ; Y 365 ; 360mm Y 250–365)", (0.675, 0.50, 0.29, 0.36)),
             ("E5", "CP 10 (430 × 187,5)", (0.045, 0.14, 0.43, 0.31)),
             ("TQ1", "Cornière acier 40×40×3 (soudée)", (0.525, 0.14, 0.43, 0.31))]
    for k, sub_, rect in specs:
        ax = p2.fig.add_axes(rect); ax.set_aspect("equal", adjustable="box"); ax.axis("off")
        b = M.PIECES[k].box; poly = iso.piece_poly(k)
        pts = [(x, -y) for x, y in poly]
        ax.add_patch(Polygon(pts, fc="#e6e6e6", ec="#000", lw=0.9))
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        xlo, xhi, ylo, yhi = min(xs), max(xs), min(ys), max(ys)
        y_n0 = -poly[0][1]; y_n1 = -poly[1][1]
        if k == "TQ1":
            dim(p2, ax, (xlo, ylo), (xhi, ylo), -26, f"L {xhi - xlo:g}mm", fs=5.6)
            d0 = poly[3][1] - poly[0][1]
            dim(p2, ax, (xlo, ylo), (xlo, yhi), -22, f"{d0:g}mm", fs=5.4, horiz=False)
            p2.text(ax, (xlo + xhi) / 2, (ylo + yhi) / 2, f"TQ1 : {sub_}\nangle {ang}° / {angc}°\nY0={poly[0][1]:.1f} → Y1={poly[1][1]:.1f}mm\n(haut : {poly[3][1]:.1f} → {poly[2][1]:.1f}mm)".replace(".", ","), fontsize=5.3, ha="center", va="center", bbox=dict(fc="#fbf8ec", ec="none", pad=1.0))
        elif k == "E4":
            dim(p2, ax, (xlo, -250), (xhi, -250), -26, f"L {xhi - xlo:g} / 360mm arr.", fs=5.1)
            dim(p2, ax, (xlo, -250), (xlo, y_n0), -22, f"{250 - poly[0][1]:.1f}".replace(".", ","), fs=5.1, horiz=False)
            dim(p2, ax, (xhi, -250), (xhi, y_n1), 22, f"{250 - poly[1][1]:.1f}".replace(".", ","), fs=5.1, horiz=False)
            ax.add_patch(Rectangle((5, -365), 40, 115, fc="none", ec="#c0504d", lw=0.6, ls="--"))
            ax.add_patch(Rectangle((405, -365), 30, 115, fc="none", ec="#c0504d", lw=0.6, ls="--"))
            p2.text(ax, 220, -155, f"E4 — CP 10\nbord nord Π+3 (X 5–435)\nlanguette 360mm\n(X 45–405, Y 250–365)", fontsize=4.9, ha="center", va="center", bbox=dict(fc="#fbf8ec", ec="none", pad=0.8))
        elif k == "E3":
            dim(p2, ax, (xlo, ylo), (xhi, ylo), -26, f"L {xhi - xlo:g}mm", fs=5.4)
            dim(p2, ax, (xlo, ylo), (xlo, y_n0), -22, f"{b[3] - poly[0][1]:.1f}".replace(".", ","), fs=5.1, horiz=False)
            dim(p2, ax, (xhi, ylo), (xhi, y_n1), 22, f"{b[3] - poly[1][1]:.1f}".replace(".", ","), fs=5.1, horiz=False)
            ax.add_patch(Rectangle((5, -265), 40, 15, fc="white", ec="#c0504d", lw=0.6, ls="--"))
            ax.add_patch(Rectangle((405, -265), 30, 15, fc="white", ec="#c0504d", lw=0.6, ls="--"))
            p2.text(ax, 220, -155, f"E3 — CP 10\nbord nord Π+3 (X 5–435)\nencoches CL2 15mm\n(40×15 g. / 30×15 d.)", fontsize=4.9, ha="center", va="center", bbox=dict(fc="#fbf8ec", ec="none", pad=0.8))
        else:
            dim(p2, ax, (xlo, ylo), (xhi, ylo), -26, f"L {xhi - xlo:g}mm", fs=5.6)
            d0 = b[3] - poly[0][1]; d1 = b[3] - poly[1][1]
            dim(p2, ax, (xlo, ylo), (xlo, y_n0), -22, f"{d0:.1f}".replace(".", ","), fs=5.2, horiz=False)
            dim(p2, ax, (xhi, ylo), (xhi, y_n1), 22, f"{d1:.1f}".replace(".", ","), fs=5.2, horiz=False)
            p2.text(ax, (xlo + xhi) / 2, (ylo + yhi) / 2 - 8, f"{k} — {sub_}\nbord nord : nez + 3mm\nY={poly[0][1]:.1f} → {poly[1][1]:.1f}mm".replace(".", ","), fontsize=5.1, ha="center", va="center", bbox=dict(fc="#fbf8ec", ec="none", pad=0.9))
        ax.set_xlim(xlo - 68, xhi + 68); ax.set_ylim(ylo - 58, yhi + 28)
    p2.note("CONSEIL", f"Pente unique : {ang}° (complément {angc}°). E3–E5 en CP 10 à X 5–435 (430mm, contre J10 en CP marine 5) : E3 encoches 40×15 g. / 30×15 d. à Y 250–265 ; E4 rétrécie à 360mm (X 45–405) sur Y 250–365 (détail B:4.3).")
    return [p2]

@chap("B:4.3", "Atelier : pièces entaillées")
def c43b(n):
    from matplotlib.patches import Circle
    # ---- Pièces entaillées (PT+PTa, CL2 ajourée, PS, E4)
    p3 = Page("Atelier B:4.3 : Pièces entaillées (PT+PTa, CL2, PS, E4)", "B:4.3", n, sub="Cotes de L, découpe évier, CL2 ajourée (2 fenêtres 360mm), PS et languette arrière d'E4")
    # Colonne gauche : PT+PTa
    a1 = p3.fig.add_axes((0.04, 0.16, 0.29, 0.70)); a1.set_aspect("equal", adjustable="box")
    pts_pt = [(0, 920), (600, 920), (600, -300), (450, -300), (450, -250), (0, -250)]
    a1.add_patch(Polygon(pts_pt, fc="#e6e6e6", ec="#000", lw=0.9))
    cx0, cx1, cy0, cy1 = M.EVIER["decoupe"]; rb = M.EVIER["rainure"]; R = M.EVIER["robinet"]
    a1.add_patch(Rectangle((cx0, -cy1), cx1 - cx0, cy1 - cy0, fc="white", ec="#c0504d", lw=0.9))
    a1.plot([rb["x"][0], rb["x"][0], rb["x"][1], rb["x"][1]], [-rb["y"][0], -rb["y"][1], -rb["y"][1], -rb["y"][0]], color="#1f4fd8", lw=0.9, ls="--")
    a1.add_patch(Circle((R["x"], -R["y"]), R["percage"] / 2, fc="white", ec="#c0504d", lw=0.8))
    p3.text(a1, (cx0 + cx1) / 2, -(cy0 + cy1) / 2, f"Bac\n{cx1 - cx0:g}×{cy1 - cy0:g}", fontsize=5.1, ha="center", va="center", color="#c0504d")
    p3.text(a1, (cx0 + cx1) / 2, -(rb["y"][0] + rb["y"][1]) / 2, "Rainure U\n(à relever)", fontsize=4.8, ha="center", va="center", color="#1f4fd8")
    p3.text(a1, 225, 0, "PT+PTa\nCP Okoumé 18\n600×1220", fontsize=5.2, ha="center", va="center")
    dim(p3, a1, (0, 920), (600, 920), 60, "600", fs=5.3)
    dim(p3, a1, (450, -300), (600, -300), -55, "150", fs=5.1)
    dim(p3, a1, (600, -300), (600, 920), 70, "1220", fs=5.3, horiz=False)
    a1.set_xlim(-80, 740); a1.set_ylim(-410, 1040); a1.axis("off")
    # Colonne centrale : CL2 ajourée verticale (435 × 1527)
    a3 = p3.fig.add_axes((0.35, 0.16, 0.27, 0.70)); a3.set_aspect("equal", adjustable="box"); a3.axis("off")
    cl = M.PIECES["CL2"].box; fm2 = M.PIECES["FM2"].box
    a3.add_patch(Rectangle((cl[0], cl[4]), cl[1] - cl[0], cl[5] - cl[4], fc="#e6e6e6", ec="#000", lw=0.9))
    a3.add_patch(Rectangle((fm2[0], fm2[4]), fm2[1] - fm2[0], fm2[5] - fm2[4], fc="white", ec="#c0504d", lw=0.8, hatch="///"))
    a3.add_patch(Rectangle((45, 1110), 360, 204, fc="white", ec="#c0504d", lw=0.9, hatch="///"))
    a3.add_patch(Rectangle((45, 1332), 360, 192, fc="white", ec="#c0504d", lw=0.9, hatch="///"))
    p3.text(a3, 225, 1212, "360 × 204\n(E3 en bas)", fontsize=4.8, ha="center", va="center", color="#c0504d", weight="bold", bbox=dict(fc="white", ec="none", pad=0.6))
    p3.text(a3, 225, 1428, "360 × 192\n(E4 en bas)", fontsize=4.8, ha="center", va="center", color="#c0504d", weight="bold", bbox=dict(fc="white", ec="none", pad=0.6))
    p3.text(a3, 217.5, 530, f"CL2 — CP 15\n{cl[1] - cl[0]:g} × {cl[5] - cl[4]:g}\nPleine Z 27–1110\nEntaille FM2 :\n27 × {fm2[5] - fm2[4]:g}mm\n(Z {fm2[4]:g}–{fm2[5]:g})", fontsize=5.0, ha="center", va="center")
    p3.text(a3, 217.5, 1625, "45  |  360  |  30", fontsize=4.9, ha="center", va="bottom", color="#333", weight="bold")
    dim(p3, a3, (0, 27), (435, 27), -75, "435", fs=5.2)
    dim(p3, a3, (435, 27), (435, 1554), 75, f"{cl[5] - cl[4]:g}", fs=5.2, horiz=False)
    dim(p3, a3, (0, 27), (0, 1110), -65, "1083", fs=4.9, horiz=False)
    dim(p3, a3, (0, 1110), (0, 1314), -65, "204", fs=4.8, horiz=False)
    dim(p3, a3, (0, 1332), (0, 1524), -65, "192", fs=4.8, horiz=False)
    a3.set_xlim(-145, 595); a3.set_ylim(-110, 1710)
    # Colonne droite haut : PS (plancher penderie/tiroirs)
    a2 = p3.fig.add_axes((0.65, 0.52, 0.31, 0.34)); a2.set_aspect("equal", adjustable="box"); a2.axis("off")
    ps = M.PIECES["PS"].box; a2.add_patch(Rectangle((ps[0], -ps[3]), ps[1] - ps[0], ps[3] - ps[2], fc="#e6e6e6", ec="#000", lw=0.9))
    a2.add_patch(Rectangle((0, -850), 27, 45, fc="white", ec="#c0504d", lw=0.7, ls="--"))
    p3.text(a2, 217.5, -535, f"PS — CP 10mm\n{ps[1] - ps[0]:g} × {ps[3] - ps[2]:g}mm\nÉchancrure FM3 :\n27 × 45mm (si Y 850)", fontsize=5.1, ha="center", va="center")
    dim(p3, a2, (0, -805), (435, -805), -45, "435", fs=5.2)
    dim(p3, a2, (435, -805), (435, -265), 65, "540", fs=5.2, horiz=False)
    a2.set_xlim(-60, 565); a2.set_ylim(-900, -210)
    # Colonne droite bas : E4 (languette 360mm arrière Y 250-365)
    a4 = p3.fig.add_axes((0.65, 0.16, 0.31, 0.32)); a4.set_aspect("equal", adjustable="box"); a4.axis("off")
    pts_e4 = [(x, -y) for x, y in lib.e_poly("E4")]
    a4.add_patch(Polygon(pts_e4, fc="#e6e6e6", ec="#000", lw=0.9))
    a4.add_patch(Rectangle((5, -365), 40, 115, fc="white", ec="#c0504d", lw=0.7, ls="--"))
    a4.add_patch(Rectangle((405, -365), 30, 115, fc="white", ec="#c0504d", lw=0.7, ls="--"))
    p3.text(a4, 220, -155, "E4 — CP 10mm\nAvant 430mm (X 5–435, Π+3)\nArrière 360mm (X 45–405)\nDécoupes 40×115 g. / 30×115 d.", fontsize=4.7, ha="center", va="center")
    dim(p3, a4, (45, -365), (405, -365), -42, "360", fs=5.1)
    dim(p3, a4, (5, -250), (5, -M.pi(5, 3)), -45, f"{250 - M.pi(5, 3):.0f}", fs=4.9, horiz=False)
    dim(p3, a4, (435, -365), (435, -250), 45, "115", fs=4.9, horiz=False)
    a4.set_xlim(-95, 540); a4.set_ylim(-440, 25)
    p3.note("INFO", "CL2 : percer Ø10mm aux angles des 2 fenêtres 360mm (linteaux haut 30mm et milieu 18mm intacts). E4 (CP 10) : découpes 40×115 g. / 30×115 d. pour glisser à travers CL2 ; E3 (CP 10) : encoches 40×15 g. / 30×15 d. (B:4.2).")
    return [p3]

@chap("B:4.4", "Atelier : détails d'assemblage")
def c44b(n):
    from matplotlib.patches import Circle
    # ---- Détails d'assemblage validés (PTa↔M4, TQ1+PL1/PL2 soudés, caisse tiroir 45kg)
    p4 = Page("Atelier B:4.4 : Détails d'assemblage validés", "B:4.4", n, sub="Zoom W1/W2 (17°), ensemble soudé TQ1+PL1/PL2 (5:A + 16:C) et caisse tiroir 45kg (17:A)")
    # Zoom W1/W2
    z1 = p4.fig.add_axes((0.045, 0.20, 0.28, 0.64)); z1.set_aspect("equal", adjustable="box"); z1.axis("off")
    z1.add_patch(Rectangle((250, 882), 50, 18, fc="#c7c9cf", ec="#000", lw=0.8))   # PTa Y 250..300 Z 882..900
    z1.add_patch(Rectangle((300, 879), 65, 21, fc="#d9d0bd", ec="#000", lw=0.8))   # M4 Y 300.. Z 879..900
    z1.add_patch(Rectangle((300, 861), 18, 18, fc="#c9b48a", ec="#000", lw=0.7))   # Ta14
    z1.add_patch(Rectangle((300, 834), 6, 27, fc="#dfc596", ec="#000", lw=0.7))    # FN4 (haut)
    z1.plot([280, 327.8], [900, 885.4], color="#e0218a", lw=1.6)
    z1.plot([280], [900], marker="|", ms=5, color="#e0218a")
    z1.text(275, 916, "PTa (18)", fontsize=5.8, ha="center")
    z1.text(333, 916, "M4 (21)", fontsize=5.8, ha="center")
    z1.text(309, 870, "Ta14", fontsize=5.2, ha="center", va="center")
    z1.text(297, 847, "FN4", fontsize=4.8, ha="right", va="center")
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
    p4.note("INFO", "PL1/PL2 (X 35–75 et 375–415) alignées dans TQ1 (X 30–420, 0 débord) et soudées (16:C, B:4.5) ; 4 vis 4×25 dans M8. Tiroirs : coulisses à billes 500mm sortie totale 45kg ép. 12,7mm H 45mm (17:A).")
    return [p4]

@chap("B:4.5", "Atelier : cornière TQ1, PL1/PL2 et E5")
def c45b(n):
    from matplotlib.patches import Circle
    # ---- Cornière acier TQ1 40×40×3 + M8 + PL1/PL2 + dégagement au-dessus de E5 (vue cuisine NORD)
    p5 = Page("Atelier B:4.5 : Cornière acier TQ1 + PL1/PL2 + M8 (vue cuisine)", "B:4.5", n,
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
    # J10h (joue murale haute X 0–5, CP marine 5) et CM8 (au fond, X 5–435, 430mm, CP marine 5)
    j10h = M.PIECES["J10h"].box
    an.add_patch(Rectangle((-j10h[1], j10h[4]), j10h[1] - j10h[0], j10h[5] - j10h[4], fc="#dfc596", ec="#222", lw=0.8, zorder=2.8))
    an.add_patch(Rectangle((-435, 1564), 430, 215, fc="#f2f2f2", ec="#999", lw=0.5, ls=":", zorder=1.2))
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
    p5.text(an, -220, 1559, "E5 (étagère haut, CP 10 — 430mm)", fontsize=5.1, ha="center", va="center", zorder=5)
    p5.text(an, -225, 1975, "S1 (nez mezz.)", fontsize=5.8, ha="center", va="center", weight="bold", zorder=5)
    p5.text(an, -220, 1650, "CM8 (CP marine 5)\n430mm, fond", fontsize=4.9, ha="center", va="center", color="#666", zorder=2)
    p5.text(an, -2.5, 1650, "J10h", fontsize=4.4, ha="center", va="center", rotation=90, color="#222", weight="bold", zorder=3.6)
    p5.text(an, 17, 1660, "mur\nX=0", fontsize=5.0, ha="center", va="center", rotation=90, color="#444")
    # Cotes de dégagement libre au-dessus d'E5 (le point clé pour Henri !)
    dim(p5, an, (-458, e5[5]), (-458, tq1[4]), 0, f"{gap_tq:g} mm", fs=6.2, horiz=False)
    dim(p5, an, (-515, e5[5]), (-515, m8[4]), 0, f"{gap_m8:g} mm", fs=5.9, horiz=False)
    dim(p5, an, (-tq1[1], 1715), (-tq1[0], 1715), 0, "390", fs=5.3)
    ticks(an, [-450, -415, -375, -280, -190, -100, -75, -35, 0], [1536, 1564, 1739, 1779, 1800, 1934, 1990, 2030],
          "−X (mm) : mur à droite", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    lib.positions(an, [-450, -415, -375, -75, -35, 0], [1554, 1564, 1739, 1779, 1800, 1934, 1990, 2016], fx=lambda v: f"{-v:g}", tol=18, tolx=24)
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
    p5.note("INFO", f"Hauteur libre réelle sur E5 (X 5–435, contre J10h CP marine 5) : {gap_tq:g}mm sous TQ1 (X 30–420, 25mm libres avant J10h) et {gap_m8:g}mm sous M8. Soudure PL1/PL2 alignée (16:C) ; joue J10h en B:4.6.")
    return [p5]

@chap("B:4.6", "Atelier : joue murale J10b et J10+J10h")
def c46b(n):
    """Plan d'atelier complet de la joue murale côté ossature (X 0–5, CP marine 5mm)."""
    p6 = Page("Atelier B:4.6 : Joue murale J10b et J10+J10h (CP marine 5mm)", "B:4.6", n, sub="Profil réel (X 0–5mm, vu de l'est) — passage FM2, découpe en L et tracé des taquets Ta17/Ta18/Ta6")
    a = p6.fig.add_axes((0.06, 0.16, 0.56, 0.70)); a.set_aspect("equal", adjustable="box")
    jb = M.PIECES["J10b"].box; j10 = M.PIECES["J10"].box; jh = M.PIECES["J10h"].box
    fm2 = M.PIECES["FM2"].box; cl2 = M.PIECES["CL2"].box
    # Ossature arrière (X < 0) en pointillés orange pour visualiser l'ancrage réel
    tr3 = M.OSSATURE["TR3"]; r1 = M.OSSATURE["R1"]
    a.add_patch(Rectangle((-265, tr3[3]), 280, tr3[4] - tr3[3], fc=lib.ORANGE, ec="#a55a00", lw=0.6, alpha=0.22, ls="--", zorder=0.5))
    p6.text(a, -272, (tr3[3] + tr3[4]) / 2, "TR3\n(derrière\nFM2)", fontsize=4.5, ha="right", va="center", color="#8c4e00", zorder=1.6)
    # PT (Z 882–900) et M8 (Z 1779–1800) et CL2 (Y 250–265) en contexte discret
    a.add_patch(Rectangle((-275, 882), 290, 18, fc="#e2e2dd", ec="#666", lw=0.6, zorder=1.2))
    a.add_patch(Rectangle((-195, 1779), 210, 21, fc="#e9d1a3", ec="#666", lw=0.6, zorder=1.2))
    a.add_patch(Rectangle((-265, 900), 15, 654, fc="#eceae2", ec="#888", lw=0.6, ls=":", zorder=1.1))
    p6.text(a, -257.5, 1230, "CL2 (250–265)", fontsize=4.7, ha="center", va="center", rotation=90, color="#666", zorder=1.5)
    p6.text(a, -130, 891, "PT (dessus Z 900)", fontsize=4.7, ha="center", va="center", color="#555", zorder=1.5)
    p6.text(a, -97, 1789.5, "M8 (CP bouleau 21)", fontsize=4.7, ha="center", va="center", color="#555", zorder=1.5)
    # Zone réservée FM2 (Z 975–1045) : ne pas recouvrir (vis F6–F9 accessibles)
    a.add_patch(Rectangle((-250, fm2[4]), 250, fm2[5] - fm2[4], fc="#fff4d6", ec="#b58900", lw=0.9, hatch="///", zorder=1.8))
    for vy in (60, 160):
        a.plot([-vy], [996], marker="o", ms=3.5, mfc="white", mec="#c0504d", mew=1.0, zorder=4.5)
    p6.text(a, -110, 1018, "FM2 libre (Z 975–1045)\nvis F6–F9 accessibles", fontsize=4.8, ha="center", va="center", color="#7a5a00", weight="bold",
            bbox=dict(fc="#fff4d6", ec="none", pad=0.7), zorder=3.5)
    # J10b (bas, sous FM2)
    a.add_patch(Rectangle((-jb[3], jb[4]), jb[3] - jb[2], jb[5] - jb[4], fc="#dfc596", ec="#111", lw=1.0, zorder=2.2))
    p6.text(a, -128, 937.5, "J10b (244 × 75)", fontsize=5.1, ha="center", va="center", weight="bold", zorder=3.6)
    # J10+J10h (pièce unique en L au-dessus de FM2)
    l_pts = [(-250, 1045), (-6, 1045), (-6, 1779), (-187.5, 1779), (-187.5, 1554), (-250, 1554)]
    a.add_patch(Polygon(l_pts, fc="#dfc596", ec="#111", lw=1.0, zorder=2.2))
    # Chute d'angle 62,5 × 225 (en pointillés rouge)
    a.add_patch(Rectangle((-250, 1554), 62.5, 225, fc="white", ec="#c0504d", lw=0.8, ls="--", zorder=2.4))
    p6.text(a, -218.75, 1666.5, "chute\n62,5\n×\n225", fontsize=4.7, ha="center", va="center", color="#c0504d", weight="bold", zorder=3.5)
    # Taquets Ta17, Ta18, Ta6 posés sur la face est (X = 5) + positions d'E3/E4/E5 en pointillés
    for tk, lbl, ez0 in (("Ta17", "Ta17 (E3)", 1110), ("Ta18", "Ta18 (E4)", 1332), ("Ta6", "Ta6 (E5)", 1554)):
        tb = M.PIECES[tk].box
        a.add_patch(Rectangle((-tb[3], tb[4]), tb[3] - tb[2], tb[5] - tb[4], fc="#c9a15d", ec="#222", lw=0.75, zorder=3.0))
        a.plot([-250, -6], [ez0, ez0], color="#444", lw=0.6, ls=":", zorder=2.8)
        a.plot([-250, -6], [ez0 + 12, ez0 + 12], color="#444", lw=0.6, ls=":", zorder=2.8)
        p6.text(a, -(tb[2] + tb[3]) / 2, (tb[4] + tb[5]) / 2, lbl, fontsize=4.5, ha="center", va="center", weight="bold", color="#111", zorder=4.0)
    p6.text(a, -128, 1220, "J10\n(244 × 509)\nCP 5mm", fontsize=5.8, ha="center", va="center", weight="bold", zorder=3.5)
    p6.text(a, -97, 1666.5, "J10h\n(181,5 × 225)", fontsize=5.3, ha="center", va="center", weight="bold", zorder=3.5)
    # Cotes principales
    dim(p6, a, (-250, 865), (-6, 865), 0, "244", fs=5.8)
    dim(p6, a, (-187.5, 1820), (-6, 1820), 0, "181,5", fs=5.6)
    dim(p6, a, (-250, 1796), (-187.5, 1796), 0, "62,5", fs=5.0)
    dim(p6, a, (28, 900), (28, 975), 0, "75", fs=5.2, horiz=False)
    dim(p6, a, (28, 975), (28, 1045), 0, "70", fs=5.2, horiz=False)
    dim(p6, a, (28, 1045), (28, 1554), 0, "509", fs=5.5, horiz=False)
    dim(p6, a, (28, 1554), (28, 1779), 0, "225", fs=5.5, horiz=False)
    dim(p6, a, (68, 1045), (68, 1779), 0, "H tot 734", fs=5.7, horiz=False)
    ticks(a, [-250, -187.5, -6], [900, 975, 1045, 1110, 1332, 1554, 1779], "Y (mm) : CL2 à gauche, nez à droite", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    lib.positions(a, [-250, -187.5, -6], [900, 975, 1045, 1110, 1332, 1554, 1779], fx=lambda v: f"{-v:g}", tol=22, tolx=28, rot=0)
    a.set_xlim(-350, 95); a.set_ylim(820, 1885)
    p6.triad(a, None, [(-1, 0, "Y"), (0, 1, "Z")], 0, cote="gauche")
    # Encart repères à droite
    t6 = p6.fig.add_axes((0.66, 0.16, 0.31, 0.70)); t6.set_xlim(0, 1); t6.set_ylim(0, 1); t6.axis("off")
    p6.sec(t6, 0, 0.96, "Repères de débit & pose")
    kvs = [("Matériau", "CP 5mm (2 pièces, X 0–5)"),
           ("J10b (bas)", "244 × 75mm (Y 6–250, Z 900–975)"),
           ("Passage FM2", "libre Z 975–1045 (H 70mm)"),
           ("J10+J10h (L)", "brut 244 × 734mm (Z 1045–1779)"),
           ("Découpe angle", "62,5 × 225mm (Y 187,5–250)"),
           ("Ta17 (sur J10)", "18×18, L 227 (Y 8–235, Z 1092)"),
           ("Ta18 (sur J10)", "18×18, L 227 (Y 8–235, Z 1314)"),
           ("Ta6 (sur J10)", "18×18, L 179,5 (Y 8–187,5, Z 1536)"),
           ("Ancrage réel", "FM2/TR3 + chant CL2 (+ colle D3)"),
           ("Ossature mur", "0 montant derrière Y 6–250 (>TR3)")]
    yy = 0.88
    for k_, v_ in kvs:
        p6.kv(t6, 0, yy, k_, v_, xv=0.40, fs=6.2, fil=0.028); yy -= 0.072
    p6.text(t6, 0, 0.11, lib.u("Ordre de tracé : 1) couper J10b (244×75) et le rectangle brut\n244×734 en CP marine 5mm ; 2) percer Ø10mm à l'angle (Y 187,5 / Z 1554)\npuis scier la chute 62,5×225 ; 3) coller D3 et visser PAR L'ARRIÈRE\nTa17, Ta18 et Ta6 sur la face est (X = 5) avant pose en phase 4d.2."), fontsize=5.9, va="top", color="#333")
    p6.note("ATTENTION", "Aucune fixation dans le pare-vapeur au-dessus de TR3 (pas de montant vertical entre MC1 et V1 dans Y 6–250) :\nJ10+J10h (CP marine 5) tient par les taquets vissés par l'arrière avant pose, collage sur FM2, chant de CL2 et blocage sous M8 (4d.2, C:3.4).")
    return [p6]

# ------------------------------------------------------------------ Document C, chap. 3 : Guide pas à pas (v15)
def _step_page(ref, titre, sub, n, steps, ast=None, note=None):
    rows = [["☐ " + code, op, mat, ctrl] for code, op, mat, ctrl in steps]
    return table_pages(ref, titre, n, ["Étape", "Opération détaillée (pas à pas)", "Pièces / vis / outils", "Plan / contrôle"],
                       rows, [.08, .47, .24, .21], fs=6.45, ast=ast, sub=sub, note=note)

@chap("C:3.1", "Pas à pas : atelier et pré-débit")
def c31c(n):
    steps = [
        ("A1", "Contrôler les panneaux et tasseaux reçus (épaisseur réelle du CP okoumé 18mm au pied à coulisse, équerrage des chants, absence de voile) et identifier la face visible / sens du fil.", "Panneaux CP, barres sapin 2400mm, pied à coulisse, mètre", "B:2.1, B:2.2 · D:2.1 V23"),
        ("A2", "Tracer puis débiter les panneaux rectangulaires (caissons C1–C8, cloisons, étagères E1/E2/E7/E8 en CP 10, marches M1–M7, façades et caisses tiroirs CT1–CT3 largeur 361mm : flancs/arrières CP 10, fonds CP marine 5, 17:A). Étiqueter immédiatement chaque pièce au crayon (ID + sens haut/nord).", "Scie circulaire + rail, crayon, B:3.1", "B:1.1, B:3.1"),
        ("A3", "Usiner M5 prolongée (19:A, Y 363–850mm ; E6 supprimée) : découper proprement l'entaille 15 × 199,5mm destinée à laisser passer la joue J6. Poncer et tester l'emboîtement à blanc sur une chute CP 15mm.", "M5, scie sauteuse (lame fine), lime plate", "B:3.1, B:4.2 · 19:A"),
        ("A4", "Tracer la joue unique J6 en gradins (CP 15mm, X 435–450mm) et la fenêtre ouverte N5 (Y 390–535,5 × Z 1140–1314mm). Percer les 4 angles intérieurs de N5 (Ø10mm) avant de scier à la scie sauteuse ; laisser le linteau haut de 15mm intact.", "J6, perceuse, foret Ø10mm, scie sauteuse", "B:4.1 · D:2.1 V7"),
        ("A5", "Régler la scie à 7,68° (complément 82,32°) une seule fois pour découper M8 (CP bouleau 21mm), E3, E4 et E5 (CP 10mm, 430mm X 5–435) alignées sur le nez oblique + 3mm. Puis usiner sur E3 les encoches CL2 (40×15mm g. / 30×15mm d. à Y 250–265) et rétrécir E4 à 360mm (X 45–405) sur Y 250–365.", "M8, E3–E5, scie + rail, scie sauteuse", "A:2.4, B:4.2, B:4.3"),
        ("A6", "Débiter le plan de travail PT+PTa en une seule pièce en L (600 × 1220mm). Tracer depuis la face cloison SDB (Y −920) et le chant avant (X 600) : découpe traversante du bac (426 × 413mm), rainure en U sous paillasse (défonceuse) et perçage robinet Ø35mm (X 75, Y −661,5). Ébavurer et poncer.", "PT+PTa (LM 65508716), scie sauteuse, défonceuse, scie cloche Ø35mm", "A:4.3, B:2.5, B:4.3"),
        ("A7", "Imprégner à cœur TOUS les chants sensibles du plan de travail (découpe du bac, rainure en U, trou robinet, chant arrière/cloison) puis appliquer 2 à 3 couches de finition étanche (huile/époxy/PU selon choix V22). Laisser sécher complètement hors poussière.", "Finition choisie (V22), pinceau, abrasif 180–240", "B:2.3 · D:2.1 V19, V22"),
        ("A8", "Couper la cornière acier TQ1 (40×40×3, L 390mm, X 30–420) et les platines PL1/PL2 (40×3, L 250mm). Percer Ø4,5mm (4 trous M8 sur aile horizontale + 2 trous S1 par platine à Z 1955/1980). Aligner PL1/PL2 dans TQ1 (0mm débord X) et souder (16:C) ; meuler, ébavurer et peindre antirouille.", "TQ1, PL1, PL2, poste à souder, meuleuse, forets HSS Ø4,5mm", "B:2.2, B:4.4, B:4.5"),
        ("A9", "Débiter le lot CP marine 5mm (chutes en stock : J10b 244×75, J10+J10h brut 244×734 puis découpe 62,5×225 ; CI1–CI4, FN4/FN5, CM1/CM4/CM6/CM8, JEv, FTk, Plth, fonds tiroirs T1–T3). Débiter meuble évier (PEv 564×810, BTv, FAP2 en CP 15 ; PlEv en CP 10) et percer sur PEv les 2 cuvettes Ø35mm (prof. 12–13mm, Y −354). Débiter tasseaux (Ta15/Ta16, Ta17/Ta18/Ta6), coller D3 et visser par l'arrière Ta17/Ta18/Ta6 sur J10 (B:4.6). Usiner CL2 et PS (CP 10), puis coller CT1–CT3.", "CP marine 5 / CP 10 / CP 15, fraise Ø35mm, barres sapin 2400mm, CL2, PS, CT1–CT3, D3", "B:3.1, B:3.2, B:4.3, B:4.6, C:2.2"),
    ]
    return _step_page("C:3.1", "Fiche pas à pas 1/4 : atelier et pré-débit (A1–A9)", "Toutes les découpes, soudures et protections avant d'entrer dans la tiny house", n, steps, ast="C:3.1",
                      note=("CONSEIL", "Ne commencer la pose (C:3.2) qu'une fois l'étanchéité du plan PT+PTa sèche (A7) et la soudure TQ1/PL1/PL2 vérifiée à blanc sous M8 (A8)."))

@chap("C:3.2", "Pas à pas : repérage, mur et sol")
def c32c(n):
    steps = [
        ("0.1", "Nettoyer et dépoussiérer le sol (plancher peuplier 24mm) et le mur (pare-vapeur scotché à X = 0). Vérifier une dernière fois le niveau du sol et l'aplomb du mur avec une règle de 2 m.", "Balai, aspirateur, niveau, règle 2 m", "A:1.1, A:2.1 · D:2.1 V24"),
        ("0.2", "Reporter sur la membrane les axes des montants et traverses à partir de Y = 0 (nez de mezzanine au mur) et Z = 0 (plancher fini) : MC2 (−950→−915), MC1 (−195→−160), V1 (400→435), V3 (838→873), TR2 (1015→1051) et TR3 (977→1015). Confirmer chaque montant par trous tests Ø2mm.", "Mètre, niveau, crayon gras, foret Ø2mm", "A:2.1, A:2.2 · C:2.2"),
        ("0.3", "Tracer la ligne du nez oblique sur le plancher de la mezzanine (pente 7,68°) : Y = 6mm (X 45), 30mm (X 225), 55mm (X 405), 61mm (X 450). Vérifier la réserve de 3mm du canal des platines.", "Fausse équerre, mètre, cordeau/règle", "A:2.4, B:4.2"),
        ("1.1", "Coller la bande de joint (Tescon Vana ou butyle 50mm) aux emplacements exacts de FM1 (400mm), FM2 (400mm) et FM3 (1104mm). Ne jamais inciser le pare-vapeur.", "Bande Tescon/butyle 50mm, ciseaux, maroufle", "B:2.3, C:1.1 · C:2.3"),
        ("1.2", "Présenter FM1 et FM2 d'aplomb, pré-percer Ø5mm traversant / Ø3,5mm ossature et visser F1–F9 en 5×80. Vérifier la horizontalité de FM1 (appui de M5 prolongée). Poser un patch étanche Tescon/butyle sur chaque tête de vis.", "FM1, FM2, vis 5×80 (F1–F9), patchs, niveau", "C:1.1, C:1.2, C:2.1"),
        ("1.3", "Positionner Tm6 (Y 375–550,5, Z 1284–1329) et visser F14–F15 en 5×80 dans V1 + colle D3 (contrôle V10 : vérifier absence de pivotement). Poser un patch étanche sur les têtes.", "Tm6, 2 vis 5×80 (F14–F15), colle D3, patchs", "C:1.2, C:2.1 · D:2.1 V10"),
        ("1.4", "Présenter FM3 au nu de V3 (décroché 27mm devant le mur). Fixer les 4 équerres d'angle en L 25×20×2 (EQ1–EQ4) aux cotes Z 220, 445, 670 et 890mm (décalées des paumelles) : aile 25 sur le chant sud de FM3 (Y 850), aile 20 sur le plat de V3 (Y 850–870, patch étanche sur pare-vapeur), 4 vis 4×30/équerre (avant-trou Ø2,5mm). Vérifier la verticalité de FM3 (porte PP).", "FM3, EQ1–EQ4, 16 vis 4×30, patchs, niveau", "C:1.3, C:2.1"),
        ("2.1", "Présenter à sec les lisses de sol LM et L1–L5 selon le plan de dessus (vérifier particulièrement L2 raccourcie à X 836–1238mm, D03). Marquer leur contour exact au crayon et repérer les points de vis (avant-trous Ø5mm/Ø3,5mm).", "LM, L1–L5, crayon, mètre", "C:1.4 · D03, D:2.1 V25"),
        ("2.2", "Appliquer un cordon continu de mastic-colle MS-polymère sous LM et L1–L5 (4:C). Poser, aligner sur les traits, puis visser en 5×70 (23 vis au total) dans le plancher peuplier 24mm (le dépassement dans la laine de bois dessous est admis).", "Cartouche MS-polymère, pistolet, 23 vis 5×70", "C:1.4, C:2.1 · 4:C"),
        ("2.3", "Point critique anti-éclatement sur L1 et L2 : reculer impérativement la vis d'extrémité côté est à X 1200mm (marge de 38mm avant le bout bois à X 1238mm, au lieu de X 1225mm). Essuyer l'excédent de mastic MS et laisser prendre.", "Mètre, foret Ø3,5mm, chiffon", "C:1.4, C:2.2 · 4:C, V13"),
        ("2.4", "Poser le plancher de penderie/tiroirs PS (CP 10mm, X 0–435) et vérifier que son échancrure contourne proprement FM3 (Y 850) sans frottement. Vérifier également le jeu autour de L1/L2.", "PS, niveau, maillet caoutchouc", "B:4.3, C:1.4"),
    ]
    return _step_page("C:3.2", "Fiche pas à pas 2/4 : repérage, mur et sol (Phases 0–2)", "Membrane intacte, équerres d'angle EQ1–EQ4, cordon MS-polymère et vis de bout X 1200mm (4:C)", n, steps,
                      note=("NE PAS OUBLIER", "Le cordon continu de mastic-colle MS-polymère et le retrait des vis de bout de L1/L2 à X 1200mm (marge 38mm) garantissent la tenue sur le plancher peuplier 24mm sans localiser les solives (4:C)."))

@chap("C:3.3", "Pas à pas : volée 1, cadre cuisine et plan")
def c33c(n):
    steps = [
        ("3.1", "Assembler à BLANC la volée 1 (C1 à C4) sur les lisses L1–L5 : placer E7/E8 (fonds de N1/N2, V1), cloisons CM1–CM4, joues J3/J5 et cloisons intermédiaires CI1–CI4 (4 bords de contact). Vérifier équerrage et diagonales.", "C1–C4, E7, E8, J3, J5, CI1–CI4, équerre", "A:1.4, A:3.2 · D:2.1 V1"),
        ("3.2", "Contrôle de rigidité latérale avant collage (V4) : pousser fermement à la main en X sur la volée 1 assemblée à sec. Si une niche fléchit, renforcer la face nord (option repli : joue partielle).", "Essai manuel, serre-joints de maintien", "A:3.2 · D:2.1 V4"),
        ("3.3", "Coller définitivement (colle D3) et fixer C1–C4, poser/coller les marches M1 à M4 (CP bouleau 21mm) et les taquets dont Ta14 (18×18 sous M4, butée de Tv4), puis coller FN4 (CP marine 5 188×197mm) au nu nord Y 300 sous Ta14 pour fermer N4 côté cuisine. Vérifier le dessus de M4 à Z 900mm.", "M1–M4, Ta14, FN4, colle D3, serre-joints, niveau", "A:1.4, A:1.6, A:3.2, B:1.1"),
        ("4a.1", "Mettre en place la cloison CL2 (entaillée sur FM2) ; la caler et l'ÉTAYER temporairement au sol avec un tasseau de chantier (D08). Ne pas retirer l'étai avant la phase 4d.", "CL2, tasseaux d'étai, niveau, colle D3 (FM2)", "A:1.5, B:4.3 · D:2.1 V11"),
        ("4a.2", "CRITIQUE — Avant de poser le frigo et le plan : découper les 30mm de cloison SDB couvrant MC2 si nécessaire, appliquer la bande Tescon/butyle, puis visser L7 dans MC1 et MC2 (4 vis 5×80, prise 30mm dans l'ossature après crédence 5mm ; V21) + patchs étanches.", "L7, 4 vis 5×80, Tescon, patchs étanches", "A:4.2, C:2.1 · D:2.1 V21"),
        ("4b.1", "Monter le cadre autoportant cuisine reculé de 15mm (façade affleurante X 600) : poser Tv6 sur CL2, AP1 (X 540–585, Y −377→−350, côté frigo), AP3 (X 540–585, Y −920→−893, côté SDB) et AP4 (sous L7 contre le pare-vapeur SANS vis dans la membrane).", "Tv6, AP1, AP3, AP4, colle D3, vis 4×40", "A:3.3, A:4.2 · 3:A"),
        ("4b.2", "Installer le pied AP2 (X 540–585, Y 263–290, Z 0–837) : fixer sa base au sol (pion + cordon MS-polymère) et sa tête sous le rail Tv4 (2 vis 4×40). Poser Tv4 SUR CHANT (X 558–585, Z 837–882) en butée sur Ta14 (Y 300), puis poser Tv5 sous l'emprise de J8/J9.", "AP2, Tv4, Tv5, vis 4×40, MS-polymère, niveau", "A:4.2, C:2.1 · 3:A, D07"),
        ("4b.3", "Contrôler l'ensemble du cadre cuisine : largeur utile de niche frigo = 600mm (Y −350 → 250), hauteur libre sous Tv4 = 837mm (jeu frigo 19mm), horizontalité parfaite du dessus de Tv4/Tv6/L7 à Z 882mm et retrait de 15mm (face avant à X 585mm).", "Mètre, niveau 1,2 m, équerre", "A:4.1, A:4.2 · D:2.1 V17, V18"),
        ("4c.1", "Avant de percer PT définitif, effectuer un ESSAI de perçage en biais à 17° (W1/W2) sur une chute de CP bouleau 21mm (V3) avec gabarit d'angle. Vérifier que la pointe s'arrête bien au-dessus de la face basse de M4.", "Chute CP 21, gabarit 17°, vis 4×50, foret Ø2,5", "B:4.4 · D04, D:2.1 V3"),
        ("4c.2", "Poser le plan de travail fini et étanche PT+PTa (Z 882–900, jeu arrière/cloison). Coller à la PU le chant contre M4 et visser W1 (X 500) et W2 (X 560) en biais à 17° depuis Y ≈ 280 ; noyer et boucher les têtes. Fixer PT par le dessous depuis L7/Tv4/Tv5/Tv6 (jamais de vis dans le chant, V20).", "PT+PTa, colle PU, 2 vis 4×50 (W1/W2), vis dessous", "A:4.1, B:4.4 · D:2.1 V3, V20"),
        ("4c.3", "AVANT de glisser le frigo (accès arrière aux vis dans Tv4 et AP2), fixer le bandeau BTv (X 585–600, cache Tv4) et le fileur FAP2 (X 585–600, cache AP2) affleurants au plan (X 600). Régler ensuite les pieds du frigo Beldeko au PLUS BAS (H 818mm) et le glisser dans sa niche (avant X 600, arrière X 55) ; vérifier ventilation socle (> 200 cm²), prise accessible et jeu 19mm sous Tv4.", "BTv, FAP2, vis 4×30, frigo Beldeko, niveau", "A:4.1, A:4.2, D:1.1 · D:2.1 V18"),
    ]
    return _step_page("C:3.3", "Fiche pas à pas 3/4 : volée 1, cadre cuisine et plan (Phases 3–4c)", "Rigidité volée 1 avant collage, L7 avant frigo, cadre autoportant 3:A et PT+PTa à niveau", n, steps,
                      note=("ATTENTION", "Ordre impératif : L7 vissée dans MC1/MC2 (4a.2) AVANT de glisser le frigo et le plan. Étai de CL2 maintenu jusqu'en phase 4d (C:3.4)."))

@chap("C:3.4", "Pas à pas : volée 2, nez acier et finitions")
def c34c(n):
    steps = [
        ("4d.1", "Coller Tv3 (L 408mm) entre FM3 (X 27) et J5 (X 435), puis poser M5 prolongée (19:A, Y 363–850mm) sur FM1 (vis 4×40 + colle D3), FM3 (Z 1104) et la volée 1. Vérifier que l'entaille 15 × 199,5mm accepte J6 d'aplomb sans forcer.", "Tv3, M5, colle D3, vis 4×40, niveau", "A:1.5, B:4.2 · 19:A"),
        ("4d.2", "Tester à blanc J10b (CP marine 5, Z 900–975) sous FM2 puis J10+J10h (CP marine 5, Z 1045–1779, avec Ta17/Ta18/Ta6 déjà collés et vissés par l'arrière, B:4.6) : vérifier l'accès aux vis F6–F9 de FM2. Coller D3 + fixer J10b et J10+J10h (sur FM2/TR3 et chant nord de CL2 ; ne jamais percer la membrane au-dessus de TR3). Poser Ta15 (430mm, contre M5 à Y 363) et emboîter E3 (CP 10, 430mm) avant CM7/J6. Assembler J6 en gradins (N5 ouverte, B:4.1) avec C5–C8 (collage continu D3 sous M6, V7), poser Ta16 (X 45–405, Y 347–365) sur CM7 et glisser E4 (CP 10) depuis le nord à travers CL2 sur Ta3/Ta16/Ta4.", "J10b/J10+J10h (CP marine 5 + Ta17/Ta18/Ta6), J6, C5–C8, M6, M7, E3–E5, Ta15–Ta16, colle D3", "A:1.5, A:1.6, B:4.1, B:4.3, B:4.6 · D:2.1 V7"),
        ("4d.3", "Contrôle de rigidité latérale de la volée 2 AVANT collage au mur ; vérifier le dégagement de la fenêtre Fen-S (Y 873→1428mm). Coller/serrer l'ensemble, puis RETIRER l'étai temporaire de CL2.", "Serre-joints, mètre, niveau", "A:1.5, A:2.1 · D08"),
        ("5.1", "Présenter la dernière marche oblique M8 (CP bouleau 21mm, Z 1779–1800) et contrôler l'alignement du bord nord avec le nez oblique + 3mm (canal des platines). Vérifier la dernière contremarche (230mm jusqu'au plancher mezzanine Z 2030mm).", "M8, mètre, niveau", "A:2.4, B:4.2 · D:2.1 V8"),
        ("5.2", "Présenter l'ensemble acier soudé TQ1 (40×40×3) + PL1/PL2 (5:A + 16:C) sous M8, platines plaquées contre S1 (ép. 35mm). Fixer d'abord TQ1 sous M8 par 4 vis 4×25 (X 100, 190, 280, 350), puis visser PL1/PL2 dans S1 par 4 vis 4×30 (Z 1955, 1980 ; réserve ≈ 8mm). Vérifier les 173mm libres sur E5.", "TQ1+PL1/PL2 soudés, 4 vis 4×25, 4 vis 4×30", "B:4.5, C:1.6, C:2.1 · V5, V6, V12"),
        ("6.1", "Installer la porte de penderie PP (CP peuplier 15, largeur 418mm, jeu 3mm côté FM3 ; 18:A) avec 3 paumelles de surface (Z 180, 565, 950mm) et poser la poignée/loquet. Tester l'ouverture libre sans frottement sur le plancher PS ni sur CL2.", "PP, 3 paumelles surface, poignée, vis 3,5×30", "C:2.3 · 18:A, D:2.1 V9"),
        ("6.2", "Poser les 2 brides et le tube de tringle penderie Ø25mm (L 408mm) à Z 1015mm, Y 620mm. Vérifier le dégagement réel de 58,5mm sous Ta12/Ta13 permettant d'enfiler facilement le crochet d'un cintre.", "Tringle Ø25, 2 brides, vis, niveau", "A:3.1, B:2.3"),
        ("6.3", "Fixer les 3 paires de coulisses à billes 500mm sortie totale 45kg (ép. 12,7mm, H 45mm ; 17:A) sur J5 et CM3 (ATTENTION CM3 = CP 10mm : vis courtes ≤ 10mm côté niches N2/N3), puis monter les tiroirs T1–T3 (caisses CT1–CT3 largeur 361mm, jeu 13,5/15,5mm ; cales ≤ 0,8mm si besoin). Régler les façades au ras.", "CT1–CT3, façades, 3 paires coulisses 45kg, vis 3,5×10mm, poignées", "A:3.1, B:4.4 · 17:A, V25"),
        ("6.4", "Poser l'évier (silicone sanitaire + languette dans la rainure en U sous paillasse) et le robinet col de cygne (perçage Ø35mm, essai ouverture Fen-C 50°). Tester l'étanchéité de la bonde et du siphon avant de refermer le fond technique.", "Évier, robinet, silicone, siphon", "A:4.3, D:1.2 · D:2.1 V19, V26"),
        ("6.5", "Installer le meuble sous évier : joue de séparation JEv (CP marine 5 contre AP1, Y −382→−377), fond technique démontable FTk (CP marine 5 à 15 cm du mur, X 145–150, Z 0–650 sous bac), plancher bas surélevé PlEv (CP 10, Z 55–65), plinthe Plth (CP marine 5, retrait 10mm). Poser la poubelle coulissante (modèle ≤ 450×425×470mm, 4 vis M5/M6 + rondelles sous PlEv) puis la porte affleurante PEv (2 charnières Ø35 grand recouvrement 28mm, embases en ligne à X 548 dans AP1 via vis 4×25, jeu 4mm).", "JEv, FTk, PlEv, Plth, PEv, 2 charnières Ø35 grd rec., poubelle", "A:4.2, A:4.5, C:1.6, D:1.2"),
        ("6.6", "Essai complet : monter et descendre l'escalier à vitesse normale, contrôler l'absence de jeu ou grincement, vérifier chaque tiroir, la porte PP et la porte PEv (jeu 4mm, pas de choc porte SDB). Prévoir la pose ultérieure du garde-corps en cordes (V15) avant usage quotidien.", "Inspection finale, lampe", "A:1.1 · D:2.1 V15"),
    ]
    return _step_page("C:3.4", "Fiche pas à pas 4/4 : volée 2, nez acier et finitions (Phases 4d–6)", "M5 prolongée, ensemble soudé TQ1/PL1/PL2, porte PP 418mm, tiroirs 45kg, évier et meuble sous évier", n, steps, ast="C:3.4",
                      note=("NE PAS OUBLIER", "Le garde-corps en cordes côté salon (bord sud de M5, V15) reste à concevoir et poser avant la mise en service courante de l'escalier."))

@chap("C:3.5", "Conseils de chantier et contrôles finaux")
def c35c(n):
    tips = [["À sec d'abord", "Assembler chaque sous-ensemble à blanc avant tout collage ; vérifier les équerrages (diagonales égales) et les contacts."],
            ["Origine unique", "Toutes les cotes partent du nez de mezzanine au mur (Y = 0), du pare-vapeur (X = 0) et du plancher fini (Z = 0)."],
            ["Membrane intacte", "Ne jamais ouvrir le pare-vapeur : bande de joint Tescon/butyle sous FM1, FM2, FM3 et L7 + patch étanche sur chaque tête de vis."],
            ["Pré-perçage", "Avant-trous obligatoires selon C:2.2 ; ne jamais visser directement dans le chant d'un contreplaqué (surtout okoumé noyau peuplier, V20)."],
            ["Nez oblique", "Angle unique 7,68° (complément 82,32°). Tracer Y = 6, 30, 55, 61mm à X = 45, 225, 405, 450mm avant coupe (A:2.4, B:4.2)."],
            ["Sol & MS-polymère", "Cordon continu MS-polymère sous LM et L1–L5 + 23 vis 5×70 (4:C). Vis de bout L1/L2 reculées à X 1200mm (marge 38mm, C:3.2)."],
            ["Frigo et plan", "L7 se visse AVANT le frigo et le plan (C:3.3) ; fixer BTv et FAP2 AVANT de glisser le frigo (accès vis arrière) ; pieds frigo au plus bas (818mm) ; jeu 19mm sous Tv4 ; prise accessible."],
            ["Meuble sous évier", "Percer les 2 cuvettes Ø35 de PEv à l'atelier (A9, K 5 mm, Z 190/760) ; charnières GRAND RECOUVREMENT (28 mm) avec embases en ligne à X 548 vissées 4×25 dans AP1 (A:4.5) ; FTk démontable (15 cm) ; jeu PEv = 4mm, Plth retrait 10mm."],
            ["Acier soudé", "PL1/PL2 (X 35–75 / 375–415) alignées dans TQ1 (X 30–420, 0 débord) et soudées (16:C, B:4.5). Contrôler les 173mm libres sur E5."],
            ["Tiroirs & porte", "Coulisses 500mm 45kg (ép. 12,7mm) : jeu 13,5mm/côté avec CT1–CT3 = 361mm (17:A). Porte PP 418mm, jeu 3mm côté FM3 (18:A)."],
            ["Points ouverts", "V22 (choix finition plan), V15 (garde-corps cordes, plus tard), languette évier, référence robinet, 2 charnières Ø35 + poubelle coulissante (KC4) et crédence KC6 (D:1.2, D:2.1)."]]
    return table_pages("C:3.5", "Conseils de chantier et check-list qualité", n, ["Thème", "Consigne / contrôle"], tips, [.22, .78], fs=7.2,
                       sub="Rappels critiques à vérifier avant et pendant le chantier (renvois Fichier:Chapitre)")

def _short(s, n=300):
    s = s.replace("**", "").strip()
    if len(s) <= n: return s
    cut = s[:n]; i = max(cut.rfind(". "), cut.rfind("; "))
    return (cut[:i + 1] if i > n * 0.5 else cut.rstrip()) + " …"

# ------------------------------------------------------------------ Document D, chap. 2 : Vigilances
@chap("D:2.1", "Vigilances V1 à V26", late=True)
def c21d(n):
    V = json.load(open(os.path.join(os.path.dirname(__file__), "..", "model", "vigilances.json"), encoding="utf-8"))
    rows = []
    for v in V:
        ref = M.ANCRES.get(v["code"]); g = CTX["pages"].get(ref); pg_ = lib.ref_tag(g) if g else "?"
        rows.append([v["code"], v["titre"], v["texte"].replace("**", ""), v["statut"], pg_])
    return table_pages("D:2.1", "Points de vigilance", n, ["Réf.", "Sujet", "Texte intégral", "Statut", "Astérisque"], rows, [.05, .14, .63, .09, .09], fs=6.5, ratio=0.90, sub="Texte, statut et emplacement Fichier:Chapitre de chaque astérisque",
                       note=("INFO", "Chaque repère *Vn apparaît une seule fois dans les 4 documents ; la dernière colonne donne son emplacement exact (Fichier:Chapitre)."))
