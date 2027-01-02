"""Chapitres : 3 (suite), 4 (éléments), 5 (débit), 6 (mise en œuvre), 7 (vigilances)."""
import json, os, math, collections, re
import lib, iso
from lib import M, Page, Rectangle, Polygon, plt, auto_label, dim, ticks, CTX, table_pages
from reg import chap
import fiches
from chapters_a import ossature_est, KEYS_ESC, FMT_Y, nom_oss
import ens
from ens import JOUE, ZONES, REELLES, joue_emprise, dims3, ENSEMBLES, ENS_DE, TIROIRS

def _fmt(v):
    """Arrondi propre pour dimensions affichées (supprime le bruit flottant à 3 décimales)."""
    r = round(v) if abs(v - round(v)) < 0.05 else round(v, 1)
    return f"{r:g}".replace(".", ",")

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
    xl_lbl = xw[0] - 45
    if rc:                                                               # lot C : taille des pièces coupées, positions sur les axes
        yw = (yw[0] - 140, yw[1]); hmin = min(r[0] for r in rc.values()); w = xw[1] - xw[0]
        vbase = hmin - 38
        vpas = -max(68, w * 0.055)
        xl_lbl = min(xl_lbl, vbase + vpas - max(60, w * 0.048))
        lib.cotes(pg, a, [(r[0], r[1], r[2]) for r in rc.values()], yw[0] + 180, -70, minlen=w / 4.8, maxrows=2, fs=5.4)
        lib.cotes(pg, a, [(r[2], r[3], r[0]) for r in rc.values()], vbase, vpas, horiz=False, minlen=w / 5.5, maxrows=2, fs=5.2)
        lib.positions(a, [v for r in rc.values() for v in r[:2]], [v for r in rc.values() for v in r[2:]],
                      fx=lambda v: xf(v) if xf else f"{v:g}", tol=max(24, (yw[1] - yw[0]) / 45), tolx=max(55, w / 10.5), rot=0)
        a.set_ylim(*yw)
    m = m or lib.marge(rect, (xw[1] - xw[0], yw[1] - yw[0]))
    ml = max(m, (xw[0] - xl_lbl) + (xw[1] - xw[0]) * 0.14)
    lib.clip(a, xw, yw, (ml, m))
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
    lib.side_labels(pg, a, [i for i in items if i[0] not in placed], xl=xl_lbl, xr=xw[1] + 45)
    return items

def legende_coupes(pg, listes, ref, n, note=""):
    """légende commune à plusieurs coupes : chaque ID une fois, dans l'ordre du modèle (extras inclus)"""
    base = list(M.PIECES) + list(M.OSSATURE) + list(M.FENETRES) + ["Mezz."]
    extras = []
    for lst in listes:
        for i, _ in lst:
            if i not in base and i not in extras:
                extras.append(i)
    ids = [k for k in base + extras if any(k == i for lst in listes for i, _ in lst)]
    lib.legend(pg, RL, [(k, nom_oss(k)) for k in ids], ref, n, note=note)

@chap("C:1.5", "Coupes A et B (Y 200 et Y 700)", late=True)
def c15(n):
    sudx = (-100, 1400); yw = (-100, 2300); zt = list(range(0, 2800, 500))
    mzS = [(0, 1400, *M.MEZZANINE["plancher_z"]), (0, 1400, *M.MEZZANINE["S1_z"])]
    xt = list(range(0, 1400, 250))
    p1 = Page("Coupes A (Y 200mm) et B (Y 700mm) — vue SUD, on regarde vers le nord", "C:1.5", n, sub="Volées 1 et 2, frigo et penderie")
    def bfr2_cut(a):
        a.add_patch(Rectangle((520, 0), 18, 18, fc="#7b1fa2", ec="#3b0764", lw=0.6, alpha=0.9, zorder=5))
    i1 = small_cut(p1, R1, 1, 200, "Y", sudx, yw, xt, zt, "X (mm)", "Z (mm)", None, "Coupe A à Y 200mm : volée 2 et frigo", mz=mzS, avant=bfr2_cut, extra=[("BFr2", (529, 9))], sol=True, mz_z=1,
                   inline=[("FRIGO", (330, 410))])
    i2 = small_cut(p1, R2, 1, 700, "Y", sudx, yw, xt, zt, "X (mm)", "Z (mm)", None, "Coupe B à Y 700mm : volée 1 et penderie", mz=mzS, sol=True, mz_z=1,
                   inline=[("CT1", (640, 127)), ("CT2", (640, 345)), ("CT3", (640, 568))])
    legende_coupes(p1, (i1, i2), "C:1.5", n, note="violet : butée sol frigo BFr2 (X 520–538, Y 120–240)")
    p1.triad(p1.fig.axes[0], None, [(1, 0, "X"), (0, 1, "Z")], 0, cote="gauche"); p1.triad(p1.fig.axes[1], None, [(1, 0, "X"), (0, 1, "Z")], 0)
    return [p1]

@chap("C:1.6", "Coupes C et D (X 405 et Y −600)", late=True)
def c16(n):
    yw = (-100, 2300); zt = list(range(0, 2800, 500))
    p2 = Page("Coupes C (X 405mm, vue EST) et D (Y −600mm, vue NORD)", "C:1.6", n, sub="Nez, platines, tiroirs, mur, évier coupé, parements et fenêtre")
    E = M.EVIER; cx0, cx1, _, _ = E["decoupe"]; bx0, bx1, _, _ = E["contour"]; bz0, bz1 = E["bac_z"]; R_ev = E["robinet"]
    def mur(a):                                                       # ossature coupée à Y −600 et Fen-C : mode YN (plot = −X), donc 0..45 = X −45..0 (dans le mur)
        for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
            if y0 <= -600 <= y1: a.add_patch(Rectangle((0, z0), 45, z1 - z0, fc=lib.ORANGE, ec="#a55a00", lw=0.4, alpha=0.6, zorder=2))
        fy0, fy1, fz0, fz1 = M.FENETRES["Fen-C"]; a.add_patch(Rectangle((0, fz0), 45, fz1 - fz0, fc=lib.BLEU, ec="#3b8aa3", lw=0.5, zorder=2.5))
        # Parements côté cuisine (mode YN = -X => 5 mm = -5..0, 16 mm = -16..0)
        a.add_patch(Rectangle((-5, 900), 5, fz0 - 900, fc="#1a6f8a", ec="#12556b", lw=0.5, alpha=0.88, zorder=3.5))
        a.add_patch(Rectangle((-16, fz1), 16, 2300 - fz1, fc="#cfa968", ec="#6d4c1d", lw=0.5, alpha=0.88, zorder=3.5))
        # Évier coupé (bac Z 650–882, X 122–548 ; rebord Z 900–912 ; silhouette robinet axe bac Y −661,5)
        a.add_patch(Rectangle((-cx1, bz0), cx1 - cx0, bz1 - bz0, fc="#e4f3f9", ec="#1a6f8a", lw=0.85, zorder=4))
        a.add_patch(Rectangle((-bx1, 900), bx1 - bx0, 12, fc="#9ec9d9", ec="#1a6f8a", lw=0.7, zorder=4.4))
        a.add_patch(Rectangle((-R_ev["x"] - 12, 900), 24, R_ev["hauteur"], fc="#d4eef8", ec="#1a6f8a", lw=0.55, ls="--", alpha=0.65, zorder=3.8))
        a.plot([0, 0], [-100, 2300], color="#222", lw=0.9, ls="-", zorder=2.6)
        p2.text(a, 22, 200, "mur\nX<0", fontsize=5.2, ha="center", va="center", rotation=90, color="#555", zorder=5)
    extra = ([(k, (22, (v[3] + v[4]) / 2)) for k, v in M.OSSATURE.items() if v[1] <= -600 <= v[2]]
             + [("Fen-C", (22, (M.FENETRES["Fen-C"][2] + M.FENETRES["Fen-C"][3]) / 2)),
                ("KC6", (-2.5, 1060)), ("Lambris", (-8, 2000)),
                ("EVIER", (-(cx0 + cx1) / 2, (bz0 + bz1) / 2)),
                ("ROBINET", (-R_ev["x"], 900 + R_ev["hauteur"] / 2))])
    i3 = small_cut(p2, R1, 0, 405, "X", (-1000, 950), yw, list(range(-1000, 951, 250)), zt, "Y (mm)", "Z (mm)", lambda v: f"{-v:g}", "Coupe C à X 405mm : nez, platines, tiroirs (section réelle)", mz=lib.mezz_cut(405), sol=True,
                   inline=[("FRIGO", (40, 410))])
    i4 = small_cut(p2, R2, 1, -600, "YN", (-1400, 150), yw, list(range(-1250, 101, 250)), zt, "−X (mm) : mur à droite", "Z (mm)", lambda v: f"{-v:g}", "Coupe D à Y −600mm : mur, évier, KC6 5 mm & lambris 16 mm",
                   mz=[(-1400, 0, *M.MEZZANINE["plancher_z"]), (-1400, 0, *M.MEZZANINE["S1_z"])], avant=mur, extra=extra, sol=True,
                   inline=[("EVIER", (-(cx0 + cx1) / 2, (bz0 + bz1) / 2))])
    legende_coupes(p2, (i3, i4), "C:1.6", n, note="orange : ossature ; bleu : fenêtre/évier ; cyan : KC6 5 mm ; ocre : lambris 16 mm")
    p2.triad(p2.fig.axes[0], None, [(-1, 0, "Y"), (0, 1, "Z")], 0, cote="gauche"); p2.triad(p2.fig.axes[1], None, [(-1, 0, "X"), (0, 1, "Z")], 0)
    p2.note("INFO", "Coupe C : vraies sections obliques (TQ1 = cornière acier 40×40×3, B:4.5). Coupe D : bac évier coupé (Z 650–882) + KC6 5 mm (Z 900–1222 sous Fen-C) + lambris 16 mm (Z > 1736) ; 0 parement derrière L7.")
    return [p2]

@chap("C:1.7", "Garde-corps et ancrages (V15)")
def c17(n):
    GC = M.GARDE_CORPS; DT = M.DECROCHE_TOIT; anc = GC["ancrages"]
    zm5 = M.PIECES["M5"].box[5]; zm4 = M.PIECES["M4"].box[5]
    pts_all = M.garde_corps_path(True)
    h5_min = int(round(M.toit_z(GC["toit_m5_x"][0]) - zm5))
    h5_max = int(round(M.toit_z(GC["toit_m5_x"][-1]) - zm5))
    h4_min = int(round(M.toit_z(GC["toit_m4_option_x"][0]) - zm4))
    h4_max = int(round(M.toit_z(GC["toit_m4_option_x"][-1]) - zm4))
    pg = Page("Garde-corps sud par corde continue tissée en V (M4+M5) et main courante volée 2 (V15)", "C:1.7", n,
              sub="1 corde continue Ø10–12 tissée de haut en bas (14 brins, 15 pitons, pas ≤ 100) + main courante montante TR1/V1 (+50°)")
    # Vue 1 : face sud côté salon (X–Z, bord de M5/M4 à Y = 850)
    a1 = pg.fig.add_axes([0.07, 0.28, 0.39, 0.56]); a1.set_xlim(-80, 845); a1.set_ylim(-40, 2680)
    a1.set_title("Vue sud côté salon : corde continue tissée en V M5+M4 → toit (Y 850)", fontsize=7.4, weight="bold", pad=6)
    a1.set_xlabel("X (mm) : mur à gauche (0)", fontsize=6.4); a1.set_ylabel("Z (mm)", fontsize=6.4)
    a1.tick_params(labelsize=5.8); a1.grid(True, lw=0.25, color="#ddd")
    a1.plot([-80, 820], [0, 0], color="#222", lw=1.0)
    # Mur V3 (X = -35..0)
    a1.add_patch(Rectangle((-35, 15), 35, 2130, fc=lib.ORANGE, ec="#a55a00", lw=0.5, alpha=0.55, zorder=1.5))
    pg.text(a1, -18, 600, "V3\n(Y 838–873)", fontsize=4.9, ha="center", va="center", rotation=90, color="#6d3a00", zorder=4)
    # Escalier M4, M5, J5, Tv3
    for mk, col in (("M4", "#b4b4b4"), ("M5", "#9c9c9c")):
        b = M.PIECES[mk].box
        a1.add_patch(Rectangle((b[0], b[4]), b[1] - b[0], b[5] - b[4], fc=col, ec="#222", lw=0.7, zorder=2))
        pg.text(a1, (b[0] + b[1]) / 2, b[4] - 18 if mk == "M5" else (b[4] + b[5]) / 2, mk, fontsize=5.5, ha="center", va="top" if mk == "M5" else "center", weight="bold",
                bbox=dict(fc="white", ec="none", alpha=0.88, pad=0.35), zorder=7)
    b_j5 = M.PIECES["J5"].box
    a1.add_patch(Rectangle((b_j5[0], b_j5[4]), b_j5[1] - b_j5[0], b_j5[5] - b_j5[4], fc="#d6d6d6", ec="#222", lw=0.6, zorder=1.8))
    pg.text(a1, 442.5, 520, "J5", fontsize=5.0, ha="center", va="center", rotation=90, color="#333",
            bbox=dict(fc="#d6d6d6", ec="none", alpha=0.92, pad=0.25), zorder=4)
    b_tv3 = M.PIECES["Tv3"].box
    a1.add_patch(Rectangle((b_tv3[0], b_tv3[4]), b_tv3[1] - b_tv3[0], b_tv3[5] - b_tv3[4], fc="#a6a6a6", ec="#222", lw=0.5, hatch="xxxx", zorder=1.8))
    pg.text(a1, 230, 1020, "Tv3", fontsize=4.8, ha="center", va="top", color="#222", zorder=4)
    # Décroché du toit à 2 pentes à Y = 850 (X 0 -> 759 -> 820)
    xs_t = [0, DT["x_plat"][0], 820]
    ys_t = [M.toit_z(x) for x in xs_t]
    a1.plot(xs_t, ys_t, color="#8a6d3b", lw=2.0, ls="-", zorder=3.5)
    pg.text(a1, 390, 2560, "Décroché toit Y 850 (Z 2130 → 2540 à X 759)", fontsize=5.0, ha="center", va="bottom", color="#6d4c1d", weight="bold")
    # Corde continue tissée en V — Option B M4 + M5 (A-GC5 : 14 brins, 7 pitons M5/M4 + 8 pitons toit)
    a1.plot([p[0] for p in pts_all], [p[2] for p in pts_all], color="#2a6f97", lw=1.55, zorder=3.6, solid_joinstyle="round")
    a1.plot([p[0] for p in pts_all], [p[2] for p in pts_all], marker="o", ms=3.2, ls="none", mfc="#2a6f97", mec="white", mew=0.4, zorder=6)
    pg.text(a1, 325, 1660, "1 corde continue en V (A-GC5)\nØ10–12 · M5+M4 : 14 brins · pas ≤ 100", fontsize=4.8, ha="center", va="center", color="#1b4f62", weight="bold",
            bbox=dict(fc="white", ec="#2a6f97", lw=0.4, pad=1.2), zorder=7)
    # Cotes H libre réelles : M5 (1022–1243) et M4 (1522–1576) séparées
    z_top_m5 = M.toit_z(GC["toit_m5_x"][-1])
    z_top_r = M.toit_z(GC["toit_m4_option_x"][-1])
    a1.annotate("", xy=(678, z_top_m5), xytext=(678, zm5), arrowprops=dict(arrowstyle="<->", lw=0.7, color="#2a6f97"))
    pg.text(a1, 692, (zm5 + z_top_m5) / 2, f"M5 : {h5_min}–{h5_max}", fontsize=4.9, ha="left", va="center", rotation=90, weight="bold", color="#1b4f62")
    a1.plot([450, 692], [zm5, zm5], lw=0.4, ls=":", color="#2a6f97")
    a1.plot([440, 692], [z_top_m5, z_top_m5], lw=0.4, ls=":", color="#2a6f97")
    a1.annotate("", xy=(768, z_top_r), xytext=(768, zm4), arrowprops=dict(arrowstyle="<->", lw=0.7, color="#333"))
    pg.text(a1, 782, (zm4 + z_top_r) / 2, f"M4 : {h4_min}–{h4_max} (≥ 900)", fontsize=4.9, ha="left", va="center", rotation=90, weight="bold")
    a1.plot([640, 782], [zm4, zm4], lw=0.4, ls=":", color="#666")
    a1.plot([640, 782], [z_top_r, z_top_r], lw=0.4, ls=":", color="#666")
    pg.text(a1, 350, 260, "Fen-S débute à Y 873 (après le décroché Y 850 : 0 gêne)", fontsize=4.8, ha="center", va="center", color="#555")

    # Vue 2 : élévation mur gauche (Y–Z, X = 0) avec V1, V3, TR1, R1, Fen-S, Fen-C et ancrages A-GC5/3/4
    a2 = pg.fig.add_axes([0.54, 0.28, 0.41, 0.56]); a2.set_xlim(-300, 1200); a2.set_ylim(-40, 2960)
    a2.set_title("Élévation mur gauche (X = 0) : décroché Y 850, TR1 / V1", fontsize=7.4, weight="bold", pad=6)
    a2.set_xlabel("Y (mm) : mezzanine à gauche (0), salon à droite", fontsize=6.4); a2.set_ylabel("Z (mm)", fontsize=6.4)
    a2.tick_params(labelsize=5.8); a2.grid(True, lw=0.25, color="#ddd")
    a2.plot([-300, 1200], [0, 0], color="#222", lw=1.0)
    a2.plot([-300, 850], [M.PLAFOND_Z, M.PLAFOND_Z], color="#777", lw=0.7, ls=":")
    pg.text(a2, -260, M.PLAFOND_Z - 35, f"Plafond mur Z {M.PLAFOND_Z}", fontsize=4.3, ha="left", va="top", color="#555")
    # Ossature murale
    for ok in ("V1", "V3", "TR1", "TR2", "TR3", "R1"):
        _, y0, y1, z0, z1, _, _ = M.OSSATURE[ok]
        a2.add_patch(Rectangle((y0, z0), y1 - y0, min(z1, M.PLAFOND_Z) - z0, fc=lib.ORANGE, ec="#a55a00", lw=0.45, alpha=0.48, zorder=1.5))
    pg.text(a2, 417, M.PLAFOND_Z - 105, "V1", fontsize=4.9, ha="center", va="center", color="#6d3a00", weight="bold")
    pg.text(a2, 855, 620, "V3", fontsize=4.9, ha="center", va="center", color="#6d3a00", weight="bold",
            bbox=dict(fc="white", ec="none", alpha=0.85, pad=0.3), zorder=6)
    pg.text(a2, 650, 2080, "TR1", fontsize=4.6, ha="center", va="top", color="#6d3a00", weight="bold")
    pg.text(a2, 120, 2020, "R1", fontsize=4.9, ha="center", va="center", color="#6d3a00", weight="bold")
    # Fenêtres
    for fk, (fy0, fy1, fz0, fz1) in M.FENETRES.items():
        if fy1 > -300 and fy0 < 1200:
            a2.add_patch(Rectangle((max(fy0, -300), fz0), min(fy1, 1200) - max(fy0, -300), fz1 - fz0, fc=lib.BLEU, ec="#3b8aa3", lw=0.5, alpha=0.65, zorder=2))
            pg.text(a2, (max(fy0, -300) + min(fy1, 1200)) / 2, (fz0 + fz1) / 2, fk, fontsize=5.2, ha="center", va="center", color="#1b4f62", weight="bold")
    # Marches M5–M8 + mezzanine
    for mk in ("M5", "M6", "M7", "M8"):
        b = M.PIECES[mk].box
        a2.add_patch(Rectangle((b[2], b[4]), b[3] - b[2], b[5] - b[4], fc="#b4b4b4", ec="#222", lw=0.6, zorder=2.5))
        pg.text(a2, (b[2] + b[3]) / 2, b[5] + 20, mk, fontsize=4.9, ha="center", va="bottom", weight="bold")
    a2.add_patch(Rectangle((-300, 2016), 300, 14, fc="#555", ec="#222", lw=0.5, zorder=2.5))
    pg.text(a2, -150, 2055, "Mezz. Z 2030", fontsize=4.8, ha="center", va="bottom", color="#333")
    # Décroché du toit Y 850 + corde tissée M5+M4 -> toit + main courante volée 2 (TR1 -> V1 -> M8, pente 50°)
    mc = GC["main_courante_volee2"]
    a2.plot([DT["y"], DT["y"]], [DT["z_mur"], DT["z_plat"]], color="#8a6d3b", lw=1.6, ls="--", zorder=4.2)
    a2.plot([p[1] for p in pts_all], [p[2] for p in pts_all], color="#2a6f97", lw=1.6, ls="-", zorder=4.3)
    pg.text(a2, 920, 2420, "Décroché Y 850\n(Z 2130→2540)", fontsize=4.7, ha="left", va="center", color="#6d4c1d", weight="bold",
            bbox=dict(fc="white", ec="#8a6d3b", lw=0.4, pad=1.0), zorder=7)
    pg.text(a2, 650, 1600, "A-GC5\ncorde tissée\nM4 + M5", fontsize=4.7, ha="center", va="center", color="#1b4f62", weight="bold",
            bbox=dict(fc="white", ec="#2a6f97", lw=0.4, pad=1.0), zorder=7)
    a2.plot([mc["y"][0], mc["y"][1]], [mc["z"][0], mc["z"][1]], color="#1d2d44", lw=2.3, ls="-", zorder=4.5, solid_capstyle="round")
    for zz in anc["A-GC3"]["z"]:
        a2.plot([anc["A-GC3"]["y"]], [zz], marker="o", ms=4.5, mfc="#1a9641", mec="white", mew=0.5, zorder=6)
    for zz in anc["A-GC4"]["z"]:
        a2.plot([anc["A-GC4"]["y"]], [zz], marker="o", ms=4.5, mfc="#7b1fa2", mec="white", mew=0.5, zorder=6)
    pg.text(a2, 615, 2245, "A-GC3 (TR1)", fontsize=4.6, ha="left", va="center", color="#147533", weight="bold",
            bbox=dict(fc="white", ec="#1a9641", lw=0.4, pad=0.9), zorder=7)
    pg.text(a2, 270, 2260, "A-GC4 (V1)", fontsize=4.6, ha="right", va="center", color="#5e177c", weight="bold",
            bbox=dict(fc="white", ec="#7b1fa2", lw=0.4, pad=0.9), zorder=7)
    a2.annotate("", xy=(anc["A-GC3"]["y"], anc["A-GC3"]["z"][0]), xytext=(615, 2235), arrowprops=dict(arrowstyle="->", lw=0.5, color="#1a9641"))
    a2.annotate("", xy=(anc["A-GC4"]["y"], anc["A-GC4"]["z"][0]), xytext=(275, 2260), arrowprops=dict(arrowstyle="->", lw=0.5, color="#7b1fa2"))
    pg.text(a2, 130, 2550, "Main courante\nvolée 2 (+50°)", fontsize=4.6, ha="right", va="center", color="#1d2d44")

    # Tableau synthèse des ancrages
    tb = pg.ax([0.06, 0.11, 0.89, 0.11], equal=False); tb.set_xlim(0, 1); tb.set_ylim(0, 1)
    tb.add_patch(Rectangle((0, 0), 1, 1, fc="#f6f7f9", ec="#555", lw=0.6))
    rows_t = [
        ("A-GC5", f"M5 (Y 821) + M4 (Y 825) → toit (Y 850, Z {int(round(M.toit_z(GC['toit_m5_x'][0])))}–{int(round(z_top_r))})", "Phase 13.1", "POINT D'ARRÊT : relever chevrons, coupe, section/vis lisse, réf./charge pitons et tension/arrêt corde"),
        ("A-GC3", "TR1 (Y 568, Z 2128)", "Phase 3.2", anc["A-GC3"]["note"]),
        ("A-GC4", "V1 (Y 417, Z 2310)", "Phase 3.2", anc["A-GC4"]["note"]),
    ]
    for i, (cid, pos, ph, nt) in enumerate(rows_t):
        yy = 0.78 - i * 0.28
        pg.text(tb, 0.015, yy, cid, fontsize=5.8, weight="bold", va="center", color="#1d2d44")
        pg.text(tb, 0.095, yy, pos, fontsize=5.5, va="center", color="#222")
        pg.text(tb, 0.47, yy, ph, fontsize=5.4, weight="bold", va="center", color="#b01818")
        pg.text(tb, 0.555, yy, nt, fontsize=4.9, va="center", color="#444")
    pg.note("ATTENTION", f"*POINT D'ARRÊT avant perçage : relevé chevrons, coupe lisse/membrane, réf. pitons et système tension/arrêt corde à valider (1er piton toit X {GC['toit_m5_x'][0]} hors lambris 16 mm ; volée 1 et côté est restent ouverts).\nMain courante Ø40 L 800mm déportée X {mc['x']} mm (44 mm libres devant lambris 16 mm, 3× 6×90 ; supports/embouts à définir) : poser après essai 10.1. Essai corde (C:3.4).")
    return [pg]

@chap("C:2.1", "Tableau des fixations et assemblages")
def c21(n):
    rows = [[r, v, q, e, c, nt] for r, v, q, e, c, nt in M.FIXATIONS]
    rows.append(["—", "ASSEMBLAGES CAISSONS & MARCHES", "", "", "", "méthode unique : colle D3 + tasseau vissé (0 vis chant 5 ou 11,3mm)"])
    rows += [[r, v, q, e, c, nt] for r, v, q, e, c, nt in M.ASSEMBLAGES]
    tot = collections.Counter()
    for r, v, q, e, c, nt in M.FIXATIONS + M.ASSEMBLAGES:
        if not v.startswith("colle "): tot[v] += q
    rows.append(["Total", "comptes exacts", "—", "toutes liaisons", "C:2.1", " ; ".join(f"{v} : {q}" for v, q in tot.items()) + " (hors marge ±10 %)"])
    out = table_pages("C:2.1", "Tableau des fixations et assemblages", n, ["Réf.", "Vis", "Qté", "Élément", "Fixé sur", "Position et remarque"], rows, [.11, .13, .05, .14, .14, .43], fs=6.1, ast="C:2.1",
                      sub="Ancrages structurels (C:1.1–C:1.4) + assemblages caissons, marches, étagères et tiroirs")
    for i, pg in enumerate(out):                                   # page du tableau de chaque vis F (légendes de C:1.1 à C:1.3)
        for t in pg.texts:
            m = re.fullmatch(r"F(\d+)(?:-F(\d+))?", t.get_text())
            if m: lib.CTX["elem"].update({f"F{j}": n + i for j in range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1)})
    lib.CTX["elem"].update({f"EQ{j}": n for j in range(1, 5)})
    return out

@chap("C:2.2", "Avant-trous et contrôles")
def c22(n):
    pt = [["5×80", "Ø3,5mm", "Ø5mm (tête fraisée)", "FM1–FM2, Tm6, L7 → ossature (traverser bande Tescon/butyle ; L7 : 80−45−5 = 30mm prise ; C:1.2, C:3.2–C:3.3)"],
          ["Équerre L 25×20×2", "Ø2,5mm", "—", "EQ1–EQ4 (FM3/V3 : 16× 4×30) + AP1–AP3 sous Tv4 (3 équerres : 12× 4×20, C:2.1)"],
          ["5×70 + MS", "Ø3,5mm", "Ø5mm", "LM, L1–L5 → plancher peuplier 24mm + mastic-colle MS ; bouts L1/L2 à X 1180mm (dégage Tp1a/b ; C:3.2)"],
          ["5×30 (TX25 charp./A2)", "Ø3,2mm (S1)", "Ø5,5mm (acier)", "PL1/PL2 (L 260, Z 1740–2000) → S1 (35mm) à Z 1965/1990 (tête plate large, jamais vis placo ; réserve 8mm, EC5 ~345–430 kg)"],
          ["4×50", "Ø2,5mm", "Ø4mm", "W1/W2 (PTa → M4 en biais ≈ 17°, essai chute préalable ; B:4.4) et Tv2 → Tv1"],
          ["4×40", "Ø2,5mm", "Ø4mm (lamage Tv4)", "M5→FM1/Tv3 & M6→Tm6 (lamage Ø10 prof. 6 mm+bouchons+R10) ; PT←L7/Tv5/Tv6 ; PT←Tv4 (lamage Ø10 prof. 20) ; AP4→L7 ; BFr1/BFr2→sol"],
          ["4×30", "Ø2,5mm", "Ø4mm (fraisé 2mm)", "Taquets→M1–M8, Taquets→J6/CL2 (butée prof. 1mm max), BTv/FAP2, EQ1–EQ4, EQ-L7-v (2× Ta26/CL2)"],
          ["4×25", "Ø2,5mm (bout L7)", "Ø4,5mm (acier)", "EQ-L7 opt. A (40×40×3 L 42) → bout L7/Tv6 (aile horiz. Y 197, avant-trou Ø2,5 obligatoire)"],
          ["3,5×25", "Ø2,0mm", "Ø3,5mm", "Taquets→CM1–CM8 / E2–E5 ; Sol-parois (pieds 18×18 cachés) ; CT flancs/avants (exception chant CP 12 : avant-trou Ø2 oblig. + serrage)"],
          ["3,5×20", "Ø2,0mm", "Ø3,5mm", "J10/J10h→Ta17/18/6 AVANT pose ; fonds CT (Ø2 oblig.) ; JEv→AP1 ; PlEv-Ta ; verr. 2 capots U V5 sous S1"],
          ["3,5×16", "Ø2,0mm", "Ø3,5mm", "4 languettes évier (20×2mm) dans tranche verticale PT 18mm (marge 10mm avant Tv4) ; brides tringle côté J6"],
          ["3,5×10", "Ø2,0mm", "—", "Coulisses à billes sur CM3 (CP 12 [11,3mm] : 0 débouchage), J6 continue et caisses CT1–CT3 (à plat en 2.2)"],
          ["4×20 (métal/bois)", "Ø2,0–2,5mm", "Ø4,5mm (acier)", "Cornière TQ1 40×40×3 → M8 bouleau 21mm (prise 17mm, marge 4mm ; B:4.5) + équerres AP1–AP3 sous Tv4"],
          ["Soudure", "—", "—", "PL1/PL2 alignées (0 débord X) soudées sur cornière TQ1 (B:4.4–B:4.5) ; meuler proprement"],
          ["Trous tests", "Ø2,0mm", "—", "Repérage des montants et traverses avant toute fixation murale (C:3.2)"]]
    return table_pages("C:2.2", "Tableau des avant-trous et contrôles", n, ["Vis / opération", "Avant-trou", "Perçage traversant", "Précaution / contrôle"], pt, [.17, .12, .17, .54], fs=6.15,
                       sub="Diamètres de perçage recommandés (sapin, contreplaqué et acier)",
                       note=("NE PAS OUBLIER", "Hors exceptions CT1–CT3 et languettes évier (avant-trou Ø2 oblig.), JAMAIS de vis dans un chant 5/11,3mm. Essai 120 kg APRÈS fixation S1 + collage + 24h."))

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
    pg.ast("A:3.1"); pg.note("ATTENTION", f"Tringle Ø{M.TRINGLE['diam']}mm à Y {M.TRINGLE['y']}mm, Z {M.TRINGLE['z']}mm (285mm de PP et CL2, 58,5mm sous Ta12/Ta13, 965,5mm sous tringle). Fond pare-vapeur FPb/FPh (CP marine 5, X 0–5, cordon MS, 0 vis).\nJoue murale J10/J10b/J10h (CP marine 5) ; CL2 ajourée (2× 360mm) ; E3–E5 à 430mm (CP 12 [11,3]). Tiroirs (B:4.4) : caisse 362,7mm 5 faces, coulisses sur J5+J6 continue, jeu 13,0/13,0mm.")
    return [pg]

@chap("A:3.2", "Niche N4 et étagères", late=True)
def c32a(n):
    pg = Page("Niche N4 (vue SUD) et coupe étagères E3–E5", "A:3.2", n, sub="Option 1 + fusion joues : J12s/J14n au sol ; N4 prof. 538,7 mm ; coupe verticale E3–E5 (X 5–435)")
    rect = (0.04, 0.41, 0.49, 0.49)
    a = pg.fig.add_axes(rect); a.set_aspect("equal", adjustable="box")
    lib.draw_vue(pg, a, "SUD", pieces=set(M.PIECES) - set(M.ENVIRONNEMENT) - set(M.PLAN_DE_TRAVAIL))
    ticks(a, list(range(400, 1301, 100)), list(range(0, 951, 250)), "X (mm)", "Z (mm)")
    xw, yw = (380, 1320), (-200, 960); items, ent = [], []
    nic = [(nm, *(float(v) for v in x.split("–")), *(float(v) for v in z.split("–"))) for nm, x, z, *_ in M.NICHES]
    lib.cotes(pg, a, [(x0, x1, z0) for _, x0, x1, z0, z1 in nic], -45, -45, maxrows=3, fs=5.4)
    lib.cotes(pg, a, [(z0, z1, x1) for _, x0, x1, z0, z1 in nic], 1290, 40, horiz=False, maxrows=3, fs=5.4)
    lib.positions(a, [v for _, x0, x1, z0, z1 in nic for v in (x0, x1)], [v for _, x0, x1, z0, z1 in nic for v in (z0, z1)], tol=14, rot=0)
    for nm, x, z, *_ in M.NICHES:
        x0, x1 = (float(v) for v in x.split("–")); z0, z1 = (float(v) for v in z.split("–"))
        a.add_patch(Rectangle((x0, z0), x1 - x0, z1 - z0, fc="none", ec="#7e57a8", lw=1.0, ls="--", zorder=7))
        items.append((nm, ((x0 + x1) / 2, (z0 + z1) / 2))); ent.append((nm, f"Niche {nm} ouverte côté salon (contour violet)", n))
    lib.CTX["elem"]["N4"] = n
    for k, p in M.PIECES.items():
        if p.grp != "E" and k not in ("M1", "M2", "M3", "M4", "T1", "T2", "T3", "CM4", "J12s", "J6"): continue
        v = lib.visible("SUD", k)
        if k == "CM4":
            b = M.PIECES[k].box; v = ((b[0] + b[1]) / 2, 770)
        elif k == "J12s":
            v = (1044, 130)
        elif k == "J6":
            v = (442.5, 450)
        if v and xw[0] < v[0] < xw[1] and yw[0] < v[1] < yw[1]: items.append((k, v)); ent.append((k, p.desc))
    mg = lib.marge(rect, (940, 1020)); lib.clip(a, xw, yw, (mg, mg))
    placed = {nm for nm, pos in items if nm in ("J12s", "N4", "T1", "T2", "T3") and lib.inline_label(pg, a, nm, *pos, fs=5.7, fc=None)}
    lib.side_labels(pg, a, [i for i in items if i[0] not in placed], xl=xw[0] - 45, xr=xw[1] + 45, fs=5.2)

    # Coupe verticale E3–E5 (X 0..450, Z 1050..1830, vue SUD) entre la vue SUD et la légende
    ae = pg.fig.add_axes((0.555, 0.41, 0.17, 0.49)); ae.set_aspect("equal", adjustable="box")
    for k_ in ("J6", "J10", "J10h", "M5", "M6", "M7", "M8", "E3", "E4", "E5", "Ta1", "Ta3", "Ta5", "Ta6", "Ta15", "Ta17", "Ta18", "TQ1"):
        b_ = M.PIECES[k_].box
        fc_ = "#cfa968" if M.PIECES[k_].mat.startswith("Sapin") else ("#909090" if k_ == "TQ1" else "#e6e6e6")
        ae.add_patch(Rectangle((b_[0], b_[4]), b_[1] - b_[0], b_[5] - b_[4], fc=fc_, ec="#222", lw=0.6, alpha=0.92, zorder=2))
        if k_ not in set(p[0] for p in items):
            ent.append((k_, M.PIECES[k_].desc))
    for ek, ylbl in (("E3", 1116), ("E4", 1338), ("E5", 1560)):
        pg.text(ae, 150 if ek == "E3" else 220, ylbl, ek, fontsize=5.2, weight="bold", ha="center", va="center", bbox=dict(fc=lib.PALE, ec="none", pad=0.25), zorder=6)
    pg.text(ae, 160, 1790, "M8", fontsize=4.8, weight="bold", ha="center", va="center", zorder=6)
    pg.text(ae, 220, 1756, "TQ1", fontsize=4.4, weight="bold", ha="center", va="center", bbox=dict(fc="white", ec="none", pad=0.15), zorder=6)
    pg.text(ae, 345, 1114, "M5", fontsize=4.6, weight="bold", ha="center", va="center", bbox=dict(fc="white", ec="none", pad=0.15), zorder=6)
    pg.text(ae, 220, 1227, "↕ 211", fontsize=4.7, color="#1f4fd8", ha="center", va="center", weight="bold")
    pg.text(ae, 220, 1448, "↕ 211", fontsize=4.7, color="#1f4fd8", ha="center", va="center", weight="bold")
    dim(pg, ae, (5, 1080), (435, 1080), 0, "430", fs=4.8)
    ticks(ae, [5, 220, 435], [1110, 1332, 1554, 1779], "X (mm)", "Z (mm)")
    ae.set_xlim(-35, 480); ae.set_ylim(1040, 1835)
    pg.text(ae, 0.5, 1.02, "Coupe E3–E5 (vue SUD)", transform=ae.transAxes, ha="center", fontsize=6.4, weight="bold")

    # Légende compactée (dédoublonnée)
    seen_ent, ent_uniq = set(), []
    for row_e in ent:
        if row_e[0] not in seen_ent:
            seen_ent.add(row_e[0]); ent_uniq.append(row_e)
    lib.legend(pg, (0.745, 0.41, 0.24, 0.49), ent_uniq, "A:3.2", n, note="J12s au sol (CP 12) ; E3–E5 : 430mm sur Ta1–Ta6, Ta15/17/18")
    rows = [[nm, x, z, bas, haut, g, d, ci] for nm, x, z, bas, haut, g, d, ci in M.NICHES]
    t = pg.fig.add_axes((0.04, 0.13, 0.92, 0.22)); t.set_xlim(0, 1); t.set_ylim(0, 1); t.axis("off")
    cols = ["Niche", "X", "Z intérieur", "Bas", "Haut", "Gauche", "Droite", "Fond"]; xs = [0, .08, .22, .36, .50, .64, .78, .90]
    t.add_patch(Rectangle((0, .82), 1, .12, fc="#222", ec="none"))
    for x, c in zip(xs, cols): pg.text(t, x + .005, .88, c, color="white", fontsize=7, va="center", weight="bold")
    for i, r in enumerate(rows):
        y = .82 - .14 * (i + 1)
        if i % 2 == 0: t.add_patch(Rectangle((0, y), 1, .14, fc=lib.ALT, ec="none"))
        t.plot([0, 1], [y, y], color="#b9b9b4", lw=0.4, solid_capstyle="butt")
        r = [r[0], f"{r[1]}mm", f"{r[2]}mm"] + list(r[3:])
        for x, v in zip(xs, r): pg.text(t, x + .005, y + .07, v, fontsize=7, va="center")
    pg.text(t, 0, 0.50, lib.u("Fusion joues + Option 1 (v15.33) : joues sud C1–C3 réunies en J12s (Z 0–654) et joues nord M1–M4+N4 réunies en J14n (Z 0–879), toutes deux au sol devant L1/L2 décalées de 11,3 mm."), fontsize=6.4, va="center")
    pg.text(t, 0, 0.34, lib.u("Ancienne niche N5 supprimée : joue unique J5+J6 pleine (Y 63–835 × Z 27–1779, B:4.1) et cloison CM7 entière (volume ex-N5 fermé sous M6)."), fontsize=6.55, va="center")
    pg.text(t, 0, 0.14, lib.u("N4 (seule niche conservée) : ouverte côté salon sur 538,7 mm (Y 311,3–850, CI4 supprimée), fermée côté cuisine (Y 300–311,3) directement par J14n (collée D3 sous Ta14).\nÉtagères C7–C8 (CP 12 [11,3], 430mm, X 5–435) : E3 Y 363 / E4 Y 363,7 sur Ta15/Ta16 ; CL2 ajourée (B:4.3)."), fontsize=6.35, va="center", linespacing=1.22)
    pg.ast("A:3.2"); pg.note("ATTENTION", "V1, V2 et V4 RÉGLÉS (v15.33) : C1–C3 fermés et contreventés par J12s (sud) + J14n (nord) au sol devant L1/L2 ; N4 fermée côté cuisine par J14n.")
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
    # Emprise discrète de l'évier, PT/PTa et butées sol frigo BFr1/BFr2
    lib.draw_evier(a, "DESSUS", zorder=4.2, show_robinet=True, alpha=0.38, dashed=True)
    for k_pt in ("PT", "PTa"):
        bp = M.PIECES[k_pt].box
        a.add_patch(Rectangle((bp[0], -bp[3]), bp[1] - bp[0], bp[3] - bp[2], fc="none", ec="#444", lw=0.55, ls=":", zorder=4.0))
    for y0_b, y1_b in ((-330, -210), (120, 240)):
        a.add_patch(Rectangle((520, -y1_b), 18, y1_b - y0_b, fc="#7b1fa2", ec="#3b0764", lw=0.55, alpha=0.85, zorder=5.0))
    xw, yw = (-120, 1500), (-950, 950)
    ticks(a, list(range(0, 1500, 250)), list(range(-750, 751, 250)), "X (mm)", "Y (mm)", yfmt=FMT_Y)
    pg.triad(a, (1300, 120), [(1, 0, "X"), (0, 1, "−Y")], 120)
    items, ent = [], []
    for k in ("L1", "L2", "L3", "L4", "L5", "LM", "Tm6", "FM1", "FM2", "FM3", "TQ1", "Tv1", "Tv2", "Tv3", "L7", "Tv4", "Tv5", "Tv6", "AP1", "AP2", "AP3", "AP4"):
        b = M.PIECES[k].box; d = dims3(k)
        items.append((k, ((b[0] + b[1]) / 2, -(b[2] + b[3]) / 2))); ent.append((k, f"{d[2]:g}×{d[1]:g}, L {d[0]:g}mm : {M.PIECES[k].desc}"))
    E = M.EVIER; R_ev = E["robinet"]
    items += [("BFr1", (529, 270)), ("BFr2", (529, -180)), ("EVIER", ((E["decoupe"][0] + E["decoupe"][1]) / 2, -(E["decoupe"][2] + E["decoupe"][3]) / 2)), ("ROBINET", (R_ev["x"], -R_ev["y"]))]
    ent += [("BFr1", nom_oss("BFr1")), ("BFr2", nom_oss("BFr2")), ("EVIER", nom_oss("EVIER")), ("ROBINET", nom_oss("ROBINET"))]
    Rs = lib.rects("DESSUS", [k for k, _ in items if k in M.PIECES])
    lib.cotes(pg, a, [(r[0], r[1], r[2]) for r in Rs.values()], -880, -40, minlen=100, maxrows=2, fs=5.4)
    lib.cotes(pg, a, [(r[2], r[3], r[1]) for r in Rs.values()], 1290, 40, horiz=False, minlen=100, maxrows=2, fs=5.4)
    lib.positions(a, [v for r in Rs.values() for v in r[:2]], [v for r in Rs.values() for v in r[2:]], fy=FMT_Y, tol=28, tolx=34)
    mg = lib.marge(lib.PLAN, (1620, 1900)); lib.clip(a, xw, yw, (mg, mg))
    a.set_position([0.045, 0.165, 0.66, 0.715])
    lib.side_labels(pg, a, items, xl=xw[0] - 45, xr=xw[1] + 45, fs=5.3)
    lib.legend(pg, lib.LEG, ent, "A:3.3", n, note="orange : ossature ; pointillés : PT/PTa ; bleu pâle : évier/robinet ; violet : BFr1/BFr2")
    return [pg]

@chap("A:3.4", "Renforts : perspective depuis le sud-est", late=True)
def c34a(n):
    pg = Page("Renforts : perspective depuis le sud-est (sapin et platines)", "A:3.4", n, sub="Position des renforts, cornière TQ1 (L réel), PL1/PL2 soudées et taquets"); a = pg.ax(lib.PLAN)
    keys = [k for k in sapin_keys() if k not in M.ENVIRONNEMENT]
    iso.draw_iso(pg, a, "SE", keys=keys + ["M8"], ossature=True, fenetres=False, mezzanine=False, zmax=2200, alpha_keys={"M8": 0.45})
    # Repères BFr1/BFr2 au sol (violet) + ligne solive S1 (pointillés orange)
    for y0_b, y1_b in ((-330, -210), (120, 240)):
        iso.solid(a, "SE", [(520, y0_b), (538, y0_b), (538, y1_b), (520, y1_b)], 0, 18, "#7b1fa2", ec="#3b0764", lw=0.6, z=3.2, alpha=0.85)
    sp = M.MEZZANINE["S1_poly"]; sz = sum(M.MEZZANINE["S1_z"]) / 2
    a.plot([iso.proj("SE", x, y, sz)[0] for x, y in sp[:2]], [iso.proj("SE", x, y, sz)[1] for x, y in sp[:2]], color="#a55a00", lw=1.0, ls="--", zorder=2.8)
    iso.triad_iso(pg, a, "SE")
    ids = iso.label_ids(pg, a, "SE", ["FM1", "FM2", "FM3", "Tm6", "TQ1", "PL1", "PL2", "L7", "Tv3", "Tv4", "Tv5", "Tv6", "AP1", "AP2", "AP3", "AP4", "LM", "L1", "L2", "L3", "L4", "L5", "Ta14", "Ta15", "Ta16", "M8"], fs=5.6)
    extras = []
    for nm, pt3, of in (("BFr1", (529, -270, 9), [(1.4, -0.6), (1.8, -0.1)]), ("BFr2", (529, 180, 9), [(1.4, -0.7), (1.0, -1.2)]), ("S1", (950, M.pi(950, -17.5), sz), [(1.2, 0.9), (0.4, 1.3)])):
        if auto_label(pg, a, nm, iso.proj("SE", *pt3), fs=5.3, offs=of):
            extras.append((nm, nom_oss(nm)))
    lib.legend(pg, lib.LEG, [(k, M.PIECES[k].desc) for k in ids] + extras, "A:3.4", n,
               note="orange : ossature ; M8 transparente ; violet : BFr1/BFr2 ; Ta* : taquets (C:2.1) ; EQ1–EQ4 (FM3/V3) & EQ-L7 (Ta26, L7/Tv6→CL2) opt. A L 42mm")
    return [pg]

# ------------------------------------------------------------------ Document B, chap. 1 : Nomenclature (synthèse 2 pages §9)
@chap("B:1.1", "Nomenclature & fiche de débit synthèse")
def c11b(n):
    def _dim_str(k):
        if k in M.OBLIQUES and k in ("M8", "E3", "E4", "E5"):
            poly = iso.piece_poly(k)
            xs_ = [p[0] for p in poly]; ys_ = [p[1] for p in poly]
            bx, by, bz = sorted((max(xs_) - min(xs_), max(ys_) - min(ys_), M.PIECES[k].box[5] - M.PIECES[k].box[4]), reverse=True)
            return f"brut {_fmt(bx)}×{_fmt(by)}×{_fmt(bz)}"
        d = dims3(k)
        return f"{_fmt(d[0])}×{_fmt(d[1])}×{_fmt(d[2])}mm"
    def _row_piece(k):
        p = M.PIECES[k]
        if k == "J6": desc = "Joue unique pleine (sans N5)"
        elif k in ("M8", "E3", "E4", "E5"): desc = f"{p.desc} (min {_fmt(dims3(k)[1])})"
        else: desc = p.desc
        return [k, desc, p.mat, _dim_str(k), k]
    groups_p1 = ["Marches", "Penderie", "Niches", "Tiroirs", "C7-C8"]
    def build_rows(target_names):
        out_r = []
        for nom, desc, ids in ENSEMBLES:
            if nom not in target_names:
                continue
            out_r.append([f"§ {nom} : {desc}", "", "", "", None])
            if nom == "Tiroirs":
                for k in ids:
                    if k in TIROIRS or k in ("CT1", "CT2", "CT3"):
                        continue
                    out_r.append(_row_piece(k))
                out_r.append(["T1–T3 (×3)", "Caisses 500×362,7×175 (CP 12 [11,3] + fond CP 5)", "CP 12 (11,3) + CP 5", "15 pièces (3×5)", None])
            else:
                for k in ids:
                    if k == "FRIGO":
                        continue
                    out_r.append(_row_piece(k))
        return out_r

    p1_rows = build_rows(groups_p1)
    p2_rows = build_rows(["Renforts et fixations", "Plan de travail"])
    # Coupure propre en 2 colonnes équilibrées par page (sans laisser un bandeau § seul en bas de colonne gauche)
    def split_cols(rows):
        mid = (len(rows) + 1) // 2
        if str(rows[mid - 1][0]).startswith("§ "):
            mid -= 1
        return rows[:mid], rows[mid:]

    cols_lbl = ["ID", "Désignation", "Matériau", "Dim. (L×l×ép.)"]
    widths = [0.11, 0.43, 0.22, 0.24]
    xs = [sum(widths[:i]) for i in range(len(widths))]
    pages = []
    for pi, (rows, titre_s, has_note) in enumerate((
        (p1_rows, "Nomenclature & fiche de débit synthèse (1/2)", False),
        (p2_rows, "Nomenclature & fiche de débit synthèse (2/2)", True),
    )):
        pg = Page(titre_s, "B:1.1", n + pi, sub="Pièces regroupées par ensemble (hors FRIGO, CT1–CT3 et cotes X/Y/Z ; détail calepinage B:3.1)")
        left_r, right_r = split_cols(rows)
        y_bot = 0.12 if has_note else 0.11
        h_box = 0.895 - y_bot
        max_r = max(len(left_r), len(right_r))
        hh = 0.036
        rh = (h_box - hh - 0.01) / max_r
        for ox, chunk in ((0.035, left_r), (0.515, right_r)):
            a = pg.fig.add_axes((ox, y_bot, 0.45, h_box)); a.set_xlim(0, 1); a.set_ylim(0, h_box); a.axis("off")
            a.add_patch(Rectangle((0, h_box - hh), 1, hh, fc="#222", ec="none"))
            for x, c in zip(xs, cols_lbl):
                pg.text(a, x + 0.006, h_box - hh / 2, c, color="white", fontsize=5.8, va="center", weight="bold")
            y = h_box - hh
            alt = 0
            for r in chunk:
                y -= rh
                if str(r[0]).startswith("§ "):
                    a.add_patch(Rectangle((0, y), 1, rh, fc="#efe6cc", ec="none"))
                    a.plot([0, 1], [y, y], color=lib.GOLD, lw=0.7, solid_capstyle="butt")
                    pg.text(a, 0.006, y + rh / 2, str(r[0])[2:], fontsize=5.5, weight="bold", va="center")
                    alt = 0
                    continue
                if alt % 2 == 0:
                    a.add_patch(Rectangle((0, y), 1, rh, fc=lib.ALT, ec="none"))
                alt += 1
                a.plot([0, 1], [y, y], color="#c6c6c0", lw=0.35, solid_capstyle="butt")
                for idx_c, (x, w_, c) in enumerate(zip(xs, widths, r[:4])):
                    txt = str(c)
                    maxc = max(8, int(w_ * 0.45 * lib.W / (5.1 * 0.0082)))
                    if len(txt) > maxc:
                        txt = txt[:maxc - 1] + "…"
                    pg.text(a, x + 0.006, y + rh / 2, txt, fontsize=5.1, weight="bold" if idx_c == 0 else "normal", va="center")
                if r[4] and r[4] in M.PIECES:
                    lib.CTX["elem"][r[4]] = n + pi
        if pi == 0:
            for k_ct in ("CT1", "CT2", "CT3"):
                lib.CTX["elem"][k_ct] = n
        if has_note:
            lib.CTX["elem"]["FRIGO"] = n + pi
            pg.note("INFO", f"Lot finitions sous évier : {', '.join(M.LOT_FINITIONS_CUISINE)} (6 pièces d'habillage, phase 12). BFr1/BFr2 (2× sapin 18×18×120 sur marge B:2.2) hors {len(M.PIECES)} boîtes. Caisses CT1–CT3 (15 pcs) résumées sur 1 ligne (détail B:4.4 p.2).")
        pages.append(pg)
    return pages

@chap("A:4.3", "Évier et robinet")
def evier_page(n):
    """A:4.3 : évier et robinet : dessus et coupe au droit du robinet"""
    lib.CTX["elem"]["EVIER"] = n
    lib.CTX["elem"]["ROBINET"] = n
    from matplotlib.patches import Circle
    E = M.EVIER; R = E["robinet"]; kx0, kx1, ky0, ky1 = E["contour"]; cx0, cx1, cy0, cy1 = E["decoupe"]
    ey0, ey1 = E["egouttoir_y"]
    pg = Page("Évier et robinet : position, découpe et fixation tranche PT", "A:4.3", n, sub="Évier inox 0,6 mm posé sur le plan : découpe bac, paillasse à plat au silicone, 4 languettes tranche PT (B:2.5)")
    # ---- dessus
    a = pg.fig.add_axes((0.04, 0.13, 0.40, 0.75)); a.set_aspect("equal", adjustable="box")
    def rect(b, **k): a.add_patch(Rectangle((b[0], -b[3]), b[1] - b[0], b[3] - b[2], **k))
    rect(M.PIECES["PT"].box, fc="#8d9096", ec="#222", lw=0.6, zorder=2)
    for k in ("L7", "Tv4", "FRIGO"):
        rect(M.PIECES[k].box, fc="none", ec="#000", lw=0.7, ls=(0, (3, 2)), zorder=6)
    a.add_patch(Rectangle((kx0, -ky1), kx1 - kx0, ky1 - ky0, fc="#e6e6e6", ec="#000", lw=0.9, zorder=4))
    a.add_patch(Rectangle((cx0, -cy1), cx1 - cx0, cy1 - cy0, fc="white", ec="#000", lw=1.3, zorder=5))
    a.add_patch(Circle((R["x"], -R["y"]), R["socle_max"] / 2, fc="white", ec="#000", lw=0.9, zorder=6))
    a.add_patch(Circle((R["x"], -R["y"]), R["percage"] / 2, fc="#bbb", ec="#000", lw=0.6, hatch="////", zorder=7))
    pg.text(a, (cx0 + cx1) / 2, -(cy0 + cy1) / 2, "bac : découpe traversante\n(4× 3,5×16 tranche PT)", ha="center", va="center", fontsize=6.1, zorder=8)
    pg.text(a, (cx0 + cx1) / 2, -(ey0 + ey1) / 2, "paillasse : à plat sur le plan\nsilicone continu (sans rainure U)", ha="center", va="center", fontsize=6.0, zorder=8, bbox=dict(fc="#e6e6e6", ec="none", pad=1))
    xs = [0, 45, 75, kx0, cx0, cx1, kx1, M.PIECES["Tv4"].box[0], 600]
    segs = [(0, R["x"], -ky1), (kx1, 600, -ky1), (cx0, cx1, -ky1), (kx0, kx1, -ky1), (0, 600, -ky1)]
    for i, sg in enumerate(sorted(segs, key=lambda q: q[1] - q[0])): lib.cotes(pg, a, [sg], 100 - 24 * i, 1, minlen=10, fs=5.4)
    fr = M.PIECES["FRIGO"].box
    lib.cotes(pg, a, [(-M.PIECES["PT"].box[2], -ky0, 600), (-cy1, -cy0, 600), (-ky1, -ky0, 600), (-ey1, -ey0, 600), (-cy1, -fr[2], 600)], 625, 24, horiz=False, minlen=10, maxrows=5, fs=5.4)
    lib.positions(a, xs, [-ky1, -fr[2], -cy0, -cy1, -ky0, -M.PIECES["PT"].box[2], -R["y"]], fy=FMT_Y, tol=30, tolx=30, rot=90)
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
    # Axe bonde/vidage indicatif au centre du bac
    bx_m = (cx0 + cx1) / 2
    b.plot([bx_m, bx_m], [540, z0], color="#246680", lw=0.7, ls="-.", zorder=4)
    pg.label(b, "axe bonde /\nsiphon déporté", (bx_m, 640), (45, 675), fs=4.7)
    pg.label(b, "L7 (45)", (22, 859.5), (140, 815), fs=5.5)
    pg.label(b, "Tv4 (27×45)", (571.5, 859.5), (470, 815), fs=5.5)
    pg.label(b, "ouvrant de Fen-C à 50°", (330, zf + 0.84 * 330), (470, 1540), fs=6.2)
    pg.label(b, "limite du robinet : h ≤ 302 + 0,84·x", (250, 900 + 302 + 0.84 * 250), (470, 1400), fs=6.2)
    pg.label(b, "robinet (enveloppe 300, bec non dessiné)", (R["x"], 1100), (330, 1190), fs=6.2)
    pg.label(b, "bac : dessous ≈ Z 650", ((cx0 + cx1) / 2, z0 + 40), (365, 760), fs=5.9)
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
    lib.legend(pg, (0.80, 0.34, 0.19, 0.54), ent, "A:4.3", n, note="sans rainure U : 4 languettes 20×2 tranche PT (3,5×16)", xn=0.34)
    pg.note("INFO", f"Évier inox 0,6 mm à 40mm cloison SDB et chant avant (appuis sous Tv4 : AP1–AP3). Fen-C ép. {M.FENETRES_OUVRANT_EP['Fen-C']}mm OK. 4 languettes 20×2 dans tranche PT (4× 3,5×16) + silicone (C:1.9 p.2).")
    return [pg]

@chap("A:4.2", "Cadre autoportant cuisine", late=True)
def cadre_cuisine_page(n):
    """A:4.2 : cadre autoportant cuisine isolé — vue EST + perspective NE (PT, FRIGO et EVIER en repère)"""
    pg = Page("Cadre et meuble évier affleurant X 600", "A:4.2", n, sub="Cadre sapin 27×45 reculé 15mm + façade affleurante PEv/BTv/FAP2, JEv, FTk (15 cm), PlEv et Plth")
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
    for y0_b, y1_b in ((-330, -210), (120, 240)):
        a.add_patch(Rectangle((-y1_b, 0), y1_b - y0_b, 18, fc="#7b1fa2", ec="#3b0764", lw=0.5, alpha=0.85, zorder=3.2))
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
    for k, pt_ in (("BTv", (50, 860)), ("FAP2", (-275, 440)), ("PlEv", (636, 61)), ("Plth", (636, 35)), ("FTk", (636, 330)), ("BFr1/BFr2", (270, 9))):
        items_e.append((k, pt_))
    E = M.EVIER; R_ev = E["robinet"]; ev_pt = (-(E["contour"][2] + E["contour"][3]) / 2, 906)
    items_e.append(("ROBINET", (-R_ev["y"], 900 + R_ev["hauteur"] - 40)))
    if not lib.inline_label(pg, a, "PEv", 636, 475, fs=5.8, fc="white", pad=0.45):
        items_e.append(("PEv", (636, 475)))
    if not lib.inline_label(pg, a, "EVIER", 661, 766, fs=5.5, fc=None):
        items_e.append(("EVIER", ev_pt))
    lib.side_labels(pg, a, items_e, xl=-460, xr=1080, mid=250, fs=5.1)
    pg.text(a, 0.5, 1.02, "vue EST (cadre reculé 15mm, façades affleurantes en bleu)", transform=a.transAxes, ha="center", fontsize=6.6, weight="bold")
    pg.triad(a, None, [(-1, 0, "Y"), (0, 1, "Z")], 0, cote="gauche")
    # ---- droite : perspective NE du cadre + meuble évier (PEv en contour semi-transparent pour voir FTk/PlEv/JEv)
    b_ax = pg.fig.add_axes((0.475, 0.16, 0.30, 0.70)); b_ax.set_aspect("equal", adjustable="box"); b_ax.axis("off")
    iso.draw_iso(pg, b_ax, "NE", keys=cadre + ["JEv", "FTk", "PlEv", "Plth", "BTv", "FAP2"], color_mode="bois", ossature=True, fenetres=False, mezzanine=False, ylim=(-960, 360), zmax=1260, evier=True)
    for y0_b, y1_b in ((-330, -210), (120, 240)):
        iso.solid(b_ax, "NE", [(520, y0_b), (538, y0_b), (538, y1_b), (520, y1_b)], 0, 18, "#7b1fa2", ec="#3b0764", lw=0.5, z=2.3, alpha=0.85)
    pv = M.PIECES["PEv"].box
    iso.solid(b_ax, "NE", [(pv[0], pv[2]), (pv[1], pv[2]), (pv[1], pv[3]), (pv[0], pv[3])], pv[4], pv[5], "#d8d0c0", ec="#1f4fd8", lw=0.65, z=3.1, alpha=0.22)
    pt = M.PIECES["PT"].box
    b_ax.add_patch(Polygon([iso.proj("NE", x, y, pt[5]) for x, y in ((0, -920), (600, -920), (600, 300), (450, 300), (450, 250), (0, 250))],
                           fc="#d9e0e8", ec="#333", lw=0.7, ls="--", alpha=0.22, zorder=3.4))
    iso.solid(b_ax, "NE", [(fr[0], fr[2]), (fr[1], fr[2]), (fr[1], fr[3]), (fr[0], fr[3])], 0, fr[5], "#d8d8d8", ec="#555", lw=0.45, z=1.8, alpha=0.35)
    iso.triad_iso(pg, b_ax, "NE")
    iso.label_ids(pg, b_ax, "NE", cadre + ["BTv", "FAP2", "JEv", "FTk", "PlEv", "FRIGO"], fs=5.2)
    auto_label(pg, b_ax, "EVIER", iso.proj("NE", (E["decoupe"][0] + E["decoupe"][1]) / 2, (E["decoupe"][2] + E["decoupe"][3]) / 2, 912), fs=5.4)
    auto_label(pg, b_ax, "ROBINET", iso.proj("NE", R_ev["x"], R_ev["y"], 1080), fs=5.0, offs=[(-1.3, 0.9), (0.8, 1.3)])
    pg.text(b_ax, 0.5, 1.02, "perspective NE (PEv translucide : intérieur visible)", transform=b_ax.transAxes, ha="center", fontsize=6.6, weight="bold")
    # ---- légende à droite
    ent = [(k, M.PIECES[k].desc) for k in cadre + habillage] + [("BFr1/BFr2", nom_oss("BFr1/BFr2")), ("FRIGO", "Frigo 595×545×818 (jeu 19mm)"), ("EVIER", "Évier 757×450 (bac Z 650–882)"), ("ROBINET", nom_oss("ROBINET"))]
    lib.legend(pg, (0.785, 0.17, 0.205, 0.71), ent, "A:4.2", n, note="affleurant X 600 ; violet : BFr1/BFr2", xn=0.28)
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
    E = M.EVIER; R_ev = E["robinet"]
    items.append(("EVIER", ((E["decoupe"][0] + E["decoupe"][1]) / 2, -(E["decoupe"][2] + E["decoupe"][3]) / 2)))
    items += [("ROBINET", (R_ev["x"], -R_ev["y"])), ("BFr1/BFr2", (529, 270))]
    Rd = lib.rects("DESSUS", ("PT", "PTa", "L7", "Tv4", "Tv6"))
    lib.cotes(pg, a, [(r[0], r[1], r[2]) for r in Rd.values()], -340, -45, minlen=40, maxrows=3, fs=5.3)
    lib.cotes(pg, a, [(max(r[2], -400), min(r[3], 1100), r[1]) for r in Rd.values()], 675, 45, horiz=False, minlen=48, maxrows=3, fs=5.3)
    lib.positions(a, [v for r in Rd.values() for v in r[:2]], [v for r in Rd.values() for v in r[2:]], fy=FMT_Y, tol=25, tolx=80, rot=0)
    lib.clip(a, (-100, 800), (-400, 1100), (230, 0))
    placed_d = set()
    for k, pos in (("EVIER", (335, 661)), ("FRIGO", (270, -100)), ("PT", (260, 40))):
        if lib.inline_label(pg, a, k, *pos, fs=5.7, fc=lib.PALE if k == "EVIER" else None, pad=0.6):
            placed_d.add(k)
    lib.side_labels(pg, a, [i for i in items if i[0] not in placed_d], xl=-160, fs=5.4)
    b = pg.fig.add_axes((0.365, 0.13, 0.385, 0.75)); b.set_aspect("equal", adjustable="box")
    lib.draw_vue(pg, b, "EST", pieces=set(M.PIECES) - {"CT1", "CT2", "CT3"}, evier=True)
    ticks(b, list(range(-400, 1001, 200)), list(range(0, 1501, 250)), "Y (mm)", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    pg.text(b, 0.5, 1.02, "vue EST (salon à gauche, mezzanine à droite)", transform=b.transAxes, ha="center", fontsize=7.5, weight="bold")
    items = []
    for k in ("PT", "L7", "Tv4", "Tv5", "Tv6", "BTv", "FAP2", "PEv", "Plth", "AP1", "AP2", "AP3", "AP4", "FRIGO", "CL2"):
        h0, h1, z0, z1 = lib.box_rect("EST", M.PIECES[k].box); h0, h1 = max(h0, -400), min(h1, 1000); p = lib.visible("EST", k)
        if p is None: pointilles(b, k, (h0, h1, z0, z1))
        items.append((k, ((h0 + h1) / 2, (z0 + z1) / 2) if p is None or not -400 < p[0] < 1000 else p)); seen.append(k)
    items += [("EVIER", (-(E["contour"][2] + E["contour"][3]) / 2, 906)), ("ROBINET", (-R_ev["y"], 900 + R_ev["hauteur"] - 40)), ("BFr1/BFr2", (270, 9))]
    Re = lib.rects("EST", ("PT", "L7", "Tv4", "FRIGO", "CL2"))
    lib.cotes(pg, b, [(max(Re[k][0], -400), min(Re[k][1], 1000), 900) for k in ("PT", "L7", "Tv4", "FRIGO")], 1250, 45, minlen=40, maxrows=3, fs=5.4)
    lib.cotes(pg, b, [(Re["FRIGO"][2], Re["FRIGO"][3], Re["FRIGO"][1])], 275, 0, horiz=False, minlen=40, fs=5.4)
    lib.cotes(pg, b, [(Re["CL2"][2], Re["CL2"][3], Re["CL2"][0])], -335, -45, horiz=False, minlen=40, fs=5.4)
    lib.positions(b, [v for r in Re.values() for v in (max(r[0], -400), min(r[1], 1000))], [0] + [v for r in Re.values() for v in r[2:]], tol=45, tolx=85, fx=lambda v: f"{-v:g}", rot=0)
    lib.clip(b, (-400, 1000), (-60, 1500), (0, 320))
    placed_e = set()
    for k, pos in (("FRIGO", (80, 420)), ("PEv", (636, 475)), ("Plth", (636, 35)), ("BTv", (50, 859.5)), ("EVIER", (680, 766))):
        if lib.inline_label(pg, b, k, *pos, fs=5.2 if k == "BTv" else 5.7, fc="white" if k == "BTv" else None, pad=0.25):
            placed_e.add(k)
    # Flèche explicite sur FAP2 (évite tout texte orphelin)
    if auto_label(pg, b, "FAP2", (-275, 580), unit=80, fs=5.0, offs=[(-1.2, 0.2), (-0.8, 1.0)]):
        placed_e.add("FAP2")
    lib.side_labels(pg, b, [i for i in items if i[0] not in placed_e], xr=1070, fs=5.3)
    ent = [(k, M.PIECES[k].desc) for k in M.PIECES if k in seen] + [("BFr1/BFr2", nom_oss("BFr1/BFr2")), ("EVIER", "Évier 757×450 (bac + robinet)"), ("ROBINET", nom_oss("ROBINET"))]
    lib.legend(pg, (0.765, 0.18, 0.22, 0.70), ent, "A:4.1", n, note="tirets : cachée ; bleu pâle : évier/robinet ; violet : BFr1/BFr2")
    pg.triad(a, None, [(1, 0, "X"), (0, 1, "−Y")], 0, cote="gauche")
    pg.triad(b, None, [(-1, 0, "Y"), (0, 1, "Z")], 0)
    # Butées sol frigo BFr1/BFr2 (violet) sur les deux vues
    for y0_b, y1_b in ((-330, -210), (120, 240)):
        a.add_patch(Rectangle((520, -y1_b), 18, y1_b - y0_b, fc="#7b1fa2", ec="#3b0764", lw=0.5, alpha=0.85, zorder=6.4))
        b.add_patch(Rectangle((-y1_b, 0), y1_b - y0_b, 18, fc="#7b1fa2", ec="#3b0764", lw=0.5, alpha=0.85, zorder=6.4))
    # Baguette chêne 12×15 mm arrondie (P5) à l'arête M4–PTa (X 450–600, Y 288–300, Z 900–915)
    a.add_patch(Rectangle((450, -300), 150, 12, fc="#b8864b", ec="#3d270c", lw=0.6, zorder=6.5))
    b.add_patch(Rectangle((-300, 900), 12, 15, fc="#b8864b", ec="#3d270c", lw=0.6, zorder=6.5))
    pg.ast("A:4.1"); pg.note("ATTENTION", "Jeu frigo : 64mm sous PT, 19mm sous Tv4 (masqué par BTv). Baguette chêne 12×15 mm arrondie (P5) à Y 300 / X 450–600 / Z 900 (hors W1/W2). BFr1/BFr2 au sol (C:1.8). Façade affleurante X 600 (A:4.2–A:4.3).")
    return [pg]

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
    plev = M.PIECES["PlEv"].box    # (150, 585, -893, -382, 55, 66.3)
    plth = M.PIECES["Plth"].box    # (585, 590, -918, -354, 0, 70)
    tv4 = M.PIECES["Tv4"].box      # (558, 585, -920, 300, 837, 882)
    pt = M.PIECES["PT"].box        # (0, 600, -920, 250, 882, 900)
    fr = M.PIECES["FRIGO"].box     # (55, 600, -345, 250, 0, 818)
    E = M.EVIER; bz0, bz1 = E["bac_z"]; cx0, cx1, cy0, cy1 = E["decoupe"]

    # Enveloppe maxi poubelle coulissante (modèle commercial ≤ L 450 × P 425 × H 470 mm)
    # Posée sur PlEv (Z 66,3), centrée côté SDB avec marge charnière côté JEv (Y −382)
    pb_x0, pb_x1 = 155, 580        # P = 425 mm (sur 435 mm utiles PlEv)
    pb_y0, pb_y1 = -872, -422      # L = 450 mm (marge 40 mm côté charnières Y −382, 21 mm côté AP3)
    pb_z0, pb_z1 = 66.3, 536.3     # H = 470 mm (jeu 113,7 mm sous le bac évier Z 650)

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
    auto_label(pg, a2, "Tv4", (571.5, 859.5), unit=50, fs=4.5, offs=[(-1.0, -0.5), (-0.9, 0.7)])
    # Schéma discret du siphon déporté dans la zone technique 15 cm
    a2.plot([125, 82, 82, 50], [650, 620, 520, 520], color="#246680", lw=1.0, ls=":", zorder=3.2)
    pg.text(a2, 72, 340, "zone\nsiphon\ndéporté\n15 cm", fontsize=4.0, ha="center", va="center", color="#665", zorder=3)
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
    dim(pg, a3, (609, 350), (609, 354), 0, "4", fs=4.2, horiz=False)
    pg.text(a3, 563, 347.5, "jeu 5 mm", fontsize=3.9, ha="center", va="center", color="#b01818", weight="bold", zorder=3.6)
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
        ("PlEv", "Plancher surélevé CP 12 (11,3), 435×511 (Z 55–66,3)"),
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
        ("Charnières", "2× invisibles Ø35 (recouv. 28 mm · vérif. stock ; sinon Salice 200 / Blum 71B3550)"),
        ("Cuvettes PEv", "Ø35, prof. 12–13 mm, K = 5 mm (axe à 22,5 mm), Z 190 & 760"),
        ("Embases", "En ligne verticale (32 mm) à X 548 (37 mm du nu), vis 4×25 dans AP1"),
        ("Poubelle", "Modèle ≤ L 450 (Y) × P 425 (X) × H 470 (Z), utile 511×435×583"),
        ("Fixation", "2 rails au fond : 4 vis M5/M6 + rondelles/écrous sous PlEv (CP 12 [11,3])"),
        ("Ta27/Ta28", "Supports PlEv (18×18, Z 37–55) + 2 cales sol ; jeu 5 mm (frigo 595 / niche 600)"),
        ("Accès siphon", "Retirer FTk (X 145–150, Z 0–650) avant intervention siphon déporté"),
    ]
    yy = 0.83
    for k_, v_ in specs:
        pg.text(bx, 0.035, yy, f"{k_} :", fontsize=4.65, weight="bold", va="top", color="#111")
        import textwrap
        w_ = "\n".join(textwrap.wrap(v_, 36))
        pg.text(bx, 0.33, yy, w_, fontsize=4.4, va="top", color="#333", linespacing=1.14)
        yy -= 0.112 if "\n" in w_ else 0.082
    pg.note("ATTENTION", "Point clé quincaillerie : JEv (5) + AP1 (27) = 32 mm, recouvr. 28 mm (vérif. stock en cours ; sinon Salice Série 200 / Blum 71B3550+175H3100 ~3–7 €/pce + opt. α entaille JEv 2 mm ou opt. β PEv 558).\nTester sur chute avant perçage Ø35 en 2.1 ; vis 4×25 dans AP1 à X 548 (jamais uniquement dans JEv CP 5).")
    return [pg]

# ------------------------------------------------------------------ Document D, chap. 1 : Suivi du meuble cuisine (1 page §9)
@chap("D:1.1", "Meuble cuisine : zones et points ouverts")
def c11d(n):
    pg = Page("Meuble cuisine : zones sous le plan et points ouverts", "D:1.1", n,
              sub="Synthèse 3 zones (façade affleurante X 600) + points ouverts à trancher ou acheter")
    # Haut : 3 zones sous le plan
    zones = [
        ["Escalier", "223 → 300mm", "Tv6 sur CL2 ; pied AP2 (X 540–585) masqué par fileur FAP2 (X 585–600) ; J8/J9, E3–E5, M4, PTa (A:4.2)", "Aucune"],
        ["Frigo", "−345 → 250mm", "Beldeko 121 L (BUT/CDiscount 380 €, 32 kg, 595×545×818), jeu 64 PT / 19 Tv4, BTv X 585–600, grille >200 cm², butées BFr1/2", "Fen-C dès Y −195"],
        ["Meuble / évier", "−920 → −350mm", "Porte PEv affleurante (X 585–600, charnières Ø35) ; FTk à 15 cm (Z 0–650) ; PlEv Z 55–67 ; Plth ; poubelle coulissante", "Fen-C (appui Z 1222)"],
    ]
    a1 = pg.fig.add_axes((0.04, 0.59, 0.92, 0.30)); a1.set_xlim(0, 1); a1.set_ylim(0, 1); a1.axis("off")
    pg.sec(a1, 0, 0.94, "Trois zones sous le plan de travail (CP Twin Okoumé 18mm, dessus Z 900mm)", fs=8.2)
    cols1 = ["Zone", "Plage Y", "Aménagement sous le plan", "Fenêtre au-dessus"]
    w1 = [0.13, 0.14, 0.54, 0.19]; xs1 = [sum(w1[:i]) for i in range(len(w1))]
    hh1, rh1 = 0.13, 0.22
    a1.add_patch(Rectangle((0, 0.80 - hh1), 1, hh1, fc="#222", ec="none"))
    for x, c in zip(xs1, cols1): pg.text(a1, x + 0.006, 0.80 - hh1 / 2, c, color="white", fontsize=6.8, va="center", weight="bold")
    for i, r in enumerate(zones):
        y = 0.80 - hh1 - rh1 * (i + 1)
        if i % 2 == 0: a1.add_patch(Rectangle((0, y), 1, rh1, fc=lib.ALT, ec="none"))
        a1.plot([0, 1], [y, y], color="#b9b9b4", lw=0.4, solid_capstyle="butt")
        cw1 = [int(w * 0.92 * lib.W / (6.3 * 0.0088)) for w in w1]
        for x, c, kw in zip(xs1, r, cw1):
            pg.text(a1, x + 0.006, y + rh1 - 0.03, "\n".join(lib.textwrap.wrap(c, max(6, kw))), fontsize=6.3, va="top")

    # Bas : points ouverts à trancher / acheter
    ouverts = [
        ["MC2 / L7 (V21)", "RÉGLÉ (opt. a)", "2× 5×80 dans MC1 (+ Tescon) + pied AP4 sous L7 (0 vis MC2, 0 trappe SDB) ; pos. X/Y sur MC1 avant 4.1"],
        ["Parements muraux (KC6)", "RÉGLÉ (5 / 16)", "Crédence 5 mm (Z 900→~1479, sous Fen-C & à gauche, hors L7) + lambris 16 mm APRÈS escalier AUTOUR (0 derrière escalier/frigo/L7 ; Fen-C/S OK)"],
        ["Charnières Ø35 (×2)", "POINT D'ARRÊT", "Vérif. stock en cours (sinon Salice Série 200 / Blum 71B3550 + opt. α/β) : tester AVANT 2.1 ; jeu haut 3–4 mm"],
        ["Robinet (Ø35 / H max)", "À acheter", "Évier inox 0,6 déjà acheté (4 languettes tranche PT 3,5×16, 0 rainure U) ; robinet h ≤ 302+0,84·x (Fen-C 50°)"],
        ["Poubelle + siphon", "À acheter", "Poubelle ≤ 450×425×470mm + siphon déporté + bonde (115mm libres au-dessus poubelle, A:4.5)"],
        ["Finition plan (V22)", "RÉGLÉ (opt. A)", "Resoltech 1010+1014 (1 kg, ~62–64 €) + Blanchon Révélation-2K (1 L, ~42–50 €, A+ alim.) — total ~104–114 €"],
        ["Garde-corps (V15)", "POINT D'ARRÊT", "Relevé chevrons, coupe/section lisse haute, réf. pitons, tension/arrêt corde ; volée 1 & est ouverts à trancher"],
        ["Mode route (13.2)", "RÉGLÉ (lot C:1.9)", "Conception bouclée : 5 push-locks + BFr1/BFr2 + E3–E5 vidées (opt. c) ; contrôle obligatoire avant roulage"],
        ["Après fabrication", "Mémo D:1.1 (2/2)", "Finition PT (opt. A), crédence 5, lambris 16, 2 capots U CP 12 (V5 RÉGLÉ), robinet, mode route, détecteur"],
    ]
    a2 = pg.fig.add_axes((0.04, 0.115, 0.92, 0.45)); a2.set_xlim(0, 1); a2.set_ylim(0, 1); a2.axis("off")
    pg.sec(a2, 0, 0.95, "Points d'arrêt et ouverts à trancher / acheter (meuble évier X 600 en A:4.2–A:4.5)", fs=8.2)
    cols2 = ["Point ouvert", "Action", "Détail / critère de validation"]
    w2 = [0.20, 0.14, 0.66]; xs2 = [sum(w2[:i]) for i in range(len(w2))]
    hh2 = 0.085; rh2 = (0.86 - hh2) / len(ouverts)
    a2.add_patch(Rectangle((0, 0.86 - hh2), 1, hh2, fc="#222", ec="none"))
    for x, c in zip(xs2, cols2): pg.text(a2, x + 0.006, 0.86 - hh2 / 2, c, color="white", fontsize=6.8, va="center", weight="bold")
    for i, r in enumerate(ouverts):
        y = 0.86 - hh2 - rh2 * (i + 1)
        if i % 2 == 0: a2.add_patch(Rectangle((0, y), 1, rh2, fc=lib.ALT, ec="none"))
        a2.plot([0, 1], [y, y], color="#b9b9b4", lw=0.4, solid_capstyle="butt")
        for idx_c, (x, c) in enumerate(zip(xs2, r)):
            pg.text(a2, x + 0.006, y + rh2 / 2, c, fontsize=6.0, weight="bold" if idx_c == 0 else "normal", va="center")
    pg.ast("D:1.1")
    pg.note("ATTENTION", "6 points d'arrêt : ☐ Charnières/évier/frigo/coulisses en main  ☐ Montage à blanc validé sans colle  ☐ S1 + 24h avant charge\n☐ Ancrage haut validé avant corde  ☐ Protection provisoire dès montée  ☐ Pas de roulage sans verrouillages, BFr1/BFr2 et E3–E5 vidées.")

    # Page 2 : Mémo décisions & tâches après fabrication
    pg2 = Page("Mémo après fabrication : finitions, équipements et rappels", "D:1.1 (2/2)", n + 1,
               sub="Récapitulatif unique de tout ce qui reste à choisir, acheter, poser ou vérifier une fois la structure montée")
    memo = [
        ["☐ Finition PT (V22)", "RÉGLÉE (Option A)", "Resoltech 1010 + 1014 (kit 1 kg, ~62–64 €) + Blanchon Révélation-2K (kit 1 L, ~42–50 €, A+ alim.). Imprégner à cœur découpe bac, perçage robinet et chants sensibles."],
        ["☐ Crédence 5 mm (KC6)", "RÉGLÉE (après PT)", "Posée sur ossature AU-DESSUS de PT (Z 900→~1479) sous Fen-C et à gauche, affleurante J10/J10b, découpée autour FM2 (hors L7 ; silicone continu mur/PT/Fen-C)."],
        ["☐ Lambris peuplier 16 mm", "APRÈS pose escalier", "Uniquement AUTOUR de l'escalier (0 derrière escalier, frigo ni L7 ; Fen-C/S vérifiés OK). À prévoir : profilé sur ressaut 11 mm à mi-hauteur Fen-C (Z ≈ 1479), chant propre le long de J10/J10h (5 mm) et léger décaissé 2 mm au dos sur EQ1–EQ4 (Y 850–870)."],
        ["☐ Installation robinet", "À acheter & poser", "Évier inox 0,6 déjà en main (4× 3,5×16 tranche PT, 0 rainure U). Percer Ø35 à X 75, Y −661,5 ; choisir modèle h ≤ 302 + 0,84·x (≤ 365 mm à X 75, Fen-C 50°)."],
        ["☐ Mode route (13.2)", "Conception RÉGLÉE", "Avant tout roulage : poser 5 push-locks à acheter (T1–T3, PP, PEv), vérifier serrage BFr1/BFr2 (18×18×120, 4× 4×40), VIDER E3, E4 et E5 (opt. c), pesée réelle par roue."],
        ["☐ Détecteur de fumée", "À acheter & poser", "À installer près de la mezzanine (hors structure escalier, B:2.3)."],
        ["☐ Éclairage & VMC", "DÉJÀ EN PLACE", "Rien à créer. En 4.1, vérifier uniquement que les passages et gaines existants ne sont pas écrasés ni obturés derrière les caissons fermés (CL2/J6)."],
        ["☐ Prise frigo", "DÉJÀ EN PLACE", "Rien à créer. À l'étape 12.4, vérifier uniquement que la prise reste accessible à tout moment (pas coincée derrière le frigo, notice Beldeko)."],
        ["☐ Accès entretien frigo", "Info / contrainte", "Permet de TIRER le frigo Beldeko (595 mm) hors de sa niche (600 mm) pour nettoyage ou panne : seulement 5 mm de jeu côté évier (AP1) et 0 mm côté escalier (CL2). Garder BFr1/BFr2 démontables et le jeu haut 19 mm sous Tv4."],
        ["☐ Capots platines (V5)", "RÉGLÉ (CP 12)", "Poser les 2 capots U amovibles sur chutes CP 12 (65×200×15,3 mm, Z 1800–2000, joues en L, R 3 mm) + barre arrière 65×30 (Z 1840, 2× 3,5×20) : accès vis S1 5×30 libre en 15 s."],
        ["☐ Entretien périodique", "Après 100 km / annuel", "100 km : resserrage général (incl. BFr1/BFr2) et contrôle équilibre. Régulier : tension corde GC, joint silicone évier, vitrificateur antidérapant R10 sur les nez."],
    ]
    am = pg2.fig.add_axes((0.04, 0.145, 0.92, 0.73)); am.set_xlim(0, 1); am.set_ylim(0, 1); am.axis("off")
    pg2.sec(am, 0, 0.96, "Checklist « après fabrication » (à garder sous la main en fin de chantier)", fs=8.3)
    cm = ["Point", "Statut", "Détail pratique / règle à retenir"]
    wm = [0.22, 0.17, 0.61]; xm = [sum(wm[:i]) for i in range(len(wm))]
    hhm = 0.064; rhm = (0.89 - hhm) / len(memo)
    am.add_patch(Rectangle((0, 0.89 - hhm), 1, hhm, fc="#222", ec="none"))
    for x, c in zip(xm, cm):
        pg2.text(am, x + 0.006, 0.89 - hhm / 2, c, color="white", fontsize=6.8, va="center", weight="bold")
    cwm = [int(w * 0.92 * lib.W / (5.6 * 0.0092)) for w in wm]
    for i, r in enumerate(memo):
        y = 0.89 - hhm - rhm * (i + 1)
        if i % 2 == 0:
            am.add_patch(Rectangle((0, y), 1, rhm, fc=lib.ALT, ec="none"))
        am.plot([0, 1], [y, y], color="#b9b9b4", lw=0.4, solid_capstyle="butt")
        for idx_c, (x, c, kw) in enumerate(zip(xm, r, cwm)):
            wrapped = "\n".join(lib.textwrap.wrap(c, max(8, kw)))
            pg2.text(am, x + 0.006, y + rhm / 2, wrapped, fontsize=5.6, weight="bold" if idx_c == 0 else "normal", va="center", linespacing=1.15)
    pg2.note("INFO", "Les points de structure/découpe (escalier, cuisine, V21 opt. a, parements KC6/lambris 16, lot mode route C:1.9, évier sans rainure U) sont arrêtés ; cette page regroupe la suite après montage.")
    return [pg, pg2]

# ------------------------------------------------------------------ chapitre 5 : débit et calepinage
KERF = 4
FORMATS = {"CP Twin Okoumé CTBX 18": (2440, 1220)}; DEFAULT_FMT = (2500, 1220)
STOCK_SHEETS = {
    "CP marine 5": [
        ("Plaque 1823×580", (1823, 580)),
        ("Plaque 2504×458 A", (2504, 458)),
        ("Plaque 2504×458 B", (2504, 458)),
        ("Chute 590×550", (590, 550)),
    ],
    "CP 12 (11,3)": [
        ("Stock 1800×656", (1800, 656)),
        ("Stock 2200×562", (2200, 562)),
        ("Stock 1470×1100", (1470, 1100)),
        ("Stock 2200×1040", (2200, 1040)),
        ("Stock 2200×1220 A", (2200, 1220)),
        ("Stock 2200×1220 B", (2200, 1220)),
        ("Stock 2200×1220 C", (2200, 1220)),
        ("Stock 1220×100", (1220, 100)),
    ],
}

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

def pack_stock(pieces, sheets):
    """Calepinage MaxRects avec rotation 90° sur une liste exacte de panneaux en stock."""
    remaining = list(pieces)
    panels = []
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
        lambda rx, ry, rw, rh, Lc, Wc: (rw * rh - Lc * Wc, min(rw - Lc, rh - Wc), ry, rx),
    )
    for sname, (Lp, Wp) in sheets:
        if not remaining:
            break
        best_sheet = None
        for key in keys:
            for heur in heurs:
                free = [(0, 0, Lp, Wp)]
                placed = []
                leftover = []
                for k, L, W in sorted(remaining, key=key):
                    best = None
                    for rx, ry, rw, rh in free:
                        for Lc, Wc in ([(L, W), (W, L)] if L != W else [(L, W)]):
                            if Lc <= rw and Wc <= rh:
                                sc = heur(rx, ry, rw, rh, Lc, Wc)
                                if best is None or sc < best[0]:
                                    best = (sc, (k, rx, ry, Lc, Wc))
                    if best is None:
                        leftover.append((k, L, W))
                        continue
                    _, (k, px, py, Lc, Wc) = best
                    placed.append((k, px, py, Lc, Wc))
                    ix, iy, iw, ih = px, py, Lc + KERF, Wc + KERF
                    nf = []
                    for rx, ry, rw, rh in free:
                        if ix >= rx + rw or ix + iw <= rx or iy >= ry + rh or iy + ih <= ry:
                            nf.append((rx, ry, rw, rh))
                        else:
                            if ix > rx: nf.append((rx, ry, ix - rx, rh))
                            if ix + iw < rx + rw: nf.append((ix + iw, ry, rx + rw - (ix + iw), rh))
                            if iy > ry: nf.append((rx, ry, rw, iy - ry))
                            if iy + ih < ry + rh: nf.append((rx, iy + ih, rw, ry + rh - (iy + ih)))
                    free = [a for i, a in enumerate(nf) if not any(i != j and b[0] <= a[0] and b[1] <= a[1] and b[0] + b[2] >= a[0] + a[2] and b[1] + b[3] >= a[1] + a[3] for j, b in enumerate(nf))]
                used_area = sum(Lc * Wc for _, _, _, Lc, Wc in placed)
                score = (len(placed), used_area)
                if best_sheet is None or score > best_sheet[0]:
                    best_sheet = (score, placed, leftover)
        if best_sheet and best_sheet[1]:
            placed = best_sheet[1]
            my = max(y + W for _, _, y, _, W in placed)
            panels.append({"rows": [], "items": placed, "y": my, "fmt": (Lp, Wp), "label": sname})
            remaining = best_sheet[2]
    return panels, [k for k, _, _ in remaining]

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
            pn = {"rows": [], "items": [], "y": 0, "fmt": fmt}; row = {"y": 0, "h": Wc, "x": Lc + KERF}; pn["rows"].append(row); pn["y"] = Wc + KERF
            pn["items"].append((k, 0, 0, Lc, Wc)); panels.append(pn)
    # Optimisation : si maxrects compacte en moins de panneaux, on le retient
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
            return [{"rows": [], "items": best_pack[1], "y": best_pack[2], "fmt": fmt}], []
    return panels, big

def _pack_cp15(items):
    """Placement manuel optimisé CP peuplier 15 dans les 2 panneaux Articonnex (2440×1220 + 1530×590) :
    T3 logée dans l'encoche haute libre de J5+J6 (Z 1104–1779, Y 562,5–835)."""
    by_k = {k: (L, W) for k, L, W in items}
    s1 = [("J6", 0, 0, 1752, 772),
          ("T3", 1082, 504, 384.7, 185),
          ("CL2", 0, 776, 1527, 435),
          ("PEv", 1756, 0, 564, 810)]
    s2 = [("PP", 0, 0, 1071, 418),
          ("T1", 1075, 0, 384.7, 215),
          ("T2", 1075, 219, 384.7, 215),
          ("FAP2", 0, 422, 882, 50),
          ("BTv", 0, 476, 600, 45)]
    placed = {k for k, *_ in s1 + s2}
    big = [k for k in by_k if k not in placed]
    return [{"rows": [], "items": s1, "y": 1211, "fmt": (2440, 1220), "label": "Articonnex 6020"},
            {"rows": [], "items": s2, "y": 521, "fmt": (1530, 590), "label": "Articonnex 10991"}], big

def tasseaux():
    """Regroupe toutes les pièces sapin dans les 4 sections achetées (27×45, 18×18, 27×70, 27×95 recoupé H 89 ; Ta23 standard 18×18)."""
    g = collections.defaultdict(list)
    for k, p in M.PIECES.items():
        if not p.mat.startswith("Sapin"): continue
        d = dims3(k)
        a_, b_ = sorted((round(d[1]), round(d[2])), reverse=True)
        sect = {(45, 27): "27×45", (70, 27): "27×70", (89, 27): "27×95→89", (18, 18): "18×18"}.get((a_, b_), f"{b_:g}×{a_:g}")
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
# ------------------------------------------------------------------ Document B, chap. 2 : Débit, achats et outillage (1 page §9)
@chap("B:2.1", "Débit et achats panneaux")
def c21b(n):
    rows = []
    for mat, items in panel_pieces().items():
        if mat == "CP Twin Okoumé CTBX 18":
            items_ext = list(items) + [("Plan rés.1", 760, 500), ("Plan rés.2", 1000, 450)]
            fmt = FORMATS[mat]; panels, big = shelf(items_ext, fmt)
            surf = sum(L * W for k, L, W in items_ext) / 1e6; tot = len(panels) * fmt[0] * fmt[1] / 1e6
            rows.append([mat, f"{fmt[0]}×{fmt[1]}mm", f"{len(items)} (+2 rés.)", f"{surf:.2f} m²", len(panels), f"{tot - surf:.2f} m² ({(tot - surf) / tot * 100:.0f} %)", ", ".join(big) or "—"])
            continue
        if mat == "CP peuplier 15":
            panels, big = _pack_cp15(items)
            surf = sum((ens.volume(k) / 15.0 if k == "J6" else L * W) for k, L, W in items) / 1e6
            tot = sum(pn["fmt"][0] * pn["fmt"][1] for pn in panels) / 1e6
            rows.append([mat, "244×122 + 153×59", str(len(items)), f"{surf:.2f} m²", "2 (inchangé)", f"{tot - surf:.2f} m² ({(tot - surf) / tot * 100:.0f} %)", ", ".join(big) or "—"])
            continue
        if mat in STOCK_SHEETS:
            sheets = STOCK_SHEETS[mat]
            panels, big = pack_stock(items, sheets)
            surf = sum((ens.volume(k) / 11.3 if k in ens.STEPPED else L * W) for k, L, W in items) / 1e6
            tot = sum(pn["fmt"][0] * pn["fmt"][1] for pn in panels) / 1e6
            rows.append([mat, f"{len(panels)}/{len(sheets)} stock", str(len(items)), f"{surf:.2f} m²", "0 (stock)", f"{tot - surf:.2f} m² ({(tot - surf) / tot * 100:.0f} %)" if tot else "—", ", ".join(big) or "—"])
            continue
        fmt = FORMATS.get(mat, DEFAULT_FMT); panels, big = shelf(items, fmt)
        surf = sum(L * W for k, L, W in items) / 1e6; tot = len(panels) * fmt[0] * fmt[1] / 1e6
        rows.append([mat, f"{fmt[0]}×{fmt[1]}mm", str(len(items)), f"{surf:.2f} m²", str(len(panels)), f"{tot - surf:.2f} m² ({(tot - surf) / tot * 100:.0f} %)" if tot else "—", ", ".join(big) or "—"])

    achat = [
        ["CP peuplier 15", "Articonnex 6020 + 10991", "244×122 + 153×59 (J5+J6 incl.)", "91,00 €", "17,6 kg ut.", "T3 dans encoche J5+J6 · marge 9mm CL2 (J14n CP 12)"],
        ["CP 12 (11,3)", "Stock perso Casto/LM (basique)", "4/8 stock (28 pcs, J12s+J14n)", "0,00 €", "17,6 kg ut.", "450 kg/m³ · NON marine : vernir PlEv"],
        ["CP Twin Okoumé 18", "Articonnex réf. 13058 WBP", "244×122 × 1 (chute 48 %)", "120,00 €", "6,5 kg ut.", "13 plis Marine cl. 3 · sceller chants"],
        ["CP bouleau 21", "Bricomarché Malvaux 25151132", "250×122 × 1 (chute 70 %)", "125,00 €", "12,8 kg ut.", "680 kg/m³ · marches M1–M8"],
        ["CP marine 5", "Stock perso Castorama (marine)", "3/4 stock (11 pcs ; 2504×458 B libre)", "0,00 €", "4,6 kg ut.", "Chute 590×550→FPb · 2504×458 B en réserve"],
        ["Total panneaux seuls", "Trio retenu + stock CP 5 & 12", "5 épaisseurs (stock CP 5 & 12)", "336,00 €", "59,1 / 69,3 kg*", "Panneaux seuls · *estim. densités théor. (+sapin/acier)"],
        ["Total global achats", "Panneaux 336 € + Beldeko 380 €", "716 € chiffrés + reste B:2.2–2.3", "Non chiffré", "Hors est.", "Frigo/évier B:2.3 · sapin/vis non chiffrés · peser 13.2"],
    ]

    pg = Page("Débit et liste d'achat panneaux (trait de scie 4mm, rotation 90°)", "B:2.1", n,
              sub="Synthèse débit + liste d'achat retenue Orléans + réemploi intégral stock CP marine 5 & CP 12 (11,3mm)")
    # Haut : tableau débit panneaux
    a1 = pg.fig.add_axes((0.04, 0.565, 0.92, 0.325)); a1.set_xlim(0, 1); a1.set_ylim(0, 1); a1.axis("off")
    pg.sec(a1, 0, 0.94, "Débit : panneaux (calepinage B:3.1)", fs=8.3)
    c1 = ["Panneau", "Format", "Pièces", "Surface", "À acheter", "Chute", "Trop grandes"]
    w1 = [0.22, 0.13, 0.10, 0.10, 0.10, 0.21, 0.14]; xs1 = [sum(w1[:i]) for i in range(len(w1))]
    hh1 = 0.115; rh1 = (0.81 - hh1) / len(rows)
    a1.add_patch(Rectangle((0, 0.81 - hh1), 1, hh1, fc="#222", ec="none"))
    for x, c in zip(xs1, c1): pg.text(a1, x + 0.005, 0.81 - hh1 / 2, c, color="white", fontsize=6.5, va="center", weight="bold")
    for i, r in enumerate(rows):
        y = 0.81 - hh1 - rh1 * (i + 1)
        if i % 2 == 0: a1.add_patch(Rectangle((0, y), 1, rh1, fc=lib.ALT, ec="none"))
        a1.plot([0, 1], [y, y], color="#b9b9b4", lw=0.4, solid_capstyle="butt")
        for x, c in zip(xs1, r): pg.text(a1, x + 0.005, y + rh1 / 2, str(c), fontsize=6.3, va="center")

    # Bas : liste d'achat retenue Orléans
    a2 = pg.fig.add_axes((0.04, 0.115, 0.92, 0.425)); a2.set_xlim(0, 1); a2.set_ylim(0, 1); a2.axis("off")
    pg.sec(a2, 0, 0.94, "Liste d'achat retenue (Orléans — trio économique + stock perso)", fs=8.3)
    c2 = ["Panneau", "Fournisseur & référence", "Format × Qté (chute)", "Coût TTC", "Poids utile", "Remarque / contrôle"]
    w2 = [0.155, 0.215, 0.195, 0.09, 0.095, 0.25]; xs2 = [sum(w2[:i]) for i in range(len(w2))]
    hh2 = 0.095; rh2 = (0.83 - hh2) / len(achat)
    a2.add_patch(Rectangle((0, 0.83 - hh2), 1, hh2, fc="#222", ec="none"))
    for x, c in zip(xs2, c2): pg.text(a2, x + 0.005, 0.83 - hh2 / 2, c, color="white", fontsize=6.5, va="center", weight="bold")
    for i, r in enumerate(achat):
        y = 0.83 - hh2 - rh2 * (i + 1)
        is_tot = (i >= len(achat) - 2)
        if is_tot:
            a2.add_patch(Rectangle((0, y), 1, rh2, fc="#efe6cc", ec="none"))
            a2.plot([0, 1], [y, y], color=lib.GOLD, lw=0.8, solid_capstyle="butt")
        else:
            if i % 2 == 0: a2.add_patch(Rectangle((0, y), 1, rh2, fc=lib.ALT, ec="none"))
            a2.plot([0, 1], [y, y], color="#b9b9b4", lw=0.4, solid_capstyle="butt")
        for x, c in zip(xs2, r):
            pg.text(a2, x + 0.005, y + rh2 / 2, c, fontsize=5.95, weight="bold" if is_tot else "normal", va="center")
    pg.note("ATTENTION", "336,00 € = panneaux seuls (+ 380,00 € Beldeko en B:2.3 = 716,00 € chiffrés ; sapin, acier, vis, finitions et équipements restants non chiffrés). *59,1 / 69,3 kg = estim. théor. : peser (0.1 & 13.2).\nStock en réserve : 1 plaque CP marine 5 (2504×458 B) et 4/8 plaques CP 12 [11,3] (NON marine : vernir/hydrofuger PlEv toutes faces + chants avant 12.1).")
    return [pg]

@chap("B:2.2", "Débit : tasseaux et acier")
def c22b(n):
    rows2 = []
    for sect, items in tasseaux().items():
        bars = ffd(items); tl = sum(l for k, l in items) / 1000
        nb_ach = len(bars) + (1 if sect in ("27×45", "18×18") else 0)
        lbl_b = f"{nb_ach} ({len(bars)} + 1 marge)" if nb_ach > len(bars) else str(nb_ach)
        rows2.append([f"Sapin {sect}", len(items), f"{tl:.2f} m", lbl_b, f"{nb_ach * 2.4 - tl:.2f} m"])
    rows2 += [["Platines acier 40×3 (PL1/PL2)", 2, "0,52 m (2× 260)", "1 barre de 600mm mini", "76 mm"],
              ["Cornière acier 40×40×3 (TQ1)", 1, "0,39 m X / 0,394 m réel", "1 barre > 400mm (ex. 500mm)", "≥ 106 mm"],
              ["Équerre acier 40×40×3 (EQ-L7)", 1, "0,042 m (X 2–44)", "chute TQ1 (≥ 106mm, 0 €)", "≥ 60 mm"]]
    return table_pages("B:2.2", "Débit : tasseaux et acier (barres sapin 2400mm, trait 4mm)", n, ["Section", "Pièces", "Longueur utile", "Barres (achat)", "Chute"], rows2, [.32, .08, .22, .22, .16], fs=6.9,
                       sub="4 sections sapin achetées (incl. Tp1a–Tp7b + marge +1 barre 27×45 et 18×18 ; calepinage B:3.2, cornière B:4.5)",
                       note=("CONSEIL", "Les +1 barres de marge 27×45 et 18×18 couvrent bouts 6–28mm ET les 2 butées frigo BFr1/BFr2 (2× 120mm en 18×18, C:1.9).\nFM1 (P8) : 27×95 recoupé H 89mm. EQ-L7 opt. A : 42 mm coupés dans chute TQ1 (4× 4×25 L7/Tv6 [Ø2,5 Y 197] + 2× 4×30 Ta26/CL2)."))

@chap("B:2.3", "Fournitures et quincaillerie")
def c23b(n):
    tot = collections.Counter()
    for r, v, q, e, c, nt in M.FIXATIONS + M.ASSEMBLAGES:
        if not v.startswith("colle "): tot[v] += q
    labels = {
        "équerre L 25×20×2": ("Équerre d'angle L 25×20×2 (hors vis)", "EQ1–EQ4 FM3/V3 (4) + AP1–AP3 sous Tv4 (3) — vis comptées en C:2.1"),
        "paumelle de surface": ("Paumelle de surface (PP)", "porte PP sur FM3 (Z 180/565/950 ; vis 4×16 côté PP 15mm, 4×25 côté FM3)"),
        "soudure": ("Cordons de soudure (atelier)", "assemblage PL1/PL2 sur cornière TQ1 (B:4.5)"),
    }
    rows_vis = [[f"Vis {v}", str(q), str((q * 11 + 9) // 10), "compte exact C:2.1 (+10 % arrondi au supérieur)"] for v, q in tot.items() if v not in labels]
    rows_lia = [[labels[v][0], str(q), str(q), labels[v][1]] for v, q in tot.items() if v in labels]
    rows3 = rows_vis + rows_lia + [
        ["Pions bois/acier Ø8mm", "3 pcs", "4 pcs", "pieds cuisine AP1, AP2, AP3 au sol (C:3.2)"],
        ["Tasseau d'étai temporaire (CL2 & J5+J6)", "2 barres", "2 barres (~1,6–1,8 m)", "étaiement CL2 (4.1 → 10.1) + J5+J6 côté salon (6.1 → serrage 7.2, sapin récup.)"],
        ["Mastic-colle MS-polymère", "1–2 cart.", "2 cartouches", "lisses sol LM, L1–L5, AP1–AP4 bas, FPb/FPh, joint J10/J10h"],
        ["Bande Tescon Vana / butyle + patchs", "1 roul. + 25", "1 roul. + 30 patchs", "50mm sous FM1–FM3/L7/lisse toit + patch étanche par tête (C:3.2)"],
        ["Ruban de masquage (peintre)", "1 roul.", "2 rouleaux", "masquage zones de collage + protection carton PT (5.1 → 12.4)"],
        ["Abrasifs (grains 80 / 120 / 180 / 240)", "1 lot", "1 lot assorti", "ponçage chants, nez de marche et finition"],
        ["Consommables & EPI", "1 lot", "1 lot", "gants, lunettes, masque poussière, casque antibruit, chiffons, cales"],
        ["Colle bois D3 (escalier / caissons)", "500 ml", "1 bidon 750 ml", "caissons, marches, taquets (hors meuble évier)"],
        ["Colle bois D4 ou PU (sous évier)", "250 ml", "1 flacon 250 ml", "milieu humide : PlEv, Ta27/Ta28, JEv, FTk (12.1)"],
        ["Colle PU (polyuréthane)", "1 cart.", "1 cartouche / flacon", "liaison PTa/M4 (W1/W2, B:4.4), collage bois/métal si besoin"],
        ["Silicone sanitaire (translucide/blanc)", "1 cart.", "1 cartouche", "joint périphérique évier et crédence"],
        ["Coulisses à billes 500mm sortie totale 45kg", "3 paires", "3 paires", "ép. 12,7mm, H 45mm (jeu 13,0/13,0mm, caisse 362,7mm 5 faces, J6 continue, B:4.4 p.2)"],
        ["Tringle penderie Ø25mm + 2 supports", "1 ens.", "1 tube L 408mm + 2 brides", "Z 1015mm, Y 550mm + vis courtes 3,5×16 côté J6 (0 débouchage)"],
        ["Poignées / loquets PP & T1–T3", "4 ens.", "4 ens.", "porte penderie + 3 tiroirs (au choix)"],
        ["Charnières meuble évier (porte PEv)", "2 pcs", "2 charnières Ø35", "POINT D'ARRÊT : vérif. stock en cours (sinon Salice Série 200 / Blum 71B3550+175H3100 ~3–7 €/pce) ; tester AVANT 2.1"],
        ["Poubelle coulissante sous évier + rails", "1 ens.", "1 ens.", "utile 511×435×583mm → modèle ≤ 450×425×470mm (vérif. siphon)"],
        ["Panneaux bois (trio Orléans + stock)", "3 ach. + 2 st.", "336,00 € (à ach.)", "Articonnex 6020+10991 (91 €), 13058 WBP (120 €), Bricomarché Malvaux 25151132 (125 €) + stocks CP 5 & 12 (0 €)"],
        ["Frigo Beldeko Sous Plan 121 L (BUT/CDiscount)", "1 pc (32 kg)", "380,00 € (à ach.)", "595×545×818~898, 104+17 L 4★, cl. E (148 kWh/an, 38 dBA, R600), pantographe inclus, grille >200 cm², retrait socle 80–100"],
        ["Évier inox 0,6 mm + 4 languettes 20×2", "1 ens.", "Déjà acheté", "757×450 (bac 437 / paillasse 320), fixé 4× 3,5×16 tranche PT + silicone (sans rainure U ; C:1.9 p.2)"],
        ["Siphon déporté + bonde", "1 ens.", "1 ens. (à ach.)", "115mm libres au-dessus poubelle ; vis 3,5×16 languettes déjà comptées en C:2.1"],
        ["Crédence cuisine KC6 + lambris", "1 lot", "5 / 16 mm (hors escal.)", "crédence 5 mm (Z 900→~1479 sous Fen-C & gauche, réglée) + lambris peuplier 16 mm autour après escalier (0 derrière escalier/frigo/L7)"],
        ["Bande de chant thermocollante", "25 m", "1 roul. 25 m", "19 & 23mm, pose en étape 2.4 sur tous chants visibles CP (avant vernis)"],
        ["Garde-corps sud M4+M5 (V15)", "1 lot", "1 lot (C:1.7)", "POINT D'ARRÊT : relevé chevrons, lisse haute, réf./charge pitons (1er toit X 32 hors lambris) & tension/arrêt corde à définir"],
        ["Main courante volée 2 (TR1/V1)", "1 ens.", "Ø40 hêtre (ou Ø32)", "L 800mm + 2 supports déportés X 60 (44 mm libres devant lambris 16) + 3 tirefonds inox 6×90 (avant-trou Ø4)"],
        ["Kit mode route & appuis", "1 lot", "5 push-locks", "5 push-locks (T1–T3, PP, PEv) + BFr1/BFr2 (2× 18×18×120 sur marge B:2.2, 4× 4×40 C:2.1) + E3–E5 vidées (0 €) ; EQ-L7 L 42 (chute TQ1 0 €)"],
        ["Kit sécurité escalier", "1 lot", "1 lot (+0 € chutes)", "vitrificateur mat R10 (0,5 L) + baguette chêne 12×15 + 2 capots U CP 12 V5 sur chutes stock (4× 3,5×20 en C:2.1)"],
        ["Primaire époxy plan PT (V22 Opt. A)", "1 kit 1 kg", "~62–64 € TTC", "Resoltech 1010 + durcisseur 1014 sans solvant (Quai West Composites / Intership) — chants, découpe bac, robinet & plateau PT"],
        ["Finition PU 2K PT + vernis faces (V22)", "1 L + 1 L", "~42–50 € + vernis", "Blanchon Révélation-2K (kit 1 L 0,9+0,1 L, Deschaumes/Tecnomat, A+ contact alim.) + vernis faces 2.5, rouleaux/pinceaux"],
        ["Anticorrosion métal (apprêt / peinture)", "1 pot", "250 ml", "protection TQ1, PL1, PL2 après soudure/meulage (B:4.5)"],
        ["Cales de pose & bouchons bouleau", "1 lot", "1 lot", "cales aplomb + cales maintien FPb/FPh (MS) + bouchons Ø10×6 (M5-FM1/Tv3, M6-Tm6)"],
        ["Vis 4×16 tête fraisée (PP)", "12", "15", "3 paumelles côté PP 15 mm — à contrôler si fournies avec ferrures (hors lot C:2.1)"],
        ["Vis ≤ 16 mm (cuvettes PEv)", "8", "10", "2 charnières Ø35 côté PEv 15 mm — à contrôler si fournies avec ferrures (hors lot C:2.1)"],
        ["Vis 4×25 (embases FM3 & AP1)", "18", "20", "paumelles FM3 + embases PEv sur AP1 — à contrôler si fournies avec ferrures (hors lot C:2.1)"],
        ["Détecteur de fumée, éclairage & VMC", "1 lot", "1 lot", "après montage (prise frigo déjà en place — mémo D:1.1 p.2)"]]
    return table_pages("B:2.3", "Fournitures et quincaillerie complètes", n, ["Fourniture", "Qté nette", "À acheter / Prix", "Remarque / usage / fournisseur"], rows3, [.31, .11, .155, .425], fs=5.85, maxrows=17, sub="Visserie (+10 %), équipements, références fournisseurs/prix connus (achetés ou à acheter), consommables",
                       note=("CONSEIL", "Chiffré base : 716,00 € (336,00 € panneaux B:2.1 + 380,00 € Beldeko BUT/CDiscount ; finitions PT V22 opt. A ~104–114 € ; évier & stocks CP 5/12 déjà en main).\nPlan retenu : Articonnex 13058 WBP (V23). Une boîte étiquetée par longueur (+10 % arrondi)."))

@chap("B:2.4", "Outillage requis")
def c24b(n):
    outils = [["Scie circulaire plongeante + rail", "débit panneaux CP, refente FM1 (95→89mm) et coupes obliques 7,68° (B:4.2)"],
              ["Scie sauteuse (lame fine bois)", "découpe bac d'évier, échancrures J6/PS/CL2/M5, angles arrondis (B:4.1, B:4.3)"],
              ["Ponceuse / affleureuse (chants)", "arrondis, chants découpe bac (rainure U supprimée : paillasse collée à plat au silicone)"],
              ["Perceuse-visseuse + forets", "Ø2,0 / 2,5 / 3,5 / 4,5 / 6,5mm + forets métal + fraise à lamer Ø10 avec butée (PT-Tv4, Ta-J)"],
              ["Renvoi d'angle / embout coudé", "vissages sous M8/Ta25 (173,7mm libres avec E5) et niches (à tester en 7.1)"],
              ["Boîte ou scie à onglets + fer à chants", "coupes tasseaux/baguette chêne 12×15 + pose bande de chant 25 m (étape 2.4)"],
              ["Scie cloche Ø35mm (bois/plan)", "perçage traversant du robinet sur PT (X 75, Y −661,5, B:2.5)"],
              ["Fraise à charnière Forstner Ø35mm", "cuvettes borgnes prof. 12–13mm sur PEv (DISTINCTE de la scie cloche !)"],
              ["Détecteur de montants + réglet/comparateur", "localisation chevrons toit (A-GC5) + mesure flèche essais (marches / plan)"],
              ["Serre-joints + cales provisoires + étai", "≥ 4 serre-joints 600–1200mm + cales maintien FPb/FPh (MS) + étai J5+J6 (6.1)"],
              ["Équerre, fausse équerre, niveau, mètre", "traçage nez oblique 7,68°/82,32° (A:2.4) et aplomb de la pose"],
              ["Métal : étau, pointeau, meuleuse + soudeur", "cornière TQ1 40×40×3 + platines PL1/PL2 soudées définitivement (soudeur pro, B:4.5)"],
              ["Pistolet cartouche, charge 120 kg, EPI", "MS/PU/silicone, lest essai marches (2e pers. conseillée), gants/lunettes/masque/casque"],
              ["Finition : ponceuse, abrasifs 80–240, rouleaux", "préparation chants, imprégnation évier, vitrificateur R10, vernis autres faces (2.5)"]]
    return table_pages("B:2.4", "Outillage requis", n, ["Outil", "Usage principal"], outils, [.36, .64], fs=6.5, sub="Matériel de coupe, perçage (incl. renvoi d'angle), collage, contrôle et finition")

@chap("B:2.5", "Découpes dans le plan de travail")
def c25b(n):
    E = M.EVIER; R = E["robinet"]; kx0, kx1, ky0, ky1 = E["contour"]; cx0, cx1, cy0, cy1 = E["decoupe"]
    ey0, ey1 = E["egouttoir_y"]
    pt = M.PIECES["PT"].box
    rows4 = [["Évier inox 0,6 mm (contour)", f"X {kx0:g} → {kx1:g} ; Y {ky0:g} → {ky1:g}", f"{kx1 - kx0:g} × {ky1 - ky0:g}mm", f"jeu {ky0 - pt[2]:g}mm cloison SDB (Y {pt[2]:g}), {pt[1] - kx1:g}mm chant avant (A:4.3)"],
             ["Découpe du bac (traversante)", f"X {cx0:g} → {cx1:g} ; Y {cy0:g} → {cy1:g}", f"{cx1 - cx0:g} × {cy1 - cy0:g}mm", f"contour −{E['appui']}mm/côté ; {pt[1] - cx1:g}mm chant avant (10mm marge avant Tv4 à X 558)"],
             ["Paillasse + 4 languettes (20×2)", f"Y {ey0:g} → {ey1:g} ; tranche PT 18", "320×450mm (0 prof.)", "Paillasse à plat au silicone continu (0 rainure U) + 4× 3,5×16 tranche verticale (Ø2,0)"],
             ["Perçage du robinet", f"X {R['x']:g} ; Y {str(R['y']).replace('.', ',').replace('-', '−')}", f"ø{R['percage']:g}mm", f"axe du bac ; socle ≤ ø{R['socle_max']:g}, fixation sous plan ≤ ø{R['dessous_max']:g} (L7 à X {M.PIECES['L7'].box[1]:g})"]]
    return table_pages("B:2.5", f"Découpes dans le plan de travail ({M.PIECES['PT'].mat})", n, ["Découpe", "Position (repère du modèle)", "Dimensions", "Remarques"], rows4, [.22, .25, .14, .39], fs=6.9,
                       sub="Évier inox et robinet : à tracer depuis la face de la cloison SDB et le chant avant du plan (A:4.3, B:4.3)",
                       note=("ATTENTION", "Imprégner à cœur les chants de la découpe bac et du perçage robinet avant la pose de l'évier (D:2.1 V19) ; paillasse à plat au silicone continu (sans rainure U)."))

@chap("B:3.1", "Calepinage et fiches de débit des panneaux")
def c31b(n):
    pages = []; blocks = []
    for mat, items in panel_pieces().items():
        if mat == "CP Twin Okoumé CTBX 18":
            items = list(items) + [("Plan rés.1", 760, 500), ("Plan rés.2", 1000, 450)]
        if mat == "CP peuplier 15":
            panels, big = _pack_cp15(items)
            for i, pn in enumerate(panels): blocks.append((mat, pn["fmt"], i + 1, len(panels), pn))
        elif mat in STOCK_SHEETS:
            panels, big = pack_stock(items, STOCK_SHEETS[mat])
            for i, pn in enumerate(panels): blocks.append((mat, pn["fmt"], i + 1, len(panels), pn))
        else:
            fmt = FORMATS.get(mat, DEFAULT_FMT); panels, big = shelf(items, fmt)
            for i, pn in enumerate(panels): blocks.append((mat, pn.get("fmt", fmt), i + 1, len(panels), pn))
    # Dimensions de référence pour détecter la rotation 90° (sens du fil // longueur plaque)
    nat_lw = {}
    for mat_, items_ in panel_pieces().items():
        for k_, L_, W_ in items_:
            nat_lw[k_] = (L_, W_)
    for pi, (mat, fmt, idx, tot, pn) in enumerate(blocks):
        pfmt = pn.get("fmt", fmt)
        slbl = f" — {pn['label']}" if pn.get("label") else ""
        pg = Page(f"Fiche de débit {pi + 1}/{len(blocks)} : {mat} ({idx}/{tot}{slbl})", "B:3.1", n + pi,
                  sub=f"Cotes X/Y sur panneau ({pfmt[0]}×{pfmt[1]}mm), sens du fil, rotation 90° et cases à cocher (non guillotine)")
        a = pg.fig.add_axes((0.045, 0.49, 0.91, 0.39))
        a.set_xlim(-130, pfmt[0] + 130); a.set_ylim(pfmt[1] + 55, -105); a.set_aspect("equal", adjustable="box"); a.axis("off")
        a.add_patch(Rectangle((0, 0), pfmt[0], pfmt[1], fc="white", ec="#222", lw=0.85))
        # Flèche sens du fil au-dessus du panneau (parallèle à pfmt[0])
        ax_x0, ax_x1 = min(220, int(pfmt[0] * 0.15)), min(900, pfmt[0] - 80)
        a.annotate("", xy=(ax_x1, -45), xytext=(ax_x0, -45), arrowprops=dict(arrowstyle="<->", color="#7a4e00", lw=1.1))
        pg.text(a, (ax_x0 + ax_x1) / 2, -68, f"Sens du fil // {pfmt[0]}mm (X) · Panneau {pfmt[0]} × {pfmt[1]}mm · trait de scie {KERF}mm", fontsize=6.2, ha="center", va="bottom", color="#7a4e00", weight="bold")
        # Calepinage non guillotine : pas de trait traversant rouge coupant les pièces (P0-9)
        pg.text(a, pfmt[0] / 2, pfmt[1] + 22, "Tracer toutes les pièces avant coupe (calepinage non guillotine) — mesurer le stock et dresser la rive de référence", fontsize=5.2, ha="center", va="top", color="#555")
        for k, x, y, L, W in pn["items"]:
            hyp = k[:1] == "T" and "-" in k
            if k == "J6":
                bx = [M.PIECES[j_].box for j_ in JOUE]; z0 = min(b[4] for b in bx); y0 = min(b[2] for b in bx)
                a.add_patch(Rectangle((x, y), L, W, fc="none", ec="#999", lw=0.4, ls=":"))
                Z = sorted({b[i_] for b in bx for i_ in (4, 5)}); haut, bas = [], []
                for za, zb in zip(Z, Z[1:]):
                    act = [b for b in bx if b[4] <= za and b[5] >= zb]
                    lo, hi = min(b[2] for b in act) - y0, max(b[3] for b in act) - y0
                    bas += [(x + za - z0, y + lo), (x + zb - z0, y + lo)]; haut += [(x + za - z0, y + hi), (x + zb - z0, y + hi)]
                a.add_patch(Polygon(bas + haut[::-1], fc="#e6e6e6", ec="#333", lw=0.7))
                pg.text(a, x + 700, y + 400, f"J5+J6 (pleine)\n{L:g}×{W:g}", fontsize=5.5, ha="center", va="center")
                continue
            if k in ("J12s", "J14n"):
                bx = [M.PIECES[j_].box for j_ in ens.STEPPED[k]]; x0 = min(b[0] for b in bx); z0 = min(b[4] for b in bx)
                rot = abs(L - nat_lw[k][0]) >= 1
                pt_xz = (lambda mx, mz: (x + mx, y + mz)) if rot else (lambda mx, mz: (x + mz, y + mx))
                a.add_patch(Rectangle((x, y), L, W, fc="none", ec="#999", lw=0.4, ls=":"))
                Xs = sorted({b[i_] for b in bx for i_ in (0, 1)}); haut, bas = [], []
                for xa, xb in zip(Xs, Xs[1:]):
                    act = [b for b in bx if b[0] <= xa and b[1] >= xb]
                    lo, hi = min(b[4] for b in act) - z0, max(b[5] for b in act) - z0
                    bas += [pt_xz(xa - x0, lo), pt_xz(xb - x0, lo)]; haut += [pt_xz(xa - x0, hi), pt_xz(xb - x0, hi)]
                a.add_patch(Polygon(bas + haut[::-1], fc="#e6e6e6", ec="#333", lw=0.7))
                cx_, cy_ = pt_xz(140 if k == "J12s" else 220, 150 if k == "J12s" else 210)
                pg.text(a, cx_, cy_, f"{k}\n{_fmt(L)}×{_fmt(W)}", fontsize=5.2, ha="center", va="center")
                continue
            if k == "PT+PTa":
                rot = (W > L)
                def pt_xy(mx, my):
                    return (x + mx, y + (my + 920)) if rot else (x + (my + 920), y + mx)
                pts = [pt_xy(0, -920), pt_xy(600, -920), pt_xy(600, 300), pt_xy(450, 300), pt_xy(450, 250), pt_xy(0, 250)]
                a.add_patch(Rectangle((x, y), L, W, fc="none", ec="#999", lw=0.4, ls=":"))
                a.add_patch(Polygon(pts, fc="#e6e6e6", ec="#222", lw=0.8))
                cx0, cx1, cy0, cy1 = M.EVIER["decoupe"]
                a.add_patch(Polygon([pt_xy(cx0, cy0), pt_xy(cx1, cy0), pt_xy(cx1, cy1), pt_xy(cx0, cy1)], fc="white", ec="#c0504d", lw=0.7))
                rx, ry = pt_xy(M.EVIER["robinet"]["x"], M.EVIER["robinet"]["y"])
                from matplotlib.patches import Circle
                a.add_patch(Circle((rx, ry), 17.5, fc="white", ec="#c0504d", lw=0.6))
                pg.text(a, x + L / 2, y + W * 0.78, "PT+PTa (L)\n600×1220\n(PTa 150×50)", fontsize=5.3, ha="center", va="center")
                p_bac = [pt_xy(cx0, cy0), pt_xy(cx1, cy0), pt_xy(cx1, cy1), pt_xy(cx0, cy1)]
                pg.text(a, sum(q[0] for q in p_bac) / 4, sum(q[1] for q in p_bac) / 4, f"bac\n{cx1 - cx0:g}×{cy1 - cy0:g}", fontsize=4.6, color="#c0504d", ha="center", va="center", weight="bold")
                if rot:
                    pg.text(a, rx, ry - 26, "Ø35 rob.", fontsize=3.9, color="#c0504d", ha="center", va="bottom", weight="bold")
                else:
                    pg.text(a, rx + 28, ry, "Ø35 rob.", fontsize=3.9, color="#c0504d", ha="left", va="center", weight="bold")
                continue
            if k == "CL2":
                cl = M.PIECES["CL2"].box; fm2 = M.PIECES["FM2"].box; horiz = (L >= W)
                def cl_rect(x0, x1, z0, z1):
                    return (x + (z0 - cl[4]), y + x0, z1 - z0, x1 - x0) if horiz else (x + x0, y + (z0 - cl[4]), x1 - x0, z1 - z0)
                a.add_patch(Rectangle((x, y), L, W, fc="#e6e6e6", ec="#333", lw=0.6))
                for (rx, ry, rw, rh), rlbl in (
                    (cl_rect(fm2[0], fm2[1], fm2[4], fm2[5]), "FM2"),
                    (cl_rect(45, 405, 1110, 1314), "360×204"),
                    (cl_rect(45, 405, 1332, 1524), "360×192"),
                ):
                    a.add_patch(Rectangle((rx, ry), rw, rh, fc="white", ec="#c0504d", lw=0.7))
                    pg.text(a, rx + rw / 2, ry + rh / 2, rlbl, fontsize=3.9 if rlbl == "FM2" else 4.2, color="#c0504d", ha="center", va="center", weight="bold")
                cx, cy = (x + 480, y + W / 2) if horiz else (x + L / 2, y + 480)
                pg.text(a, cx, cy, f"CL2 + FM2\n{L:g}×{W:g}", fontsize=5.4, ha="center", va="center")
                continue
            if k in ("M8", "E3", "E4", "E5"):
                poly = iso.piece_poly(k); xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
                mx0, my0 = min(xs), min(ys); dx = max(xs) - mx0; rot = abs(L - dx) >= 2
                pts = [(x + (py - my0), y + (px - mx0)) if rot else (x + (px - mx0), y + (py - my0)) for px, py in poly]
                a.add_patch(Rectangle((x, y), L, W, fc="none", ec="#999", lw=0.3, ls=":"))
                a.add_patch(Polygon(pts, fc="#e6e6e6", ec="#c0504d", lw=0.7))
                cx, cy = (x + (155 if rot else 217.5), y + (217.5 if rot else 155)) if k in ("E3", "E4") else (x + L / 2, y + W / 2)
                pg.text(a, cx, cy, f"{k}\n{L:.0f}×{W:.0f}", fontsize=4.6 if L < 210 else 5.2, ha="center", va="center")
                continue
            if k == "M5":
                a.add_patch(Rectangle((x, y), L, W, fc="#e6e6e6", ec="#333", lw=0.6))
                if L >= W:
                    a.add_patch(Rectangle((x, y + W - 15), 199.5, 15, fc="white", ec="#c0504d", lw=0.7))
                    pg.text(a, x + 100, y + W - 26, "ent. 15×199,5", fontsize=3.9, color="#c0504d", ha="center", va="bottom", weight="bold")
                else:
                    a.add_patch(Rectangle((x + L - 15, y), 15, 199.5, fc="white", ec="#c0504d", lw=0.7))
                    pg.text(a, x + L - 26, y + 100, "ent. 15×199,5", fontsize=3.9, color="#c0504d", ha="right", va="center", rotation=90, weight="bold")
                pg.text(a, x + L / 2, y + W / 2, f"M5+ent.\n{L:.0f}×{W:.0f}", fontsize=5.2, ha="center", va="center")
                continue
            fc = "#f7f3e4" if k.startswith("Plan rés.") else "#e6e6e6"
            a.add_patch(Rectangle((x, y), L, W, fc=fc, ec="#333", lw=0.55, hatch="//" if hyp else None))
            lbl_bbox = dict(fc="white", ec="none", pad=0.45, alpha=0.88) if hyp else None
            if L > 120 and W > 85:
                pg.text(a, x + L / 2, y + W / 2, f"{k}\n{L:.0f}×{W:.0f}", fontsize=4.3 if L < 170 else 5.2, ha="center", va="center", bbox=lbl_bbox)
            elif L > 120 and W >= 24:
                pg.text(a, x + L / 2, y + W / 2, f"{k} ({L:.0f}×{W:.0f})", fontsize=3.8, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=0.25, alpha=0.85) if hyp else None)
            elif W > 120 and L >= 24:
                pg.text(a, x + L / 2, y + W / 2, f"{k} ({L:.0f}×{W:.0f})", fontsize=3.8, ha="center", va="center", rotation=90, bbox=dict(fc="white", ec="none", pad=0.25, alpha=0.85) if hyp else None)
        # Tableau de débit complet sur la moitié basse (2 colonnes si > 12 pièces)
        sorted_items = sorted(pn["items"], key=lambda it: (round(it[2], 1), round(it[1], 1)))
        two_col = len(sorted_items) > 12
        split = (len(sorted_items) + 1) // 2 if two_col else len(sorted_items)
        cols_cfg = [(0.045, sorted_items[:split]), (0.515, sorted_items[split:])] if two_col else [(0.045, sorted_items)]
        col_w = 0.44 if two_col else 0.91
        for ox, chunk in cols_cfg:
            if not chunk: continue
            at = pg.fig.add_axes((ox, 0.115, col_w, 0.345)); at.set_xlim(0, 1); at.set_ylim(0, 1); at.axis("off")
            at.add_patch(Rectangle((0, 0.90), 1, 0.10, fc="#222", ec="none"))
            hx = [0.02, 0.09, 0.31, 0.56, 0.80]
            for xi, htxt in zip(hx, ["☐", "Pièce", "Pos (X, Y mm)", "Coupe L×l", "Fil"]):
                pg.text(at, xi, 0.95, htxt, fontsize=5.8, color="white", weight="bold", va="center")
            rh = min(0.072, 0.88 / max(1, len(chunk)))
            y_r = 0.90
            for ri, (k, x, y, L, W) in enumerate(chunk):
                y_r -= rh
                if ri % 2 == 0: at.add_patch(Rectangle((0, y_r), 1, rh, fc=lib.ALT, ec="none"))
                nL, nW = nat_lw.get(k, (L, W))
                fil = "// long" if abs(L - nL) < 1 else "⊥ pivot 90°"
                yc = y_r + rh / 2
                pg.text(at, hx[0], yc, "☐", fontsize=5.5, va="center")
                pg.text(at, hx[1], yc, k, fontsize=5.5, weight="bold", va="center")
                pg.text(at, hx[2], yc, f"({x:.0f}, {y:.0f})", fontsize=5.3, va="center")
                pg.text(at, hx[3], yc, f"{_fmt(L)} × {_fmt(W)}", fontsize=5.3, va="center")
                pg.text(at, hx[4], yc, fil, fontsize=5.1, color="#555" if fil == "// long" else "#7a4e00", va="center")
        pages.append(pg)
    return pages

@chap("B:3.2", "Calepinage des tasseaux")
def c32b(n):
    blocks = []
    for sect, items in tasseaux().items():
        for i, b in enumerate(ffd(items)): blocks.append((sect, i + 1, b))
    per = 9; pages = []
    for j in range(0, len(blocks), per):
        last_pg = (j + per >= len(blocks))
        pg = Page("Calepinage des tasseaux (barres de 2400mm — 4 sections)", "B:3.2", n + j // per, sub="Découpe dans les 4 sections achetées : 27×45, 18×18 (Ta23 standard), 27×70 et 27×95→89 (résumé B:2.2)")
        a = pg.fig.add_axes((0.04, 0.15 if last_pg else 0.13, 0.92, 0.74 if last_pg else 0.77)); a.set_xlim(-60, 2480); a.set_ylim(per + 0.5, -0.5); a.axis("off")
        for i, (sect, idx, b) in enumerate(blocks[j:j + per]):
            a.add_patch(Rectangle((0, i), 2400, 0.7, fc="white", ec="#222", lw=0.7)); x = 0
            for k, l in b["items"]:
                a.add_patch(Rectangle((x, i), l, 0.7, fc="#d9d9d9", ec="#333", lw=0.5))
                if l > 120:
                    pg.text(a, x + l / 2, i + 0.35, f"{k} {l:g}", fontsize=5.3, ha="center", va="center")
                elif l >= 60:
                    pg.text(a, x + l / 2, i + 0.35, f"{k}\n{l:g}", fontsize=3.9, ha="center", va="center", linespacing=0.95)
                else:
                    pg.text(a, x + l / 2, i + 0.35, f"{k} {l:g}", fontsize=3.6, ha="center", va="center", rotation=90)
                x += l + KERF
            chute = max(0, 2400 - b["used"])
            pg.text(a, 0, i - 0.1, f"Sapin {sect} — barre {idx}  (chute {chute:g} mm)", fontsize=6.4, va="bottom")
            if chute >= 160:
                pg.text(a, x + (2400 - x) / 2, i + 0.35, f"chute {chute:g} mm", fontsize=4.8, ha="center", va="center", color="#666", style="italic")
        if last_pg:
            pg.note("INFO", "Hors coupe automatique (marge +1 barre Sapin 18×18 achetée, B:2.2) : 2 butées frigo démontables BFr1/BFr2 (2× 18×18 × 120 mm, 4× 4×40 — C:1.9 p.2).\nTrait de scie 4 mm compté entre chaque pièce. Étiqueter au crayon chaque tronçon court (Tp1a–Tp7b, Ta26) dès la coupe.")
        pages.append(pg)
    return pages

@chap("B:4.1", "Atelier : joues J5+J6, J14n et J12s")
def c41b(n):
    # ---- Page 1/2 : Joue unique pleine J5+J6 en gradins + axonométrie emboîtement J6/M5
    p1 = Page("Atelier B:4.1 (1/2) : Joue unique pleine J5+J6 et axonométrie / M5", "B:4.1", n, sub="Profil réel J5+J6 (CP 15mm, 1 seule pièce pleine sans N5) et engagement de M5 entaillée (phase 8.1)")
    # Gauche : axonométrie J5+J6 + M5 + Tv3 + FM1
    ax_iso = p1.fig.add_axes((0.025, 0.21, 0.31, 0.63))
    iso.draw_iso(p1, ax_iso, "SE", keys=["J5", "J6", "J7", "J8", "J9", "M5", "FM1", "Tv3"], color_mode="bois", ossature=False, fenetres=False, mezzanine=False, ylim=(100, 920), zmax=1850)
    pts_jm = [iso.proj("SE", x, y, z) for x in (0, 480) for y in (150, 870) for z in (200, 1780)]
    ax_iso.set_xlim(min(p_[0] for p_ in pts_jm) - 120, max(p_[0] for p_ in pts_jm) + 80)
    ax_iso.set_ylim(min(p_[1] for p_ in pts_jm) - 70, max(p_[1] for p_ in pts_jm) + 110)
    ax_iso.axis("off")
    iso.triad_iso(p1, ax_iso, "SE")
    pe0 = iso.proj("SE", 220, 1020, 1180); pe1 = iso.proj("SE", 220, 680, 1140)
    ax_iso.annotate("", xy=pe1, xytext=pe0, zorder=9, arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.3", color="#c0504d", lw=1.8))
    p1.text(ax_iso, pe0[0] + 55, pe0[1] + 95, "Sens d'engagement M5\ndepuis le salon (ph. 8.1)", fontsize=5.2, ha="center", va="bottom", color="#c0504d", weight="bold", bbox=dict(fc="white", ec="#c0504d", lw=0.45, pad=0.7), zorder=9.2)
    # Surbrillance discrète de l'entaille 15×199,5 dans M5 autour de J6
    p_ent = [iso.proj("SE", 435, 363, 1125), iso.proj("SE", 450, 363, 1125), iso.proj("SE", 450, 562.5, 1125), iso.proj("SE", 435, 562.5, 1125)]
    ax_iso.add_patch(Polygon(p_ent, fc="#d6e4ff", ec="#1f4fd8", lw=0.8, ls="--", alpha=0.85, zorder=8.2))
    iso.label_ids(p1, ax_iso, "SE", ["J6", "M5", "Tv3", "FM1"], fs=5.2, targets={"J6": (450, 320, 1200), "M5": (220, 650, 1125), "Tv3": (220, 825, 1080), "FM1": (15, 600, 1070)})
    auto_label(p1, ax_iso, "entaille\n15×199,5", iso.proj("SE", 442.5, 463, 1125), unit=110, fs=4.6, offs=[(1.1, 0.9), (0.8, 1.4)])
    auto_label(p1, ax_iso, "mur X=0", iso.proj("SE", 0, 550, 1520), unit=120, fs=4.5, offs=[(-0.9, 0.4), (0.4, 0.8)])
    p1.text(ax_iso, 0.5, 1.02, "Axonométrie J6 / M5 (entaille 15×199,5)", transform=ax_iso.transAxes, ha="center", fontsize=6.4, weight="bold")

    # Centre : profil réel J5+J6 en gradins (plein, sans N5)
    a = p1.fig.add_axes((0.365, 0.16, 0.34, 0.70)); a.set_aspect("equal", adjustable="box")
    bx = [M.PIECES[j_].box for j_ in JOUE]; y0, y1 = min(b[2] for b in bx), max(b[3] for b in bx)
    z0, z1 = min(b[4] for b in bx), max(b[5] for b in bx)
    Z = sorted({b[i_] for b in bx for i_ in (4, 5)}); haut, bas = [], []
    for za, zb in zip(Z, Z[1:]):
        act = [b for b in bx if b[4] <= za and b[5] >= zb]
        lo, hi = min(b[2] for b in act), max(b[3] for b in act)
        bas += [(-hi, za), (-hi, zb)]; haut += [(-lo, za), (-lo, zb)]
    a.add_patch(Polygon(bas + haut[::-1], fc="#e6e6e6", ec="#000", lw=1.0, zorder=2))
    # Ligne de repère en pointillés entre ancienne zone J5 et J6 (coiffée par M5 à Z 1104)
    a.plot([-835, -562.5], [1104, 1104], color="#1f4fd8", lw=0.8, ls="--", zorder=3)
    p1.text(a, -698, 560, "Zone J5\n(sous M5\nZ 1104)", fontsize=5.4, ha="center", va="center", color="#1f4fd8", weight="bold", zorder=4)
    p1.text(a, -405, 760, "J5 + J6\n(1 pièce pleine\nCP 15mm)", fontsize=6.0, ha="center", va="center", weight="bold", zorder=4)
    # Repères des gradins J6/J7/J8 (contrôle modèle ; J9 = Z 900–1554 entre Y 187,5 et 250) et appui PT (Z 900)
    p1.text(a, -470, 1215, "J6\n(M6)", fontsize=4.6, ha="center", va="center", color="#555", zorder=4)
    p1.text(a, -312, 1440, "J7 / J9\n(M7)", fontsize=4.6, ha="center", va="center", color="#555", zorder=4)
    p1.text(a, -125, 1665, "J8\n(M8)", fontsize=4.6, ha="center", va="center", color="#555", zorder=4)
    p1.text(a, -156, 928, "appui PT\nZ 900", fontsize=4.2, ha="center", va="bottom", color="#555", zorder=4)
    dim(p1, a, (-y1, z0), (-y0, z0), -110, f"Y tot {y1 - y0:g}", fs=5.8)
    dim(p1, a, (-y1, 900), (-562.5, 900), -50, "272,5", fs=5.2)
    dim(p1, a, (-562.5, 900), (-250, 900), -50, "312,5", fs=5.2)
    dim(p1, a, (-250, 900), (-y0, 900), -50, f"{250 - y0:g}", fs=5.2)
    dim(p1, a, (-y1, z0), (-y1, 1104), -70, "1077", fs=5.6, horiz=False)
    dim(p1, a, (-y0, 900), (-y0, z1), 65, f"{z1 - 900:g}", fs=5.6, horiz=False)
    ticks(a, [-835, -562.5, -375, -250, -187.5, -63], [27, 900, 1104, 1329, 1554, 1779], "Y (mm) : salon à gauche", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    lib.positions(a, [-835, -562.5, -250, -63], [27, 900, 1104, 1329, 1554, 1779], fx=lambda v: f"{-v:g}", tol=22, tolx=52, rot=0)
    a.set_xlim(-950, 50); a.set_ylim(-140, 1870)
    t1 = p1.fig.add_axes((0.735, 0.16, 0.24, 0.70)); t1.set_xlim(0, 1); t1.set_ylim(0, 1); t1.axis("off")
    p1.sec(t1, 0, 0.96, "Repères de tracé J5+J6")
    lignes_j6 = [("Panneau", "CP 15mm, 1 pièce pleine"), ("Emprise Y", f"{y0:g} → {y1:g}mm ({y1 - y0:g}mm)"),
                 ("Emprise Z", f"{z0:g} → {z1:g}mm ({z1 - z0:g}mm)"), ("Base au sol", "Y 250 → 835mm (Z 27mm)"),
                 ("Appui sur PT", "Y 63 → 250mm (Z 900mm)"), ("Sous M5 (ex-J5)", "Y 562,5 → 835 (Z 1104)"),
                 ("Ta23 (sous M6)", "18×18 standard (chant plat)"), ("Coulisses CT1–CT3", "Directes sur face est J5+J6"),
                 ("Emboîtement M5", "15×199,5mm (Choix A, 8.1)")]
    yy = 0.88
    for k_, v_ in lignes_j6: p1.kv(t1, 0, yy, k_, v_, xv=0.45, fs=6.3, fil=0.028); yy -= 0.08
    p1.note("INFO", "Niche N5 supprimée (V7 réglé) : aucune découpe intérieure, coulisses CT1–CT3 vissées directement à plat sur la face est continue de J5+J6. T3 (384,7×185) se niche dans l'encoche haute libre (B:3.1). M5 entaillée 15×199,5mm glissée par le salon (8.1).")

    # ---- Page 2/2 : Joues uniques en gradins J14n (nord, 4 gradins) et J12s (sud, 3 gradins) au sol Z 0
    p2 = Page("Atelier B:4.1 (2/2) : Joues uniques en gradins J14n (nord) et J12s (sud)", "B:4.1", n + 1,
              sub="CP 12 stock (11,3 mm) : profils X–Z filant jusqu'au sol (Z 0) devant L1/L2 décalées 11,3 mm (Option 1 + fusion joues)")

    def _stepped_xz(ids_):
        bx_ = [M.PIECES[j_].box for j_ in ids_]
        Xs_ = sorted({b_[i_] for b_ in bx_ for i_ in (0, 1)})
        bas_, haut_ = [], []
        for xa_, xb_ in zip(Xs_, Xs_[1:]):
            act_ = [b_ for b_ in bx_ if b_[0] <= xa_ and b_[1] >= xb_]
            lo_, hi_ = min(b_[4] for b_ in act_), max(b_[5] for b_ in act_)
            bas_ += [(xa_, lo_), (xb_, lo_)]; haut_ += [(xa_, hi_), (xb_, hi_)]
        return bas_ + haut_[::-1]

    # Gauche : J14n (4 gradins nord, X 450–1250 × Z 0–879, Y 300–311,3)
    an = p2.fig.add_axes((0.05, 0.16, 0.39, 0.70)); an.set_aspect("equal", adjustable="box")
    an.add_patch(Polygon(_stepped_xz(ens.STEPPED["J14n"]), fc="#e6e6e6", ec="#000", lw=1.0, zorder=2))
    l1b = M.PIECES["L1"].box
    an.add_patch(Rectangle((l1b[0], l1b[4]), l1b[1] - l1b[0], l1b[5] - l1b[4], fc="none", ec="#1f4fd8", lw=0.75, ls="--", zorder=2.5))
    for tk_ in ("Tp1a", "Tp2a", "Tp3a", "Tp4a"):
        tb_ = M.PIECES[tk_].box
        an.add_patch(Rectangle((tb_[0], tb_[4]), tb_[1] - tb_[0], tb_[5] - tb_[4], fc="#fff3cd", ec="#a55a00", lw=0.6, hatch="----", zorder=3))
        p2.text(an, (tb_[0] + tb_[1]) / 2, (tb_[4] + tb_[5]) / 2 + 24, tk_, fontsize=4.2, color="#8a4b00", ha="center", va="bottom", weight="bold", zorder=4)
    an.add_patch(Rectangle((450, 654), 188.7, 225, fc="none", ec="#7e57a8", lw=0.7, ls=":", zorder=2.8))
    p2.text(an, 544, 766, "fond N4\n(collé Ta14)", fontsize=4.8, ha="center", va="center", color="#7e57a8", weight="bold", zorder=4)
    p2.text(an, 665, 485, "J14n (CP 12 : 11,3 mm)\n800 × 879 mm\n(Z 0 → 879)", fontsize=5.6, ha="center", va="center", weight="bold", zorder=4)
    p2.text(an, 1020, 14, "L1 derrière (Y 311,3–356,3)", fontsize=4.2, color="#1f4fd8", ha="center", va="center", bbox=dict(fc="white", ec="none", alpha=0.85, pad=0.2), zorder=4)
    for x0_, x1_ in ((450, 650), (650, 850), (850, 1050), (1050, 1250)):
        dim(p2, an, (x0_, 0), (x1_, 0), -55, f"{x1_ - x0_:g}", fs=5.2)
    dim(p2, an, (450, 0), (1250, 0), -110, "X tot 800", fs=5.6)
    for x_, z_, lb_ in ((1250, 204, "204"), (1050, 429, "429"), (850, 654, "654")):
        dim(p2, an, (x_, 0), (x_, z_), 40 if x_ == 1250 else -30, lb_, fs=5.0, horiz=False)
    dim(p2, an, (450, 0), (450, 879), -65, "879", fs=5.6, horiz=False)
    ticks(an, [450, 650, 850, 1050, 1250], [0, 204, 429, 654, 879], "X (mm)", "Z (mm)")
    an.set_xlim(340, 1340); an.set_ylim(-145, 950)
    p2.text(an, 0.5, 1.02, "J14n (nord) : 4 gradins + fond N4 (Y 300–311,3)", transform=an.transAxes, ha="center", fontsize=6.4, weight="bold")

    # Centre : J12s (3 gradins sud, X 838,7–1250 × Z 0–654, Y 838,7–850)
    as_ = p2.fig.add_axes((0.475, 0.16, 0.22, 0.70)); as_.set_aspect("equal", adjustable="box")
    as_.add_patch(Polygon(_stepped_xz(ens.STEPPED["J12s"]), fc="#e6e6e6", ec="#000", lw=1.0, zorder=2))
    l2b = M.PIECES["L2"].box
    as_.add_patch(Rectangle((l2b[0], l2b[4]), l2b[1] - l2b[0], l2b[5] - l2b[4], fc="none", ec="#1f4fd8", lw=0.75, ls="--", zorder=2.5))
    for tk_ in ("Tp1b", "Tp2b", "Tp3b", "Tp7b"):
        tb_ = M.PIECES[tk_].box
        as_.add_patch(Rectangle((tb_[0], tb_[4]), tb_[1] - tb_[0], tb_[5] - tb_[4], fc="#fff3cd", ec="#a55a00", lw=0.6, hatch="----", zorder=3))
        p2.text(as_, (tb_[0] + tb_[1]) / 2, (tb_[4] + tb_[5]) / 2 + 24, tk_, fontsize=4.1, color="#8a4b00", ha="center", va="bottom", weight="bold", zorder=4)
    p2.text(as_, 945, 290, "J12s\n(11,3 mm)\n411,3×654", fontsize=5.2, ha="center", va="center", weight="bold", zorder=4)
    p2.text(as_, 1038, 14, "L2 (Y 793,7–838,7)", fontsize=4.0, color="#1f4fd8", ha="center", va="center", bbox=dict(fc="white", ec="none", alpha=0.85, pad=0.2), zorder=4)
    dim(p2, as_, (838.7, 0), (1050, 0), -55, "211,3", fs=4.8)
    dim(p2, as_, (1050, 0), (1250, 0), -55, "200", fs=4.8)
    dim(p2, as_, (838.7, 0), (1250, 0), -110, "411,3", fs=5.3)
    dim(p2, as_, (838.7, 0), (838.7, 654), -55, "654", fs=5.3, horiz=False)
    dim(p2, as_, (1250, 0), (1250, 204), 40, "204", fs=4.9, horiz=False)
    ticks(as_, [838.7, 1050, 1250], [0, 204, 429, 654], "X (mm)", "Z (mm)")
    as_.set_xlim(740, 1340); as_.set_ylim(-145, 730)
    p2.text(as_, 0.5, 1.02, "J12s (sud) : 3 gradins (Y 838,7–850)", transform=as_.transAxes, ha="center", fontsize=6.4, weight="bold")

    # Droite : repères de tracé J14n & J12s
    t2 = p2.fig.add_axes((0.72, 0.16, 0.255, 0.70)); t2.set_xlim(0, 1); t2.set_ylim(0, 1); t2.axis("off")
    p2.sec(t2, 0, 0.96, "Repères J14n & J12s (CP 12)")
    rows_jn = [
        ("Matériau", "CP 12 stock (11,3 mm), 0 contrecoll."),
        ("J14n (nord)", "800×879 (X 450–1250, Z 0–879)"),
        ("Appui J14n", "Y 300–311,3 dev. L1 (311,3–356,3)"),
        ("Fond N4", "X 450–638,7 (Z 654–879) s/ Ta14"),
        ("J12s (sud)", "411,3×654 (X 838,7–1250, Z 0–654)"),
        ("Appui J12s", "Y 838,7–850 dev. L2 (793,7–838,7)"),
        ("Fix. bas", "Tp1a–Tp4b & Tp7b (4×40 haut ouv.)"),
        ("Fix. haut", "M1–M4 coiffantes 4×30 (lam.+D3)"),
    ]
    yy = 0.88
    for k_, v_ in rows_jn: p2.kv(t2, 0, yy, k_, v_, xv=0.35, fs=5.4, fil=0.028); yy -= 0.088
    p2.note("CONSEIL", "Tracer les gradins de bas en haut (204 / 429 / 654 / 879 mm = dessous des marches M1–M4 de 21 mm). Poser Tp1a–Tp3b et Tp7b PAR LE HAUT OUVERT de C1/C2 AVANT de coiffer M1/M2 (étape 7.2, C:1.4 p.2).")
    return [p1, p2]

@chap("B:4.2", "Atelier : pièces obliques")
def c42b(n):
    from matplotlib.patches import Circle
    # ---- Pièces obliques (M8, E3, E4, E5, TQ1)
    p2 = Page("Atelier B:4.2 : Pièces obliques (M8, E3, E4, E5, TQ1)", "B:4.2", n, sub="Vrais polygones vus de dessus — angle 7,68° / 82,32° et canal +3mm")
    ang = f"{math.degrees(math.atan(M.K)):.2f}".replace(".", ",")
    angc = f"{90 - math.degrees(math.atan(M.K)):.2f}".replace(".", ",")
    specs = [("M8", "CP bouleau 21", (0.035, 0.50, 0.29, 0.36)),
             ("E3", "CP 12 [11,3] (430 ; Y 363 ; enc. CL2 40×15 / 30×15)", (0.355, 0.50, 0.29, 0.36)),
             ("E4", "CP 12 [11,3] (430 ; Y 363,7 ; 360mm Y 250–363,7)", (0.675, 0.50, 0.29, 0.36)),
             ("E5", "CP 12 [11,3] (430 × 187,5)", (0.045, 0.14, 0.43, 0.31)),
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
            dim(p2, ax, (xlo, ylo), (xhi, ylo), -26, f"L {xhi - xlo:g}mm (393,5 réel)", fs=5.3)
            d0 = poly[3][1] - poly[0][1]
            dim(p2, ax, (xlo, ylo), (xlo, yhi), -22, f"{d0:g}mm", fs=5.4, horiz=False)
            for vx in M.TQ1_VIS_X:
                y_mid = M.pi(vx, M.TQ1_VIS_Y_OFF)
                ax.add_patch(Circle((vx, -y_mid), 3.6, fc="#1f4fd8", ec="white", lw=0.4, zorder=5))
            p2.text(ax, (xlo + xhi) / 2 + 55, yhi + 16, f"TQ1 : {sub_}\nangle {ang}° / {angc}° · 4× 4×20 (Y=Π+{M.TQ1_VIS_Y_OFF:g})\nY0={poly[0][1]:.1f} → Y1={poly[1][1]:.1f}mm\n(haut : {poly[3][1]:.1f} → {poly[2][1]:.1f}mm)".replace(".", ","), fontsize=4.9, ha="center", va="bottom", bbox=dict(fc="#fbf8ec", ec="#d5ccb0", lw=0.4, pad=1.2))
        elif k == "E4":
            dim(p2, ax, (xlo, -250), (xhi, -250), -26, f"L {xhi - xlo:g} / 360mm arr.", fs=5.1)
            dim(p2, ax, (xlo, -250), (xlo, y_n0), -22, f"{250 - poly[0][1]:.1f}".replace(".", ","), fs=5.1, horiz=False)
            dim(p2, ax, (xhi, -250), (xhi, y_n1), 22, f"{250 - poly[1][1]:.1f}".replace(".", ","), fs=5.1, horiz=False)
            ax.add_patch(Rectangle((5, -363.7), 40, 113.7, fc="none", ec="#c0504d", lw=0.6, ls="--"))
            ax.add_patch(Rectangle((405, -363.7), 30, 113.7, fc="none", ec="#c0504d", lw=0.6, ls="--"))
            p2.text(ax, 25, -307, "40×\n113,7", fontsize=3.8, ha="center", va="center", color="#c0504d")
            p2.text(ax, 420, -307, "30×\n113,7", fontsize=3.6, ha="center", va="center", color="#c0504d")
            p2.text(ax, 220, -155, "E4 — CP 12 (11,3)\nbord nord Π+3 (X 5–435)\nlanguette 360mm\n(X 45–405, Y 250–363,7)", fontsize=4.9, ha="center", va="center", bbox=dict(fc="#fbf8ec", ec="none", pad=0.8))
        elif k == "E3":
            dim(p2, ax, (xlo, ylo), (xhi, ylo), -26, f"L {xhi - xlo:g}mm", fs=5.4)
            dim(p2, ax, (xlo, ylo), (xlo, y_n0), -22, f"{b[3] - poly[0][1]:.1f}".replace(".", ","), fs=5.1, horiz=False)
            dim(p2, ax, (xhi, ylo), (xhi, y_n1), 22, f"{b[3] - poly[1][1]:.1f}".replace(".", ","), fs=5.1, horiz=False)
            ax.add_patch(Rectangle((5, -265), 40, 15, fc="white", ec="#c0504d", lw=0.6, ls="--"))
            ax.add_patch(Rectangle((405, -265), 30, 15, fc="white", ec="#c0504d", lw=0.6, ls="--"))
            p2.text(ax, 25, -242, "40×15", fontsize=3.8, ha="center", va="bottom", color="#c0504d")
            p2.text(ax, 418, -242, "30×15", fontsize=3.8, ha="center", va="bottom", color="#c0504d")
            p2.text(ax, 220, -155, "E3 — CP 12 (11,3)\nbord nord Π+3 (X 5–435)\nencoches CL2 15mm\n(40×15 g. / 30×15 d.)", fontsize=4.9, ha="center", va="center", bbox=dict(fc="#fbf8ec", ec="none", pad=0.8))
        else:
            dim(p2, ax, (xlo, ylo), (xhi, ylo), -26, f"L {xhi - xlo:g}mm", fs=5.6)
            d0 = b[3] - poly[0][1]; d1 = b[3] - poly[1][1]
            dim(p2, ax, (xlo, ylo), (xlo, y_n0), -22, f"{d0:.1f}".replace(".", ","), fs=5.2, horiz=False)
            dim(p2, ax, (xhi, ylo), (xhi, y_n1), 22, f"{d1:.1f}".replace(".", ","), fs=5.2, horiz=False)
            p2.text(ax, (xlo + xhi) / 2, (ylo + yhi) / 2 - 8, f"{k} — {sub_}\nbord nord : nez + 3mm\nY={poly[0][1]:.1f} → {poly[1][1]:.1f}mm".replace(".", ","), fontsize=5.1, ha="center", va="center", bbox=dict(fc="#fbf8ec", ec="none", pad=0.9))
        # Repères d'orientation communs (évite coupe inversée à l'atelier)
        p2.text(ax, xlo, yhi + 12, f"mur X=0 ← · bord nord oblique ({ang}°)", fontsize=4.0, ha="left", va="bottom", color="#7a4e00", weight="bold")
        ax.set_xlim(xlo - 68, xhi + 68); ax.set_ylim(ylo - 58, yhi + (78 if k == "TQ1" else 36))
    p2.note("CONSEIL", f"Pente unique : {ang}° (complément {angc}°), mur X=0 à gauche / bord nord en haut (oblique). E3–E5 en CP 12 (11,3) X 5–435 : E3 enc. 40×15 g. / 30×15 d. ; E4 languette 360mm (B:4.3). TQ1 : 390 X / 393,5mm réel.")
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
    cx0, cx1, cy0, cy1 = M.EVIER["decoupe"]; ey0, ey1 = M.EVIER["egouttoir_y"]; R = M.EVIER["robinet"]
    a1.add_patch(Rectangle((cx0, -cy1), cx1 - cx0, cy1 - cy0, fc="white", ec="#c0504d", lw=0.9))
    a1.add_patch(Circle((R["x"], -R["y"]), R["percage"] / 2, fc="white", ec="#c0504d", lw=0.8))
    p3.text(a1, (cx0 + cx1) / 2, -(cy0 + cy1) / 2, f"Bac\n{cx1 - cx0:g}×{cy1 - cy0:g}\n(4× 3,5×16 tranche)", fontsize=4.8, ha="center", va="center", color="#c0504d")
    p3.text(a1, (cx0 + cx1) / 2, -(ey0 + ey1) / 2, "Paillasse à plat\n(silicone, 0 rainure U)", fontsize=4.6, ha="center", va="center", color="#1f4fd8")
    a1.annotate("Ø35 robinet\n(X 75, Y −661,5)", xy=(R["x"] + 16, -R["y"]), xytext=(190, 945), fontsize=4.3, color="#c0504d", weight="bold", ha="center",
                arrowprops=dict(arrowstyle="->", lw=0.6, color="#c0504d"))
    p3.text(a1, 525, -275, "PTa\n150×50", fontsize=4.4, ha="center", va="center", color="#222", weight="bold")
    p3.text(a1, 300, 886, "cloison SDB (Y −920)", fontsize=4.1, ha="center", va="center", color="#555")
    p3.text(a1, 225, 0, "PT+PTa\nCP Okoumé 18\n600×1220", fontsize=5.2, ha="center", va="center")
    dim(p3, a1, (0, 920), (600, 920), 65, "600", fs=5.3)
    dim(p3, a1, (450, -300), (600, -300), -55, "150", fs=5.1)
    dim(p3, a1, (600, -300), (600, 920), 70, "1220", fs=5.3, horiz=False)
    dim(p3, a1, (450, -300), (450, -250), -54, "50", fs=4.7, horiz=False)
    a1.set_xlim(-80, 740); a1.set_ylim(-410, 1060); a1.axis("off")
    # Colonne centrale : CL2 ajourée verticale (435 × 1527)
    a3 = p3.fig.add_axes((0.35, 0.16, 0.27, 0.70)); a3.set_aspect("equal", adjustable="box"); a3.axis("off")
    cl = M.PIECES["CL2"].box; fm2 = M.PIECES["FM2"].box
    a3.add_patch(Rectangle((cl[0], cl[4]), cl[1] - cl[0], cl[5] - cl[4], fc="#e6e6e6", ec="#000", lw=0.9))
    a3.add_patch(Rectangle((fm2[0], fm2[4]), fm2[1] - fm2[0], fm2[5] - fm2[4], fc="white", ec="#c0504d", lw=0.8, hatch="///"))
    a3.add_patch(Rectangle((45, 1110), 360, 204, fc="white", ec="#c0504d", lw=0.9, hatch="///"))
    a3.add_patch(Rectangle((45, 1332), 360, 192, fc="white", ec="#c0504d", lw=0.9, hatch="///"))
    a3.annotate("FM2\n27×70", xy=(27, 1010), xytext=(110, 1010), fontsize=4.2, color="#c0504d", weight="bold", ha="left", va="center",
                arrowprops=dict(arrowstyle="->", lw=0.55, color="#c0504d"))
    p3.text(a3, 225, 1212, "360 × 204\n(E3 en bas)", fontsize=4.8, ha="center", va="center", color="#c0504d", weight="bold", bbox=dict(fc="white", ec="none", pad=0.6))
    p3.text(a3, 225, 1428, "360 × 192\n(E4 en bas)", fontsize=4.8, ha="center", va="center", color="#c0504d", weight="bold", bbox=dict(fc="white", ec="none", pad=0.6))
    p3.text(a3, 217.5, 530, f"CL2 — CP 15\n{cl[1] - cl[0]:g} × {cl[5] - cl[4]:g}\nPleine Z 27–1110\nEntaille FM2 :\n27 × {fm2[5] - fm2[4]:g}mm\n(Z {fm2[4]:g}–{fm2[5]:g})\nØ10 aux 4 angles\ndes 2 fenêtres", fontsize=4.9, ha="center", va="center")
    p3.text(a3, 217.5, 1625, "45  |  360  |  30", fontsize=4.9, ha="center", va="bottom", color="#333", weight="bold")
    p3.text(a3, -15, 1420, "mur X=0", fontsize=4.0, color="#666", ha="right", va="center", rotation=90)
    dim(p3, a3, (0, 27), (435, 27), -75, "435", fs=5.2)
    dim(p3, a3, (435, 27), (435, 1554), 75, f"{cl[5] - cl[4]:g}", fs=5.2, horiz=False)
    dim(p3, a3, (0, 27), (0, 1110), -65, "1083", fs=4.9, horiz=False)
    dim(p3, a3, (0, 1110), (0, 1314), -65, "204", fs=4.8, horiz=False)
    dim(p3, a3, (0, 1332), (0, 1524), -65, "192", fs=4.8, horiz=False)
    a3.set_xlim(-155, 595); a3.set_ylim(-110, 1710)
    # Colonne droite haut : PS (plancher penderie/tiroirs)
    a2 = p3.fig.add_axes((0.65, 0.52, 0.31, 0.34)); a2.set_aspect("equal", adjustable="box"); a2.axis("off")
    ps = M.PIECES["PS"].box; a2.add_patch(Rectangle((ps[0], -ps[3]), ps[1] - ps[0], ps[3] - ps[2], fc="#e6e6e6", ec="#000", lw=0.9))
    a2.add_patch(Rectangle((0, -850), 27, 45, fc="white", ec="#c0504d", lw=0.7, ls="--"))
    a2.annotate("FM3 (27×45\nsi Y 850)", xy=(27, -828), xytext=(125, -860), fontsize=4.2, color="#c0504d", weight="bold", ha="left", va="center",
                arrowprops=dict(arrowstyle="->", lw=0.55, color="#c0504d"))
    p3.text(a2, 217.5, -535, f"PS — CP 12 (11,3)\n{ps[1] - ps[0]:g} × {ps[3] - ps[2]:g}mm\nÉchancrure FM3 :\n27 × 45mm (si Y 850)", fontsize=5.1, ha="center", va="center")
    dim(p3, a2, (0, -805), (435, -805), -85, "435", fs=5.2)
    dim(p3, a2, (435, -805), (435, -265), 65, "540", fs=5.2, horiz=False)
    a2.set_xlim(-60, 565); a2.set_ylim(-940, -210)
    # Colonne droite bas : E4 (languette 360mm arrière Y 250-363,7)
    a4 = p3.fig.add_axes((0.65, 0.16, 0.31, 0.32)); a4.set_aspect("equal", adjustable="box"); a4.axis("off")
    pts_e4 = [(x, -y) for x, y in lib.e_poly("E4")]
    a4.add_patch(Polygon(pts_e4, fc="#e6e6e6", ec="#000", lw=0.9))
    a4.add_patch(Rectangle((5, -363.7), 40, 113.7, fc="white", ec="#c0504d", lw=0.7, ls="--"))
    a4.add_patch(Rectangle((405, -363.7), 30, 113.7, fc="white", ec="#c0504d", lw=0.7, ls="--"))
    p3.text(a4, 25, -307, "40", fontsize=4.2, ha="center", va="center", color="#c0504d", weight="bold")
    p3.text(a4, 420, -307, "30", fontsize=4.2, ha="center", va="center", color="#c0504d", weight="bold")
    p3.text(a4, 220, -155, "E4 — CP 12 (11,3)\nAvant 430mm (X 5–435, Π+3)\nArrière 360mm (X 45–405)\nDécoupes 40×113,7 g. / 30×113,7 d.", fontsize=4.7, ha="center", va="center")
    p3.text(a4, 5, 14, "mur X=0 ← · bord nord oblique (7,68°)", fontsize=4.0, ha="left", va="bottom", color="#7a4e00", weight="bold")
    dim(p3, a4, (45, -363.7), (405, -363.7), -42, "360", fs=5.1)
    dim(p3, a4, (5, -250), (5, -M.pi(5, 3)), -45, f"{250 - M.pi(5, 3):.0f}", fs=4.9, horiz=False)
    dim(p3, a4, (435, -363.7), (435, -250), 45, "113,7", fs=4.9, horiz=False)
    a4.set_xlim(-95, 540); a4.set_ylim(-440, 42)
    p3.note("INFO", "CL2 : Ø10mm aux angles des 2 fenêtres 360mm. E4 : découpes 40×113,7 g. / 30×113,7 d. ; E3 : encoches 40×15 g. / 30×15 d. (B:4.2).\nOption simplifiée : arrêter E3/E4 à CL2 (Y 250) supprime fenêtres CL2, encoches E3, languette E4 et Ta15/Ta16 (profondeur −10 cm).")
    return [p3]

@chap("B:4.4", "Atelier : détails d'assemblage et fiche tiroir éclatée")
def c44b(n):
    from matplotlib.patches import Circle
    # ---- Page 1/2 : PTa↔M4 + baguette chêne 12×15 (P5), TQ1+PL1/PL2 soudés définitifs (soudeur pro)
    p4 = Page("Atelier B:4.4 (1/2) : PTa/M4, baguette chêne 12×15 et soudure TQ1", "B:4.4", n,
              sub="Zoom W1/W2 (17°) + baguette chêne arrondie (P5) et ensemble soudé définitif TQ1+PL1/PL2")
    # Zoom W1/W2 + baguette chêne 12×15
    z1 = p4.fig.add_axes((0.045, 0.20, 0.34, 0.64)); z1.set_aspect("equal", adjustable="box"); z1.axis("off")
    z1.add_patch(Rectangle((250, 882), 50, 18, fc="#c7c9cf", ec="#000", lw=0.8))   # PTa Y 250..300 Z 882..900
    z1.add_patch(Rectangle((300, 879), 65, 21, fc="#d9d0bd", ec="#000", lw=0.8))   # M4 Y 300.. Z 879..900
    z1.add_patch(Rectangle((311.3, 861), 18, 18, fc="#c9b48a", ec="#000", lw=0.7))   # Ta14 derrière J14n
    z1.add_patch(Rectangle((300, 815), 11.3, 64, fc="#dfc596", ec="#000", lw=0.7))    # J14n (haut)
    # Baguette chêne 12×15 mm arrondie (P5) à Y 300 (288–300, Z 900–915)
    z1.add_patch(Rectangle((288, 900), 12, 15, fc="#b8864b", ec="#3d270c", lw=0.9, zorder=4))
    z1.plot([280, 327.8], [900, 885.4], color="#e0218a", lw=1.6, zorder=5)
    z1.plot([280], [900], marker="|", ms=5, color="#e0218a", zorder=5)
    z1.text(269, 907, "PTa (18)", fontsize=5.8, ha="center", va="bottom")
    z1.text(333, 907, "M4 (21)", fontsize=5.8, ha="center", va="bottom")
    z1.text(320.3, 870, "Ta14", fontsize=5.0, ha="center", va="center")
    z1.text(297, 845, "J14n (11,3)", fontsize=4.6, ha="right", va="center")
    z1.annotate("Baguette chêne\n12×15 arrondie\n(Y 300, X 450–600)", xy=(294, 915), xytext=(255, 938),
                fontsize=4.9, color="#5c3a12", weight="bold", ha="center",
                arrowprops=dict(arrowstyle="->", lw=0.6, color="#5c3a12", shrinkA=1, shrinkB=0),
                bbox=dict(fc="#fff8ee", ec="#b8864b", lw=0.45, pad=0.7), zorder=6)
    z1.annotate("W1/W2 (17°)\n4×50 + PU", xy=(314, 889.6), xytext=(348, 862),
                fontsize=4.6, color="#b0156a", weight="bold", ha="center",
                arrowprops=dict(arrowstyle="->", lw=0.6, color="#e0218a", shrinkA=1, shrinkB=0),
                bbox=dict(fc="#fff5fa", ec="#e0218a", lw=0.45, pad=0.6), zorder=6)
    p4.text(z1, 260, 874, "← cuisine", fontsize=4.2, color="#666", ha="center")
    p4.text(z1, 355, 874, "salon →", fontsize=4.2, color="#666", ha="center")
    p4.text(z1, 305, 825, "W1/W2 : 4×50 à ≈ 17° (de l'horiz.)\nY 280 → 328 ; pointe Z 885\nmarge 6,4mm sous M4 + colle PU (V3)", fontsize=5.2, ha="center", va="top")
    z1.set_xlim(225, 385); z1.set_ylim(800, 960)
    # Ensemble soudé définitif TQ1 + PL1/PL2
    z2 = p4.fig.add_axes((0.43, 0.20, 0.28, 0.64)); z2.set_aspect("equal", adjustable="box"); z2.axis("off")
    z2.add_patch(Rectangle((0, 0), 40, 260, fc="#c5c5c5", ec="#000", lw=0.9))
    z2.add_patch(Rectangle((-5, -1), 50, 40, fc="#8f8f8f", ec="#000", lw=0.9, zorder=1))
    for zv in [z - 1740 for z in M.PL_VIS_Z]:
        z2.add_patch(Circle((20, zv), 2.75, fc="white", ec="#c0504d", lw=0.9))
    z2.plot([0, 40], [2, 2], color="#d62728", lw=2.0, zorder=4)
    z2.plot([0, 40], [39, 39], color="#d62728", lw=1.2, ls="--", zorder=4)
    z2.plot([-15, 55], [60, 60], color="#333", lw=0.7, ls="--")
    dim(p4, z2, (-18, 0), (-18, 260), 0, "260", fs=4.9, horiz=False)
    dim(p4, z2, (0, 266), (40, 266), 0, "40", fs=4.8)
    z2.annotate("2× Ø5,5\n(vis S1 5×30)", xy=(22, 237), xytext=(80, 237), fontsize=4.5, color="#c0504d", weight="bold", ha="left", va="center",
                arrowprops=dict(arrowstyle="->", lw=0.55, color="#c0504d"))
    z2.annotate("cordons soudure\ngorge 3 mm (B:4.5)", xy=(40, 2), xytext=(82, -8), fontsize=4.3, color="#b01515", weight="bold", ha="left", va="center",
                arrowprops=dict(arrowstyle="->", lw=0.55, color="#d62728"))
    p4.text(z2, 20, 280, "PL1 / PL2 (40×3, L 260)\nSOUDÉES SUR TQ1\n(soudure définitive — pro)", fontsize=5.1, ha="center", va="bottom", color="#1a5e2a", weight="bold")
    p4.text(z2, 50, 22, "Cornière TQ1\n40×40×3 (soudée)\n0 débord X", fontsize=4.7, ha="left", va="center")
    p4.text(z2, 58, 60, "haut M8 (Z 1800)", fontsize=4.5, ha="left", va="center", color="#333")
    p4.text(z2, 50, 120, "S1 : Z 1934–2016\n(vis 1965 / 1990)", fontsize=4.4, ha="left", va="center", color="#555")
    z2.set_xlim(-38, 150); z2.set_ylim(-24, 322)
    # Synthèse P5 / P11 / P4
    b_sum = p4.fig.add_axes((0.74, 0.24, 0.23, 0.56)); b_sum.set_xlim(0, 1); b_sum.set_ylim(0, 1); b_sum.axis("off")
    b_sum.add_patch(Rectangle((0, 0), 1, 1, fc="#f6f7f9", ec="#555", lw=0.7))
    p4.sec(b_sum, 0.06, 0.91, "Décisions validées", fs=7.2)
    notes_s = [
        ("P5 — Butée", "Baguette chêne 12×15mm arrondie (R 2–3), collée Y 300 (X 450–600, Z 900)."),
        ("P5 — Finition", "Vitrificateur escalier mat antidérapant R10 (2–3 couches, ~0,5 L) + chanfrein R 2mm."),
        ("P11 — Soudure", "PL1/PL2 L 260 soudées sur TQ1 (pro) ; 4× 5×30 TX25 dans S1 Z 1965/1990."),
        ("P4 — Capots (V5)", "2 capots U CP 12 amovibles (65×200×15,3 + barre Z 1840) — accès vis S1 libre."),
        ("P6/P7 — Tiroirs", "Fiche complète et vue éclatée 5 faces en page suivante (B:4.4 p.2)."),
    ]
    yy = 0.78
    for tit, txt in notes_s:
        p4.text(b_sum, 0.06, yy, tit, fontsize=6.0, weight="bold", color="#1d2d44", va="top")
        p4.text(b_sum, 0.06, yy - 0.055, "\n".join(lib.textwrap.wrap(txt, 33)), fontsize=5.35, color="#333", va="top", linespacing=1.28)
        yy -= 0.165
    p4.note("INFO", "PL1/PL2 soudées définitivement sur TQ1 (B:4.5 ; soudeur pro). W1/W2 : biais 17° + PU retenu (P11-5b). FM3 45 mm + EQ1–EQ4 retenu (P11-5c). Voir page 2/2 pour l'éclaté complet des tiroirs CT1–CT3.")

    # ---- Page 2/2 : Fiche tiroir complète — Vue éclatée 5 faces (P6 Option B, coulisses directes sur J5+J6)
    p42 = Page("Atelier B:4.4 (2/2) : Fiche tiroir complète — vue éclatée CT1–CT3", "B:4.4", n + 1,
               sub="Caisses 5 faces CP 12 (11,3) + fond CP 5 (P6 Option B) et coulisses 500mm 45kg directes sur J5+J6 continue (0 éclisse)")
    _ct = M.PIECES["CT1"].box; _open = M.PIECES["CM3"].box[0] - M.PIECES["J5"].box[1]
    _cw = _ct[1] - _ct[0]; _gl = _ct[0] - M.PIECES["J5"].box[1]; _gr = M.PIECES["CM3"].box[0] - _ct[1]
    _f = lambda v: f"{v:g}".replace(".", ",")

    # Gauche : Vue éclatée axonométrique des 5 faces + façade T + coulisses (sans éclisses)
    ae = p42.fig.add_axes((0.04, 0.16, 0.56, 0.72)); ae.set_aspect("equal", adjustable="box"); ae.axis("off")
    def _pr(x, y, z):
        return (x * 0.88 + y * 0.52, z * 0.92 + y * 0.28 - x * 0.22)
    def _box3(ax_, x0, y0, z0, dx, dy, dz, fc, ec="#222", lw=0.75, alpha=0.95, zorder=2):
        pts = lambda L: [_pr(*q) for q in L]
        ax_.add_patch(Polygon(pts([(x0, y0, z0), (x0 + dx, y0, z0), (x0 + dx, y0, z0 + dz), (x0, y0, z0 + dz)]), fc=fc, ec=ec, lw=lw, alpha=alpha, zorder=zorder))
        ax_.add_patch(Polygon(pts([(x0 + dx, y0, z0), (x0 + dx, y0 + dy, z0), (x0 + dx, y0 + dy, z0 + dz), (x0 + dx, y0, z0 + dz)]), fc=iso.shade(fc, 0.82), ec=ec, lw=lw, alpha=alpha, zorder=zorder))
        ax_.add_patch(Polygon(pts([(x0, y0, z0 + dz), (x0 + dx, y0, z0 + dz), (x0 + dx, y0 + dy, z0 + dz), (x0, y0 + dy, z0 + dz)]), fc=iso.shade(fc, 1.0), ec=ec, lw=lw, alpha=alpha, zorder=zorder))

    _w, _d, _h, _e, _ef = 362.7, 500.0, 175.0, 11.3, 15.0
    _wi = _w - 2 * _e
    _box3(ae, 0, 0, -110, _w, _d, 5, "#cfa968", zorder=1.5)
    _box3(ae, _e, _d + 115, 0, _wi, _e, _h, "#d8c39b", zorder=2.0)
    _box3(ae, -115, 0, 0, _e, _d, _h, "#dfc596", zorder=2.5)
    # Coulisse gauche (directement contre J5+J6 unique)
    _box3(ae, -205, 0, 62, 12.7, _d, 45, "#a0a6ad", ec="#333", zorder=2.4)
    _box3(ae, _e, -95, 5, _wi, _e, _h - 5, "#e6d1a8", ec="#1f4fd8", lw=0.95, zorder=3.5)
    _box3(ae, _w + 100, 0, 0, _e, _d, _h, "#dfc596", zorder=3.0)
    _box3(ae, _w + 190, 0, 62, 12.7, _d, 45, "#a0a6ad", ec="#333", zorder=3.2)
    _box3(ae, -11, -210, -10, 384.7, _ef, 215, "#e9d1a3", ec="#111", lw=0.95, zorder=4.2)

    for (p0, p1, col_) in (
        ((_e, -195, 65), (_e, -95, 65), "#1f4fd8"),
        ((_w - _e, -195, 65), (_w - _e, -95, 65), "#1f4fd8"),
        ((_e, -84, 65), (-104, 15, 65), "#555"),
        ((_w - _e, -84, 65), (_w + 100, 15, 65), "#555"),
        ((_w / 2, _d, 80), (_w / 2, _d + 115, 80), "#555"),
        ((_w / 2, _d / 2, -105), (_w / 2, _d / 2, 0), "#c0504d"),
        ((-192, 250, 87.5), (-115, 250, 87.5), "#444"),
        ((_w + 111, 250, 87.5), (_w + 190, 250, 87.5), "#444"),
    ):
        a0, a1 = _pr(*p0), _pr(*p1)
        ae.plot([a0[0], a1[0]], [a0[1], a1[1]], color=col_, lw=0.6, ls="--", zorder=1.2)

    lbls_e = [
        ("Façade T1–T3 (CP 15)\n384,7 × 215 (T3: 185)", _pr(100, -205, 180), (-185, -315), "#111"),
        ("Avant plein CP 12 (P6)\n340,1 × 170 (T3: 140)\n4× 3,5×20 → façade", _pr(180, -90, 180), (15, -265), "#1f4fd8"),
        ("Fond CP marine 5\n500 × 362,7 (6× 3,5×20)", _pr(220, 260, -105), (410, -255), "#8c5a2b"),
        ("Arrière CP 12\n340,1 × 175 (T3: 145)", _pr(180, 620, 180), (470, 385), "#333"),
        ("Flanc gauche CP 12\n500 × 175 (T3: 145)", _pr(-110, 380, 180), (-150, 330), "#333"),
        ("Flanc droit CP 12\n+ 4× 3,5×25 / bout", _pr(470, 320, 180), (630, 125), "#333"),
        ("Coulisses 500mm 45kg\nép. 12,7 · H 45 · vis 3,5×10", _pr(560, 260, 85), (640, -110), "#444"),
        ("Coulisse gauche\ndirecte sur J5+J6 continue\n(0 éclisse, vis 3,5×10)", _pr(-200, 300, 100), (-370, 120), "#1a5e2a"),
    ]
    for txt, xy, xytext, col_ in lbls_e:
        ae.annotate(txt, xy=xy, xytext=xytext, fontsize=4.85, color=col_, weight="bold", ha="center", va="center",
                    arrowprops=dict(arrowstyle="->", lw=0.6, color=col_, shrinkA=2, shrinkB=0),
                    bbox=dict(fc="white", ec=col_, lw=0.4, pad=0.9), zorder=8)
    p42.text(ae, 0.5, 1.01, "Vue éclatée axonométrique — caisse 5 faces CT1–CT3 + coulisses directes sur J5+J6", transform=ae.transAxes, ha="center", fontsize=6.9, weight="bold")
    ae.set_xlim(-540, 800); ae.set_ylim(-390, 460)

    # Droite haut : vue de face (jeux 13,0/13,0, face continue J5+J6 + CM3)
    z3 = p42.fig.add_axes((0.635, 0.62, 0.33, 0.25)); z3.set_aspect("equal", adjustable="box"); z3.axis("off")
    z3.add_patch(Rectangle((-15, 0), 15, 180, fc="#d6d6d6", ec="#222", lw=0.8))           # Joue unique J5+J6 (CP 15)
    z3.add_patch(Rectangle((_open, 0), 11.3, 180, fc="#d6d6d6", ec="#222", lw=0.8))        # CM3 (CP 12 [11,3])
    z3.add_patch(Rectangle((0, 0), _open, 180, fc="#fafafa", ec="#666", lw=0.7, ls="--"))
    z3.add_patch(Rectangle((_gl, 5), _cw, 170, fc="#e6e6e6", ec="#000", lw=0.9))
    z3.add_patch(Rectangle((_gl, 0), _cw, 5, fc="#cfa968", ec="#000", lw=0.6))
    z3.add_patch(Rectangle((0, 62), 12.7, 45, fc="#bbb", ec="#333", lw=0.5))
    z3.add_patch(Rectangle((_open - 12.7, 62), 12.7, 45, fc="#bbb", ec="#333", lw=0.5))
    p42.text(z3, -7.5, 90, "J5+J6 (15)", fontsize=3.9, ha="center", va="center", rotation=90, weight="bold")
    p42.text(z3, _open + 5.65, 90, "CM3 (11,3)", fontsize=3.7, ha="center", va="center", rotation=90, weight="bold")
    p42.text(z3, _open / 2, 193, f"Face : J5+J6 → CM3 = {_f(_open)}mm (face gauche continue)", fontsize=5.0, ha="center", va="bottom", weight="bold")
    p42.text(z3, _open / 2, 95, f"Caisse {_f(_cw)}mm · Jeu {_f(_gl)}/{_f(_gr)}mm\ncoulisse 45kg ép. 12,7mm", fontsize=4.8, ha="center", va="center")
    z3.set_xlim(-35, 420); z3.set_ylim(-15, 222)

    z4 = p42.fig.add_axes((0.635, 0.36, 0.33, 0.24)); z4.set_aspect("equal", adjustable="box"); z4.axis("off")
    z4.add_patch(Rectangle((0, 5), 500, 170, fc="#efefef", ec="#222", lw=0.8))
    z4.add_patch(Rectangle((0, 5), 11.3, 170, fc="#d2d2d2", ec="#222", lw=0.7))
    z4.add_patch(Rectangle((488.7, 5), 11.3, 170, fc="#e6d1a8", ec="#1f4fd8", lw=0.85))
    z4.add_patch(Rectangle((0, 0), 500, 5, fc="#cfa968", ec="#000", lw=0.8))
    z4.add_patch(Rectangle((500, -10), 15, 200, fc="#dfc596", ec="#000", lw=0.9))
    z4.add_patch(Rectangle((0, 62), 500, 45, fc="#bbb", ec="#333", lw=0.5, alpha=0.8))
    for xv in (60, 250, 440):
        z4.plot([xv, xv], [-2, 18], color="#c0504d", lw=1.2, zorder=5)
    for zv in (55, 130):
        z4.plot([488.7, 508.7], [zv, zv], color="#1f4fd8", lw=1.3, zorder=5)
    p42.text(z4, 250, 198, "Coupe Y–Z tiroir (prof. caisse 500 mm)", fontsize=5.2, ha="center", va="bottom", weight="bold")
    p42.text(z4, 240, 128, "Coulisse 500mm 45kg (vis 3,5×10)", fontsize=4.5, ha="center", va="center")
    p42.text(z4, 240, -18, "Fond CP 5 : 6× 3,5×20 dessous + D3", fontsize=4.5, ha="center", va="top", color="#c0504d", weight="bold")
    p42.text(z4, 480, 155, "Avant plein\n4× 3,5×20\n(prise 8,7)", fontsize=4.3, ha="right", va="center", color="#1f4fd8", weight="bold")
    p42.text(z4, 18, 155, "Arr.\n11,3", fontsize=4.1, ha="left", va="center", color="#333", weight="bold")
    p42.text(z4, 522, 95, "Faç.\n15", fontsize=4.1, ha="left", va="center", color="#333", weight="bold")
    z4.set_xlim(-22, 558); z4.set_ylim(-50, 228)

    tb = p42.fig.add_axes((0.625, 0.13, 0.345, 0.21)); tb.set_xlim(0, 1); tb.set_ylim(0, 1); tb.axis("off")
    tb.add_patch(Rectangle((0, 0), 1, 1, fc="#f6f7f9", ec="#555", lw=0.6))
    p42.sec(tb, 0.03, 0.90, "Dimensions & montage simplifié", fs=6.5)
    trows = [
        ("CT1/CT2 (Z 40–215 / 258–433)", "fl. 500×175 · arr. 340,1×175 · av. 340,1×170 · fd 500×362,7"),
        ("CT3 (Z 476–621, jeu Tv1 = 6mm)", "fl. 500×145 · arr. 340,1×145 · av. 340,1×140 · fd 500×362,7"),
        ("Coulisses (directes)", "J5+J6 unique CP 15 continue : vissage direct sans éclisse"),
        ("Visserie / tiroir (colle D3)", "fl.-arr./av. 8× 3,5×25 · fd 6× 3,5×20 · faç. 4× 3,5×20 · coul. 12× 3,5×10"),
        ("Séquence simplifiée", "2.2 essai chute CP 12 [11,3] + caisses (avant-trou Ø2) + coulisses à plat → 6.1 → 11.1"),
    ]
    yy = 0.80
    for k_, v_ in trows:
        p42.text(tb, 0.03, yy, k_, fontsize=4.7, weight="bold", color="#1d2d44", va="top")
        p42.text(tb, 0.03, yy - 0.062, v_, fontsize=4.45, color="#333", va="top")
        yy -= 0.148
    p42.note("INFO", "Façades T1–T3 (CP 15) vissées 3,5×20 depuis l'intérieur de l'avant plein CP 12 (11,3 mm) : prise nette 8,7 mm, zéro débouchage. Joue unique J5+J6 = zéro joint sous coulisses, vissage à plat en atelier (2.2).")
    return [p4, p42]

@chap("B:4.5", "Atelier : cornière TQ1, PL1/PL2 et E5")
def c45b(n):
    from matplotlib.patches import Circle
    # ---- Cornière acier TQ1 40×40×3 + M8 + PL1/PL2 + dégagement au-dessus de E5 (vue cuisine NORD)
    p5 = Page("Atelier B:4.5 : Cornière acier TQ1 + PL1/PL2 + M8 (vue cuisine)", "B:4.5", n,
              sub="Vue NORD depuis la cuisine (mur à droite) et coupe de profil EST — dégagement libre au-dessus d'E5")
    m8 = M.PIECES["M8"].box; tq1 = M.PIECES["TQ1"].box; pl1 = M.PIECES["PL1"].box; pl2 = M.PIECES["PL2"].box
    e5 = M.PIECES["E5"].box; ta5 = M.PIECES["Ta5"].box; ta6 = M.PIECES["Ta6"].box
    s1z0, s1z1 = M.MEZZANINE["S1_z"]; pz0, pz1 = M.MEZZANINE["plancher_z"]
    gap_tq = tq1[4] - e5[5]   # 1739 - 1565.3 = 173.7 mm
    gap_m8 = m8[4] - e5[5]    # 1779 - 1565.3 = 213.7 mm

    # Gauche : vraie vue NORD (depuis la cuisine, axe horizontal -X : mur X=0 à droite)
    an = p5.fig.add_axes((0.06, 0.16, 0.50, 0.70)); an.set_aspect("equal", adjustable="box")
    # Mur à droite (X < 0 => h > 0)
    an.add_patch(Rectangle((0, 1460), 35, 620, fc="#e2e2e2", ec="#666", lw=0.6, hatch="//", zorder=0.5))
    # Mezzanine + S1 (derrière/au-dessus)
    an.add_patch(Rectangle((-490, pz0), 490, pz1 - pz0, fc="#d6d6d6", ec="#555", lw=0.6, hatch="\\\\", zorder=1.0))
    an.add_patch(Rectangle((-490, s1z0), 490, s1z1 - s1z0, fc="#c2c2c2", ec="#444", lw=0.7, zorder=1.5))
    # J10h (joue murale haute X 0–5, CP marine 5) et CM8 (au fond, X 5–435, 430mm, CP 12 [11,3])
    j10h = M.PIECES["J10h"].box
    an.add_patch(Rectangle((-j10h[1], j10h[4]), j10h[1] - j10h[0], j10h[5] - j10h[4], fc="#dfc596", ec="#222", lw=0.8, zorder=2.8))
    an.add_patch(Rectangle((-435, 1565.3), 430, 213.7, fc="#f2f2f2", ec="#999", lw=0.5, ls=":", zorder=1.2))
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
        # 2 vis 5×30 dans S1
        pxc = -(plb[0] + plb[1]) / 2
        for zv in M.PL_VIS_Z:
            an.add_patch(Circle((pxc, zv), 3.2, fc="white", ec="#c0504d", lw=0.9, zorder=4.8))
        p5.text(an, pxc, 1865, plk, fontsize=5.8, ha="center", va="center", weight="bold",
                bbox=dict(fc="white", ec="#333", lw=0.4, pad=0.8), zorder=5)
    # 4 vis 4×20 vers le haut (TQ1 -> M8, prise 17mm, marge 4mm)
    for vx in M.TQ1_VIS_X:
        an.plot([-vx, -vx], [1772, 1796], color="#1f4fd8", lw=1.3, zorder=4.7)
        an.plot([-vx], [1772], marker="^", ms=3.2, color="#1f4fd8", zorder=4.7)
    # Repères pièces
    p5.text(an, -235, 1789.5, "M8 (bouleau 21)", fontsize=5.3, ha="center", va="center", weight="bold",
            bbox=dict(fc="#e9d1a3", ec="none", pad=0.5), zorder=5.2)
    p5.text(an, -225, 1759, "TQ1 : cornière acier 40×40×3", fontsize=5.5, ha="center", va="center", color="white", weight="bold", zorder=5)
    p5.text(an, -220, 1559, "E5 (étagère haut, CP 12 [11,3] — 430mm)", fontsize=5.1, ha="center", va="center", zorder=5)
    p5.text(an, -225, 1975, "S1 (nez mezz.)", fontsize=5.8, ha="center", va="center", weight="bold", zorder=5)
    p5.text(an, -225, (pz0 + pz1) / 2, "plancher mezzanine", fontsize=4.3, ha="center", va="center", color="#444", zorder=3,
            bbox=dict(fc="#f0f0f0", ec="none", alpha=0.88, pad=0.6))
    p5.text(an, -(ta5[0] + ta5[1]) / 2, ta5[4] - 10, "Ta5", fontsize=4.3, ha="center", va="top", color="#5c3a12", weight="bold")
    p5.text(an, -(ta6[0] + ta6[1]) / 2, ta6[4] - 10, "Ta6", fontsize=4.3, ha="center", va="top", color="#5c3a12", weight="bold")
    p5.text(an, -220, 1650, "CM8 (CP 12 [11,3])\n430mm, fond", fontsize=4.9, ha="center", va="center", color="#666", zorder=2)
    an.annotate("J10h", xy=(-2.5, 1655), xytext=(-26, 1618), fontsize=4.4, color="#222", weight="bold", ha="right", va="center",
                arrowprops=dict(arrowstyle="->", lw=0.5, color="#333"), zorder=5)
    p5.text(an, 20, 1660, "mur\nX=0", fontsize=5.0, ha="center", va="center", rotation=90, color="#444")
    # Cotes de dégagement libre au-dessus d'E5 (le point clé pour Henri !)
    dim(p5, an, (-458, e5[5]), (-458, tq1[4]), 0, f"{gap_tq:g} mm".replace(".", ","), fs=6.2, horiz=False)
    dim(p5, an, (-515, e5[5]), (-515, m8[4]), 0, f"{gap_m8:g} mm".replace(".", ","), fs=5.9, horiz=False)
    dim(p5, an, (-tq1[1], 1715), (-tq1[0], 1715), 0, "390", fs=5.3)
    an.annotate("cordons soudure", xy=(-375, 1741), xytext=(-260, 1698), fontsize=4.2, color="#b01515", weight="bold", ha="center", va="center",
                arrowprops=dict(arrowstyle="->", lw=0.5, color="#d62728"), zorder=6)
    ticks(an, [-450, -415, -375, -280, -190, -100, -75, -35, 0], [1536, 1565.3, 1739, 1779, 1800, 1934, 2000, 2030],
          "−X (mm) : mur à droite", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    lib.positions(an, [-450, -415, -375, -75, -35, 0], [1554, 1565.3, 1739, 1779, 1800, 1934, 2000, 2016], fx=lambda v: f"{-v:g}", tol=18, tolx=24)
    an.set_xlim(-555, 55); an.set_ylim(1460, 2085)
    p5.text(an, 0.5, 1.02, "vue NORD depuis la cuisine (X 0–450, mur à droite)", transform=an.transAxes, ha="center", fontsize=6.9, weight="bold")
    p5.triad(an, None, [(-1, 0, "X"), (0, 1, "Z")], 0, cote="gauche")

    # Droite : coupe de profil perpendiculaire à TQ1 (salon à gauche, cuisine/mezzanine à droite)
    ap = p5.fig.add_axes((0.60, 0.16, 0.21, 0.70)); ap.set_aspect("equal", adjustable="box")
    # S1 (35mm) + plancher mezzanine côté droit (cuisine)
    ap.add_patch(Rectangle((0, pz0), 65, pz1 - pz0, fc="#d6d6d6", ec="#555", lw=0.6, hatch="\\\\", zorder=1.0))
    ap.add_patch(Rectangle((0, s1z0), 35, s1z1 - s1z0, fc="#c2c2c2", ec="#444", lw=0.7, zorder=1.5))
    # PL1/PL2 (3mm, canal Y=0..3 => h=-3..0, L 260 mm Z 1740..2000)
    ap.add_patch(Rectangle((-3, pl1[4]), 3, pl1[5] - pl1[4], fc="#aeb5bc", ec="#111", lw=0.9, zorder=3.8))
    # Vis 5×30 horizontales dans S1
    for zv in M.PL_VIS_Z:
        ap.plot([-4, 27], [zv, zv], color="#c0504d", lw=1.3, zorder=4.5)
    # Vrai profil en L (40×40×3) de la cornière acier TQ1 soudée contre PL1/PL2
    l_pts = [(-3, 1739), (-6, 1739), (-6, 1776), (-43, 1776), (-43, 1779), (-3, 1779)]
    ap.add_patch(Polygon(l_pts, fc="#6f767d", ec="#111", lw=0.95, zorder=4.0))
    # Cordon de soudure rouge
    ap.add_patch(Circle((-3.2, 1740.5), 2.4, fc="#d62728", ec="#800", lw=0.5, zorder=4.8))
    ap.add_patch(Circle((-3.2, 1777.5), 2.0, fc="#d62728", ec="#800", lw=0.5, zorder=4.8))
    # M8 au-dessus (Y=3..187 => tronquée à -120)
    ap.add_patch(Rectangle((-120, 1779), 117, 21, fc="#e9d1a3", ec="#111", lw=0.9, zorder=3.2))
    # Vis 4×20 vers le haut à travers l'aile horizontale de TQ1 (axe Π+21,5, soit 18,5mm de PL1/PL2 ; prise 17mm dans M8)
    ap.plot([-M.TQ1_VIS_Y_OFF, -M.TQ1_VIS_Y_OFF], [1774, 1796], color="#1f4fd8", lw=1.4, zorder=4.6)
    ap.plot([-M.TQ1_VIS_Y_OFF], [1774], marker="^", ms=3.2, color="#1f4fd8", zorder=4.6)
    # Étagère E5 en dessous
    ap.add_patch(Rectangle((-120, 1554), 117, 11.3, fc="#dfc596", ec="#222", lw=0.9, zorder=3.0))
    # Cotes verticales 40, 173,7 et 213,7
    dim(p5, ap, (-56, 1739), (-56, 1779), 0, "40", fs=5.2, horiz=False)
    dim(p5, ap, (-86, 1565.3), (-86, 1739), 0, f"{gap_tq:g}".replace(".", ","), fs=5.8, horiz=False)
    dim(p5, ap, (-110, 1565.3), (-110, 1779), 0, f"{gap_m8:g}".replace(".", ","), fs=5.4, horiz=False)
    p5.text(ap, -60, 1812, "M8 (21)", fontsize=5.2, ha="center", va="bottom", weight="bold")
    p5.text(ap, -M.TQ1_VIS_Y_OFF, 1806, f"4×20\n(Π+{M.TQ1_VIS_Y_OFF:g})".replace(".", ","), fontsize=3.8, ha="center", va="bottom", color="#1f4fd8", weight="bold")
    p5.text(ap, -25, 1720, "TQ1\nL 40×40×3", fontsize=4.8, ha="center", va="top", color="#333", weight="bold")
    p5.text(ap, -22, 1890, "PL1/PL2\n(3mm)", fontsize=4.9, ha="right", va="center", weight="bold")
    p5.text(ap, 18, 1945, "S1", fontsize=4.9, ha="center", va="center", weight="bold")
    p5.text(ap, 39, 1978, "5×30", fontsize=3.9, ha="left", va="center", color="#c0504d", weight="bold")
    p5.text(ap, 32, 2024, "plancher", fontsize=3.9, ha="center", va="bottom", color="#444",
            bbox=dict(fc="white", ec="none", alpha=0.88, pad=0.4))
    p5.text(ap, -60, 1538, "E5 (11,3)", fontsize=5.2, ha="center", va="top", weight="bold")
    ap.set_xlim(-132, 72); ap.set_ylim(1460, 2085)
    ap.set_xticks([-43, 0, 35]); ap.set_xticklabels(["43", "0", "−35"], fontsize=5.0)
    ap.set_yticks([1554, 1565.3, 1739, 1779, 1800, 1934, 2016]); ap.set_yticklabels(["1554", "1565,3", "1739", "1779", "1800", "1934", "2016"], fontsize=5.0)
    ap.set_xlabel("Y' (mm) : escalier ← | → cuisine", fontsize=5.5)
    p5.text(ap, 0.5, 1.02, "coupe de profil EST (L réel)", transform=ap.transAxes, ha="center", fontsize=6.7, weight="bold")

    # Encart synthèse à droite
    tp5 = p5.fig.add_axes((0.835, 0.16, 0.15, 0.70)); tp5.set_xlim(0, 1); tp5.set_ylim(0, 1); tp5.axis("off")
    p5.sec(tp5, 0, 0.96, "Cotes clés")
    _fc = lambda v: f"{v:g}".replace(".", ",")
    kvs = [("Sous TQ1", f"{_fc(gap_tq)} mm libres"), ("Sous M8", f"{_fc(gap_m8)} mm libres"),
           ("Haut E5", f"Z {_fc(e5[5])} mm"), ("Bas TQ1", f"Z {_fc(tq1[4])} mm"),
           ("Bas M8", f"Z {_fc(m8[4])} mm"), ("TQ1 L", "40×40×3 acier"),
           ("Long. TQ1", "390 X / 393,5 mm"), ("PL1/PL2", "40×3, L 260 mm"),
           ("Vis M8", "4× 4×20 (bleu)"), ("Vis S1", "4× 5×30 (rouge)"),
           ("Prise M8", "17 mm (marge 4 mm)"), ("Soudures", "cordons rouges")]
    yy = 0.89
    for k_, v_ in kvs:
        p5.kv(tp5, 0, yy, k_, v_, xv=0.44, fs=5.8, fil=0.025); yy -= 0.068
    p5.note("INFO", f"Hauteur libre E5 : {_fc(gap_tq)}mm sous TQ1 / {_fc(gap_m8)}mm sous M8. Note soudeur : trous Ø5,5 (vis 5×30 TX25 Z 1965/1990 ; X 100/190/280/350), bridage serre-joint/pince, cordon gorge 3mm continu L 40mm, antirouille. Capots U CP 12 V5 validés.")
    return [p5]

@chap("B:4.6", "Atelier : joue murale J10b et J10+J10h")
def c46b(n):
    from matplotlib.patches import Circle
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
    # Zone réservée FM2 (Z 975–1045) : ne pas recouvrir (vis F6/F7 accessibles ; F8/F9 derrière CL2)
    a.add_patch(Rectangle((-250, fm2[4]), 250, fm2[5] - fm2[4], fc="#fff4d6", ec="#b58900", lw=0.9, hatch="///", zorder=1.8))
    for flbl, vy in (("F6", 60), ("F7", 160)):
        a.plot([-vy], [997], marker="o", ms=3.5, mfc="white", mec="#c0504d", mew=1.0, zorder=4.5)
        p6.text(a, -vy, 984, flbl, fontsize=4.2, ha="center", va="center", color="#b01515", weight="bold", zorder=4.6)
    p6.text(a, -110, 1023, "FM2 libre (Z 975–1045)\nF6/F7 (F8/F9 derrière CL2)", fontsize=4.9, ha="center", va="center", color="#6d4f00", weight="bold",
            bbox=dict(fc="#fff8dc", ec="#b58900", lw=0.35, pad=0.75, alpha=0.96), zorder=3.6)
    # J10b (bas, sous FM2)
    a.add_patch(Rectangle((-jb[3], jb[4]), jb[3] - jb[2], jb[5] - jb[4], fc="#dfc596", ec="#111", lw=1.0, zorder=2.2))
    p6.text(a, -128, 937.5, "J10b (244 × 75)", fontsize=5.1, ha="center", va="center", weight="bold", zorder=3.6)
    # J10+J10h (pièce unique en L au-dessus de FM2)
    l_pts = [(-250, 1045), (-6, 1045), (-6, 1779), (-187.5, 1779), (-187.5, 1554), (-250, 1554)]
    a.add_patch(Polygon(l_pts, fc="#dfc596", ec="#111", lw=1.0, zorder=2.2))
    # Chute d'angle 62,5 × 225 (en pointillés rouge) + perçage Ø10 angle intérieur
    a.add_patch(Rectangle((-250, 1554), 62.5, 225, fc="white", ec="#c0504d", lw=0.8, ls="--", zorder=2.4))
    a.add_patch(Circle((-187.5, 1554), 5, fc="white", ec="#c0504d", lw=0.8, zorder=4.2))
    a.annotate("Ø10", xy=(-187.5, 1554), xytext=(-224, 1574), fontsize=4.2, color="#c0504d", weight="bold", ha="center",
               arrowprops=dict(arrowstyle="->", lw=0.5, color="#c0504d"), zorder=4.5)
    p6.text(a, -218.75, 1666.5, "chute\n62,5\n×\n225", fontsize=4.7, ha="center", va="center", color="#c0504d", weight="bold", zorder=3.5)
    # Taquets Ta17, Ta18, Ta6 posés sur la face est (X = 5) + positions d'E3/E4/E5 en pointillés
    for tk, lbl, ez0 in (("Ta17", "Ta17 (E3)", 1110), ("Ta18", "Ta18 (E4)", 1332), ("Ta6", "Ta6 (E5)", 1554)):
        tb = M.PIECES[tk].box
        a.add_patch(Rectangle((-tb[3], tb[4]), tb[3] - tb[2], tb[5] - tb[4], fc="#c9a15d", ec="#222", lw=0.75, zorder=3.0))
        a.plot([-250, -6], [ez0, ez0], color="#444", lw=0.6, ls=":", zorder=2.8)
        a.plot([-250, -6], [ez0 + 11.3, ez0 + 11.3], color="#444", lw=0.6, ls=":", zorder=2.8)
        p6.text(a, -(tb[2] + tb[3]) / 2, (tb[4] + tb[5]) / 2, lbl, fontsize=4.5, ha="center", va="center", weight="bold", color="#111", zorder=4.0)
    p6.text(a, -128, 1220, "J10\n(244 × 509)\nCP 5mm", fontsize=5.8, ha="center", va="center", weight="bold", zorder=3.5)
    p6.text(a, -97, 1666.5, "J10h\n(181,5 × 225)", fontsize=5.3, ha="center", va="center", weight="bold", zorder=3.5)
    # Cotes principales
    dim(p6, a, (-250, 865), (-6, 865), 0, "244", fs=5.8)
    dim(p6, a, (-187.5, 1825), (-6, 1825), 0, "181,5", fs=5.6)
    dim(p6, a, (-250, 1825), (-187.5, 1825), 0, "62,5", fs=5.0)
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
           ("Ta17 (sur J10)", "18×18, L 224 (Y 8–232, Z 1092)"),
           ("Ta18 (sur J10)", "18×18, L 224 (Y 8–232, Z 1314)"),
           ("Ta6 (sur J10)", "18×18, L 179,5 (Y 8–187,5, Z 1536)"),
           ("Ancrage réel", "FM2/TR3 + chant CL2 (+ colle D3)"),
           ("Ossature mur", "0 montant derrière Y 6–250 (>TR3)")]
    yy = 0.88
    for k_, v_ in kvs:
        p6.kv(t6, 0, yy, k_, v_, xv=0.40, fs=6.2, fil=0.028); yy -= 0.072
    p6.text(t6, 0, 0.11, lib.u("Ordre de tracé : 1) couper J10b (244×75) et le rectangle brut\n244×734 en CP marine 5mm ; 2) percer Ø10mm à l'angle (Y 187,5 / Z 1554)\npuis scier la chute 62,5×225 ; 3) coller D3 et visser PAR L'ARRIÈRE\nTa17, Ta18 et Ta6 sur la face est (X = 5) avant pose en phase 9.1 (C:3.3)."), fontsize=5.9, va="top", color="#333")
    p6.note("ATTENTION", "Aucune fixation dans le pare-vapeur au-dessus de TR3 (pas de montant vertical entre MC1 et V1 dans Y 6–250) :\nJ10+J10h (CP marine 5) tient par les taquets vissés par l'arrière avant pose, collage sur FM2, chant de CL2 et blocage sous M8 (phase 9.1, C:3.3).")
    return [p6]

# ------------------------------------------------------------------ Document C, chap. 3 : Guide pas à pas (v15)
def _step_page(ref, titre, sub, n, steps, ast=None, note=None, fs=7.0, maxrows=5, widths=None):
    rows = [["☐ " + code, op, mat, ctrl] for code, op, mat, ctrl in steps]
    return table_pages(ref, titre, n, ["Étape", "Opération détaillée (pas à pas)", "Pièces / vis / outils", "Plan / contrôle"],
                       rows, widths or [.07, .50, .23, .20], fs=fs, maxrows=maxrows, ast=ast, sub=sub, note=note)

@chap("C:3.1", "Pas à pas : décisions, achats et atelier")
def c31c(n):
    steps = [
        ("0.1", "JALON PRÉ-DÉBIT BLOQUANT (avant 1.1) — lever les points d'arrêt D:1.1 :\n• MC2/L7 réglé (opt. a : MC1 + AP4) · KC6 réglée (5 mm PT) · finition PT V22 réglée (Resoltech 1010 + Blanchon Révélation-2K).\n• Relever chevrons toit, lisse haute, pitons et arrêt corde ; évier/robinet/frigo/coulisses 500 mm 45 kg + charnières Ø35 (vérif. stock) EN MAIN.\n• Mesurer au pied à coulisse l'épaisseur réelle de TOUS les stocks : CP 12 stock (11,3mm), CP 15, CP marine 5, CP bouleau 21 ET CP 18 (V23) + peser échantillon ; gabarit 3 marches.",
         "Stocks CP 5 & 12 [11,3mm]\nCP 15/18/21, sapin 2400mm\nPied à coulisse, balance\nFerrures réelles, gabarit",
         "B:2.1–B:2.4\nD:1.1, D:2.1\nV15, V23, V25, V26"),
        ("1.1", "Atelier — débit CP 15 / CP 12 (11,3mm stock) / CP 21 (+ étiquetage) :\n• Joue sud J12s (zones J12s1, J12s3 ; C1–C3 au sol), joue nord J14n (zones J14n1, J14n2, J14n3 ; M1–M4 + fond N4 au sol), joue unique pleine J5+J6 (zones J5, J7, J8, J9), CL2 (2 fenêtres 360mm + entaille FM2), PS, PSb.\n• CM1–CM4, CM6–CM8 (CM7 entière), E2–E5 (N4 seule conservée ; E1/E7/E8 supprimées), M1–M8 (M5 entaille 15×199,5 ; M8, E3–E5 pente 7,68°).\n• PP, T1–T3, caisses CT1–CT3 (5 faces, avants pleins) + lot cuisine (BTv, FAP2, PlEv pour phase 12).",
         "Panneaux CP 15, CP 12, CP 21\nScie circulaire + rail\nScie sauteuse, crayon",
         "B:1.1, B:3.1\nB:4.1–B:4.4\nV1, V4, V7, V25"),
        ("1.2", "Atelier — débit CP marine 5mm (stock, 11 pièces — plaque 2504×458 B en réserve) :\n• Fond penderie FPb (550×540) et FPh (540×386,7), J10b (244×75), J10+J10h (brut 244×734 puis découpe 62,5×225).\n• Fonds tiroirs CT1–CT3 (500×362,7) + cuisine (JEv, FTk, Plth phase 12) ; CI1–CI4 & FN4 supprimées (N4 fermée par J14n).",
         "Stock CP marine 5mm\nScie + rail, scie sauteuse\nCrayon, étiquettes",
         "B:3.1, B:4.6"),
        ("1.3", "Atelier — débit sapin (4 sections), acier & capots V5 :\n• Sapin 27×45 (LM, L1–L5, L7, FM3, Tm6, Tv1–Tv6, AP1–AP4), 27×70 (FM2), 27×95 recoupé H 89 (FM1), 18×18 (Ta1–Ta28, Ta29a, Ta29b, Ta30a, Ta30b, Tp1a–Tp7b).\n• Couper TQ1 (40×40×3, 390 X / 393,5 réel), PL1/PL2 (40×3, L 260, Ø5,5 Z 1965/1990) & EQ-L7 (chute TQ1 L 42, Ø4,5) ; soudure pro, meulage, antirouille ; 2 capots U CP 12 (V5).",
         "4 sections sapin 2400mm\nTQ1, PL1, PL2, EQ-L7, capots V5\nPoste à souder, antirouille",
         "B:2.2, B:3.2\nB:4.4, B:4.5"),
        ("1.4", "Atelier — plan de travail PT et avancée PTa (1 pièce en L, 600×1220mm) :\n• Découpe bac (426×413mm), perçage robinet Ø35mm (X 75, Y −661,5) ; sans rainure en U sous paillasse.\n• Imprégner à cœur chants, bac & robinet (Resoltech 1010+1014) + PU 2K Blanchon Révélation-2K (V19, V22 opt. A) ; hydrofuger PlEv (CP 12).",
         "PT, PTa, PlEv\nScie sauteuse, cloche Ø35\nResoltech 1010 + Blanchon 2K",
         "A:4.3, B:2.5\nD:2.1 · V19, V22"),
        ("2.1", "Atelier — perçages & prémontages escalier À PLAT SANS COLLE (à sec jusqu'après 7.1) :\n• Ta17, Ta18, Ta6 sur J10 (3,5×20 arrière ; B:4.6) ; Ta7, Ta8, Ta12 sur J6 (4×30) ; Ta9, Ta10, Ta11, Ta16, Ta19, Ta20, Ta21, Ta22, Ta23, Ta24, Ta25 sur CM1–CM8 (3,5×25).\n• Ta29a, Ta29b et Ta30a, Ta30b sur J14n/J12s (3,5×25) ; prémonter à sec Tp1a–Tp3b et Tp7a, Tp7b sur J14n/J12s (3,5×25, C:1.4 p.2).\n• Percer lamages Ø10 prof. 20 dans Tv4 (et Ø10 prof. 6 sur M1/M2 si collage définitif) ; tester charnière Ø35 sur chute avant PEv.",
         "J12s, J14n, J5, J6, J10\nCM1–CM8, Tp1–3,7, Tv4, PEv\nForstner Ø35, fraise Ø10",
         "A:4.5, B:4.4, B:4.6\nC:1.4 p.2, C:2.1, C:2.2"),
        ("2.2", "Atelier — caisses tiroirs 5 faces & demi-coulisses :\n• TESTER SUR CHUTE CP 12 (11,3mm) avant-trou Ø2 + vis 3,5×25 dans le chant (0 éclatement).\n• Assembler à sec (diagonales) puis coller D3 CT1–CT3 (avants 340,1×170/140, fonds CP 5 500×362,7, jeu 13,0/13,0mm).\n• Visser à plat (3,5×10) les 3 demi-coulisses 45kg sur J6 continue ET CM3 (sans déboucher).",
         "Chute CP 12 [11,3], CT1–CT3\nCoulisses 45kg, foret Ø2\nVis 3,5×25 / 3,5×20 / 3,5×10, D3",
         "A:3.1, B:4.4 p.2\nV25"),
        ("2.3", "Atelier — ponçage, finition marches & baguette chêne :\n• Poncer (180–240), chanfrein R 2mm sur nez, masquer zones de collage au ruban.\n• Appliquer vitrificateur R10 (2–3 couches, ~0,5 L) sur M1–M8 ; préparer baguette chêne 12×15mm (150mm, Y 300).\n• Stocker FRIGO, évier et lot cuisine hors chantier jusqu'en phase 12.",
         "Abrasif 180–240, ruban\nVitrificateur R10\nBaguette chêne 12×15",
         "B:2.3, B:4.4"),
        ("2.4", "Atelier — bande de chant thermocollante (25 m) :\n• Poser et araser sur tous chants visibles CP (marches, étagères, T1–T3, porte PP, bord PEv) AVANT vernis.",
         "Bande chant 25 m (19 & 23mm)\nFer à chants, cale/cutter",
         "B:2.3"),
        ("2.5", "Atelier — vernis / protection des autres faces :\n• Masquer impérativement toutes zones de collage au ruban, puis sous-couche + vernis sur joues, CM, PP, T1–T3 et habillages cuisine.\n• Respecter le séchage complet avant manipulation.",
         "Sous-couche/vernis\nRuban de masquage\nRouleaux, pinceaux",
         "B:2.3"),
    ]
    return _step_page("C:3.1", "Fiche pas à pas 1/4 : décisions, achats et atelier (Phases 0–2)", "Points d'arrêt, mesures CP 12/18 (0.1), essai chant CP 12 (2.2), escalier à sec (sans colle avant 7.1), chants (2.4) et vernis (2.5)", n, steps, ast="C:3.1",
                      fs=6.7, maxrows=5, widths=[.07, .50, .23, .20],
                      note=("ATTENTION", "POINTS D'ARRÊT : ☐ Charnières/évier/frigo/coulisses en main avant perçage  ☐ Escalier (6.1–7.1) monté à blanc sans colle (hors 2.2 & 3.2–5.1)\n☐ S1 + 24h avant charge  ☐ Ancrage haut validé avant corde  ☐ Protection provisoire dès montée  ☐ Pas de roulage sans verrouillages, BFr1/BFr2 et E3–E5 vidées."))

@chap("C:3.2", "Pas à pas : mur, sol, CL2, cuisine et plan")
def c32c(n):
    steps = [
        ("3.1", "Sur place — origine unique (X=0 pare-vapeur / Y=0 nez mezz. mur / Z=0 sol) :\n• Nettoyer sol (peuplier 24mm) et mur ; contrôler niveau/aplomb à la règle 2 m.\n• Reporter les axes MC2, MC1, V1, V3, TR2, TR3 (trous tests Ø2mm) et tracer le nez oblique (7,68° : Y = 6, 30, 55, 61mm).",
         "Niveau, règle 2 m\nForet Ø2mm, fausse équerre\nCrayon gras",
         "A:2.1, A:2.4, C:1.8\nD:2.1 V24"),
        ("3.2", "Mur & tasseaux (+ repérage/ancrages main courante) :\n• Bande Tescon/butyle 50mm sous FM1, FM2, FM3. Visser FM1 et FM2 (F1–F9, 5×80 + patchs étanches).\n• Visser Tm6 (Y 375–551,2, F14–F15 dans V1 + colle D3 dès cette étape, V10) et FM3 au nu de V3 (4× EQ1–EQ4, 16× 4×30, Z 220–890).\n• Repérer/pré-poser A-GC3 (TR1) et A-GC4 (V1) avec patchs Tescon (lambris 16 mm posé après escalier ; déport M-Cr X 60, C:1.7).",
         "FM1, FM2, FM3, Tm6, EQ1–EQ4\nVis 5×80, 4×30, tirefonds 6×90\nColle D3, Tescon, patchs",
         "C:1.1–C:1.3, C:1.7\nC:1.8, C:2.1 · V10, V15"),
        ("3.3", "Lisses de sol, plancher & fond penderie :\n• Présenter à sec LM, L1 (Y 311,3–356,3), L2 (X 836–1238,7 ; Y 793,7–838,7), L3, L4 et L5 (L1/L2 décalées 11,3 mm derrière J14n/J12s ; L6 supprimée).\n• Cordon MS-polymère + 23× 5×70 (5×70 L1 X 580 dégagé de Tp4a ; bouts X 1180mm) ; poser PS et PSb (échancrure FM3).\n• Plaquer FPb (Z 38,3–588,3) et FPh (Z 588,3–975) contre X 0 au cordon MS avec CALES DE MAINTIEN provisoires (0 vis X 0).",
         "LM, L1–L5, PS, PSb\nFPb, FPh, cales maintien\nMastic MS, 23 vis 5×70",
         "B:4.3, C:1.4\nC:1.8, C:2.1 · V13"),
        ("4.1", "CL2, Tv6 & lisse L7 (+ réservations câbles) :\n• Réserver passages éclairage/VMC (prise frigo déjà en place — vérif. accès 12.4). Présenter à blanc puis coller D3 et emboîter CL2 sur FM2 : CONTRÔLER aplomb (X/Y) et équerrage AVANT prise de la colle, puis ÉTAYER CL2 au sol jusqu'après 10.1.\n• Crédence KC6 réglée (5 mm au-dessus PT, Z 900→~1479, hors L7 ; lambris 16 mm autour après escalier).\n• L7 (V21 opt. a RÉGLÉ) : Tescon + 2× 5×80 dans MC1 (0 vis MC2) + appui AP4.\n• Poser Tv6 sur CL2 (D3 + vis) AVANT Ta26 et EQ-L7 opt. A (40×40×3 L 42mm : 4× 4×25 L7/Tv6 [Ø2,5 bout L7 Y 197] + 2× 4×30 Ta26/CL2).",
         "CL2, étai, Tv6, L7, Ta26, EQ-L7\nD3, 2× 5×80, 4× 4×25, 2× 4×30\nTescon, foret Ø2,5, niveau",
         "A:1.5, A:4.2, B:4.3\nC:1.8, C:1.9 · V11, V21"),
        ("4.2", "Cadre cuisine autoportant (retrait 15mm, avant X 585 ; Tv6 posée en 4.1) :\n• Présenter AP1, AP2, AP3 (pion Ø8 + MS au sol), poser Tv4 SUR CHANT (Z 837–882) à niveau Z 882, puis 1 équerre L 25×20×2 + 4× 4×20 par pied.\n• Poser AP4 (MS sol + 2× 4×40 sous L7, 0 vis X 0) et Tv5 (raidisseur seul — 0 appui sol). Contrôler niche frigo (600, H 837mm).",
         "AP1–AP4, Tv4, Tv5\n3 éq. L 25×20×2, 12× 4×20\n2× 4×40, pions Ø8, MS",
         "A:3.3, A:4.1, A:4.2\nC:1.9 · V17"),
        ("5.1", "Plan de travail & protection PT :\n• Essai biais 17° (W1/W2) sur chute bouleau 21 (V3). Présenter PT + PTa (Z 882–900), contrôler flèche sous charge simulée C7–C8 (V14–V17).\n• Présenter puis coller D3 sur L7/Tv4–Tv6 et visser dessous : 8× 4×40 (L7/Tv5/Tv6) + 4× 4×40 (Tv4 lamages Ø10×20 de 2.1, 0 vis chant).\n• Protéger PT (carton + adhésif) de 5.1 à 12.4. Seule la jonction contre M4 reste sans colle jusqu'en 7.2.",
         "PT, PTa, D3, carton\nGabarit 17°, chute bouleau\n12× 4×40 (ou 4×60)",
         "A:4.1, B:4.4, C:1.9\nV3, V14, V16, V20"),
    ]
    return _step_page("C:3.2", "Fiche pas à pas 2/4 : mur, sol, CL2, Tv6, cuisine et plan (Phases 3–5)", "Mur (3.2), sol (3.3), CL2+Tv6 (4.1), pieds (4.2) et PT hors M4 (5.1) collés en place ; lamages Tv4 en 2.1", n, steps,
                      fs=7.0, maxrows=3, widths=[.07, .50, .23, .20],
                      note=("NE PAS OUBLIER", "Le frigo et l'évier restent HORS chantier jusqu'à la phase 12. L'étai de CL2 reste en place jusqu'après 10.1. Respecter les temps de prise MS/D3 avant mise en charge."))

@chap("C:3.3", "Pas à pas : J5+J6 tôt, volée 1, M5 et volée 2")
def c33c(n):
    steps = [
        ("6.1", "À 2 PERSONNES — poser et ÉTAYER J5+J6 AVANT la volée 1, À SEC (escalier SANS COLLE avant 7.1) :\n• Glisser J5+J6 (1752×772, zones J5, J7, J8, J9 ; taquets/coulisses posés en 2.1–2.2) debout depuis le SALON.\n• Régler aplomb, visser à sec Tp5a/Tp5b (sur PS/L5) et Tp6a/Tp6b (CL2 sur PS/L4 : 4×50 vert. + 3,5×25 horiz.).\n• Poser ÉTAI PROVISOIRE décalé selon l'axe X (épaisseur), côté ouest/penderie X < 435 calé sur PS (serre-joints) sans gêner la volée 1 (X ≥ 450) ; retiré en 7.2.",
         "2 pers., J5+J6, étai (axe X)\nTp5a–Tp6b, 4×50, 3,5×25\nNiveau, serre-joints, cales",
         "A:1.5, B:4.1, B:4.4 p.2\nC:1.4 · V7, V25"),
        ("7.1", "MONTAGE À BLANC COMPLET SANS COLLE (0 essai 120 kg !) :\n• Caler C1–C4 (J12s, J14n, CM1, CM2, CM3, CM4, E2, Ta14, Tv1, Tv2) et volée 2 (M5–M8 sur appuis provisoires, équerrage).\n• Vérifier que M4 arrive au même niveau que PTa (Z 900 mm, PT collé en 5.1) et la rigidité latérale en X (V4 réglé par J12s + J14n au sol).\n• Tester l'accès renvoi d'angle / embout coudé (Ta25 sous M8/E5 173,7mm, Tp1–Tp3/Tp7 depuis le haut ouvert de C1/C2).",
         "Volée 1 & 2 à sec\nRenvoi d'angle, équerre\nNiveau, règle, mètre",
         "A:1.4, A:3.2, B:2.4\nB:4.7 · V1, V2, V4"),
        ("7.2", "Démontage partiel puis COLLAGE volée 1 & jonction plan (après validation 7.1) :\n• Coller D3 et serrer C1–C4 (J12s, J14n filant au sol Z 0 devant L1/L2, E2, CM1–CM4) + Tp5a–Tp6b (retirer étai J5+J6 au serrage) ; visser Tp1a, Tp1b, Tp2a, Tp2b, Tp3a, Tp3b, Tp7a, Tp7b (4×40 dans L1/L2) DEPUIS LE HAUT OUVERT avant M1/M2 ; poser Tp4a, Tp4b (J14n).\n• Poser/coller M1 et M2 par dessus (4×30 + lamage Ø10×6/bouchons + R10, ou vis seules sans D3 si M2 trappe secrète) ; M3, M4 (4×30 dessous, 4×40 Tv1/Tv2, PU contre PTa), W1/W2 (17°) et baguette chêne 12×15 (Y 300).",
         "M1–M4, J12s, J14n\nTp1a–Tp7b, D3/PU\n4×30, 4×40, 4×50, 3,5×25",
         "A:1.6, B:4.4, B:4.7\nC:1.4 p.2, C:2.1 · V3"),
        ("8.1", "Traverse penderie & marche M5 :\n• Coller Tv3 (entre FM3 et zone J5, Z 1059–1104) et poser Ta13 (sur FM1).\n• Engager M5 (Y 363–850) depuis le SALON : son entaille 15×199,5 glisse autour de J6 et coiffe J5 à Z 1104.\n• Coller D3 + visser M5 sur FM1 (3× 4×40) et Tv3 (3× 4×40) lamage Ø10×6 + bouchons + R10, et sur Ta12/Ta13 (4×30 dessous).",
         "Tv3, Ta13, M5, colle D3\nVis 4×40 / 4×30\nBouchons Ø10×6, R10, niveau",
         "A:1.5, B:4.1, B:4.2\nB:4.7, C:2.1"),
        ("9.1", "Joue murale & étagères C6–C7 — ESSAI À SEC BLOQUANT :\n• Tester J10b (Z 900–975) et J10+J10h (CP 5mm jusqu'à 1,78 m) : 0 jeu, 0 flambage, appui continu FM2/CL2/M8.\n• Coller Ta1, Ta2, Ta15 (D3 + 4× 3,5×25 biais dans M5) et E3 ; poser CM6 (Ta23 18×18) et CM7 entière (Ta11/Ta24), D3 sous M6 contre J6.\n• Poser Ta3, Ta4, Ta16 et glisser E4 à travers CL2.",
         "J10b, J10, J10h, Ta1–Ta4\nTa15, Ta16, E3, E4, CM6, CM7\nD3, MS, vis 3,5×25",
         "A:1.5, B:4.3, B:4.6\nB:4.7 · V7"),
        ("9.2", "Fin volée 2 & BARRIÈRE PROVISOIRE (CONSERVER L'ÉTAI CL2 !) :\n• Poser M6, M7, Ta5, E5 (430mm, 3,5×25 dessous sur Ta5/Ta6) et CM8 (CP 12 [11,3mm], Ta25 de 2.1).\n• Coller D3 + 4×30 dans Ta11/Ta23/Ta24 (et 4×40 Tm6, lamage Ø10×6 + bouchons + R10).\n• Garder l'étai de CL2 jusqu'après 10.1 ; barrière provisoire jusqu'à main courante (10.1) et corde (13.1).",
         "M6, M7, Ta5, E5, CM8, D3\n4×30, 4×40, bouchons Ø10×6\nBarrière provisoire",
         "A:1.5, A:2.1\nB:4.7, C:2.1"),
    ]
    return _step_page("C:3.3", "Fiche pas à pas 3/4 : J5+J6 à sec, volée 1, M5 et volée 2 (Phases 6–9)", "J5+J6 à 2 pers. + étai axe X (escalier SANS colle avant 7.1), contrôle niveau M4=PTa (7.1), collage après 7.1", n, steps,
                      fs=7.0, maxrows=3, widths=[.07, .50, .23, .20],
                      note=("ATTENTION", "L'escalier (2.1, J5+J6 en 6.1, C1–C4 en 7.1) et le chant PTa/M4 restent SANS colle avant validation de 7.1 (hors 2.2 et éléments fixes 3.2–5.1).\nAUCUN essai de charge avant collage définitif + 24h (10.1). Conserver l'étai de CL2 jusqu'après 10.1 (et l'étai J5+J6 jusqu'au serrage 7.2)."))

@chap("C:3.4", "Pas à pas : nez acier, aménagements et réception")
def c34c(n):
    steps = [
        ("10.1", "Marche M8, S1, séchage 24h, ESSAI, CAPOTS V5 & MAIN COURANTE :\n• Visser TQ1+PL1/PL2 (L 260) sous M8 à l'établi (4× 4×20, X 100/190/280/350, prise 17mm) ; présenter à blanc (230mm Z 2030).\n• Fixer PL1/PL2 dans S1 : avant-trou S1 Ø3,2mm oblig., 4× 5×30 TX25 charp./A2 (Z 1965/1990, réserve 8mm, EC5 ~345–430 kg) + D3 + 3× 4×30 Ta25.\n• Séchage 24h → déposer étai CL2 → ESSAI marches → poser 2 capots U CP 12 V5 (4× 3,5×20 Z 1840) + MAIN COURANTE (A-GC3/A-GC4, Ø40).",
         "M8, TQ1, PL1, PL2, Ta25, capots V5\n4× 4×20, 4× 5×30, 3× 4×30, 4× 3,5×20\nMain courante, charge 120 kg",
         "A:2.4, B:4.5, B:4.7\nC:1.6, C:2.1 · V5, V8"),
        ("11.1", "Penderie & tiroirs :\n• Poser porte PP (418mm, jeu 3mm côté FM3, 3 paumelles Z 180/565/950) et tringle Ø25 (L 408, Y 550, Z 1015 : vis 3,5×16 côté J6).\n• Engager CT1, CT2, CT3 (assemblés en 2.2), régler façades T1, T2, T3 (vis 3,5×20 depuis l'intérieur) + poignées/loquets.",
         "PP, 3 paumelles, tringle Ø25\nCT1–CT3, T1–T3, 12× 3,5×20\nPoignées, loquets",
         "A:3.1, B:4.4 p.2\nC:2.1"),
        ("12.1", "Finitions cuisine (1/2 — sous évier) :\n• Contrôler que PlEv (CP 12 non marine) est hydrofugé toutes faces/chants (1.4).\n• Poser JEv (contre AP1, 4× 3,5×20), Ta27/Ta28 (D4/PU + 10× 3,5×20 + 2 cales sol Z 0–37) sous PlEv (Z 55–66,3), rails poubelle + FTk à blanc.",
         "JEv, Ta27, Ta28, PlEv, FTk\nRails poubelle, 14× 3,5×20\nColle D4/PU, cales",
         "A:4.2, A:4.5, C:1.6\nD:1.1"),
        ("12.2", "Évier & plomberie :\n• Poser évier inox 0,6 mm (silicone sanitaire continu sous rebord + paillasse à plat, 0 rainure U) et visser les 4 languettes (20×2) dans la tranche PT (4× 3,5×16, Ø2,0, hors Tv4) ; poser robinet (Ø35, essai Fen-C 50°).\n• Tester l'étanchéité bonde / siphon déporté AVANT fermeture de FTk.",
         "Évier, robinet, silicone\n4× 3,5×16, foret Ø2,0\nBonde, siphon déporté",
         "A:4.3, C:1.9 p.2\nD:1.1 · V19, V26"),
        ("12.3", "Finitions cuisine (2/2 — façades avant frigo) :\n• Fermer FTk démontable (X 145–150, Z 0–650) ; poser Plth (retrait 10mm) et PEv (2 charnières Ø35, embases X 548 dans AP1, jeu 3–4mm).\n• Fixer BTv (cache Tv4) et FAP2 (cache AP2) affleurants X 600.",
         "FTk, Plth, PEv, 2 charn. Ø35\nBTv, FAP2, vis 4×30/4×25",
         "A:4.1, A:4.2, A:4.5\nD:1.1"),
        ("12.4", "FRIGO en dernier, butées BFr1/BFr2 & déprotection PT :\n• Retirer carton PT (5.1) ; glisser FRIGO Beldeko 121 L (H 818, avant X 600, arrière X 55, 32 kg) ; repérer retrait socle (80–100mm) et visser BFr1/BFr2 (2× Sapin 18×18×120, 4× 4×40 sol, centre 330mm libre > 200 cm²).\n• Contrôler jeu 19mm sous Tv4, 0 plinthe fermée devant grille et prise de courant accessible en permanence.",
         "FRIGO Beldeko 121 L\nBFr1/BFr2 (18×18×120)\n4× 4×40, Ø2,5, niveau",
         "A:4.1, A:4.2, C:1.9 p.2\nD:1.1 · V18"),
        ("13.1", "Garde-corps sud (C:1.7 — POINT D'ARRÊT) :\n• NE PAS PERCER avant validation chevrons, coupe/section lisse haute, réf. pitons et système tension/arrêt corde !\n• Poser lisse + Tescon, 8 pitons toit (Y 850, Z 2138–2476), 5 pitons M5+Tv3 (Y 821), 2 traversants M4 (Y 825) ; lacer corde Ø10–12 (14 brins) + essai traction.",
         "Corde Ø10–12 (19–20 m)\n15 pitons, lisse toit validée\nTescon",
         "A:1.1, C:1.7, D:1.1\nV5, V15"),
        ("13.2", "Mode route, pesée & entretien 100 km (ROULAGE INTERDIT sans ce lot) :\n• Poser 5 push-locks (T1–T3, PP, PEv), vérifier serrage BFr1/BFr2 (C:1.9 p.2) et VIDER les étagères E3, E4, E5 avant roulage (opt. c — 0 rebord).\n• Bilan d'essieu + pesée réelle par roue (ouvrage ≈ 69,3 kg + Beldeko 32 kg = 101,3 kg ; panneaux seuls ≈ 59,1 kg théor.) ; resserrage complet après 100 km.",
         "5 push-locks, BFr1/BFr2\nE3–E5 vidées (opt. c)\nBalances essieux/roues",
         "C:1.9 (p.1–2), D:1.1"),
        ("Essais", "3 PROTOCOLES DISTINCTS (après collage + 24h, 2e pers. conseillée) :\n• Marches M1–M8 : 120 kg au nez, flèche ≤ 2,0mm, résid. ≤ 0,5mm, 0 craq., marge Ø5 ≥ 15mm.\n• Plan PT/Tv4 : charge à fixer (Tv4 portée 613 fléchit ≈ 2,5mm sous 120 kg centre). Corde A-GC5 : traction horizontale.\n• Fiche imprimable à remplir : page 3/3 ci-après.",
         "Poids 120 kg\nRéglet / comparateur\nFiche C:3.4 (3/3)",
         "C:1.7, C:1.9, C:3.3\nV15–V17"),
    ]
    out = _step_page("C:3.4", "Fiche pas à pas 4/4 : nez acier, aménagements et réception (Phases 10–13)", "Main courante après 10.1, point d'arrêt GC (13.1), mode route (13.2), 3 protocoles d'essai", n, steps, ast="C:3.4",
                     fs=6.7, maxrows=5, widths=[.07, .50, .23, .20],
                     note=("NE PAS OUBLIER", "Roulage INTERDIT sans les 5 push-locks, les butées frigo BFr1/BFr2 (4× 4×40) et les étagères E3–E5 vidées (13.2 ; C:1.9 p.2). Contrôler la tension après 100 km."))
    # Page 3/3 : Fiche imprimable d'essai et de réception à cocher
    p_ess = Page("Fiche d'essai et de réception (imprimable — à cocher)", "C:3.4", n + len(out),
                 sub="Contrôles après collage + 24 h (10.1), essais charge/traction (C:1.7, C:3.3), pesée et contrôle 100 km")
    ae = p_ess.fig.add_axes((0.04, 0.135, 0.92, 0.755)); ae.set_xlim(0, 1); ae.set_ylim(0, 1); ae.axis("off")
    # Bandeau infos chantier à remplir
    ae.add_patch(Rectangle((0, 0.915), 1, 0.075, fc="#f4f4f0", ec="#444", lw=0.6))
    for x_, lbl in ((0.015, "Date essai : ____ / ____ / 20____"),
                    (0.27, "2e pers. (sécurité) : ___________________"),
                    (0.57, "Collage sec ≥ 24 h : ☐ OUI"),
                    (0.77, "Étai CL2 déposé : ☐ OUI")):
        p_ess.text(ae, x_, 0.952, lbl, fontsize=6.4, va="center", weight="bold", color="#222")
    # Tableau imprimable avec colonnes demandées
    cols_e = ["Point", "Protocole / charge", "Mesure / résid. (mm)", "Craq.", "OK / NOK", "Date & sign."]
    ws_e = [0.16, 0.35, 0.15, 0.08, 0.11, 0.15]
    xs_e = [sum(ws_e[:i]) for i in range(len(ws_e))]
    rows_e = [
        ("Marches M1–M4", "120 kg au nez · flèche ≤ 2,0 · résid. ≤ 0,5 · Ø5 ≥ 15 mm", "____ / ____", "☐0 ☐O", "☐OK ☐NOK", ""),
        ("Plate-forme M5", "120 kg (FM1 / Tv3 / J5) · flèche ≤ 2,0 · résid. ≤ 0,5", "____ / ____", "☐0 ☐O", "☐OK ☐NOK", ""),
        ("Marches M6–M7", "120 kg au nez · flèche ≤ 2,0 · résid. ≤ 0,5 (CL2 libre)", "____ / ____", "☐0 ☐O", "☐OK ☐NOK", ""),
        ("Marche M8 / S1", "120 kg · TQ1 + PL1/PL2 (4× 5×30 Z 1965/1990) · 0 jeu · capots V5", "____ / ____", "☐0 ☐O", "☐OK ☐NOK", ""),
        ("Plan PT / Tv4", "Charge centre portée 613 (≈ 2,5 mm à 120 kg ; jeu frigo)", "____ / ____", "☐0 ☐O", "☐OK ☐NOK", ""),
        ("Corde GC A-GC5", "Traction horizontale · 14 brins / 15 pitons · tension", "____ mm", "☐0 ☐O", "☐OK ☐NOK", ""),
        ("Main cour. M-Cr", "Traction / appui latéral · A-GC3 (TR1) & A-GC4 (V1)", "____ mm", "☐0 ☐O", "☐OK ☐NOK", ""),
        ("Mode route (13.2)", "5 push-locks + BFr1/BFr2 + E3–E5 vidées (opt. c)", "5/5 · BFr ☐", "—", "☐OK ☐NOK", ""),
        ("Pesée essieux", "Ouvr. ≈ 69,3 kg + Beldeko 32 kg = 101,3 kg (roue G / D)", "G:____ D:____", "—", "☐OK ☐NOK", ""),
        ("Contrôle 100 km", "Resserrage BFr1/BFr2, TQ1/S1, vis sol, corde, silicone", "0 jeu ☐", "☐0 ☐O", "☐OK ☐NOK", ""),
    ]
    hh_e = 0.068; y_top = 0.895
    ae.add_patch(Rectangle((0, y_top - hh_e), 1, hh_e, fc="#222", ec="none"))
    for x_, c_ in zip(xs_e, cols_e):
        p_ess.text(ae, x_ + 0.008, y_top - hh_e / 2, c_, fontsize=6.5, color="white", weight="bold", va="center")
    rh_e = (y_top - hh_e - 0.145) / len(rows_e)
    for i, r_ in enumerate(rows_e):
        y_ = y_top - hh_e - (i + 1) * rh_e
        if i % 2 == 0:
            ae.add_patch(Rectangle((0, y_), 1, rh_e, fc=lib.ALT, ec="none"))
        ae.plot([0, 1], [y_, y_], color="#999", lw=0.45)
        for xc in xs_e[1:]:
            ae.plot([xc, xc], [y_, y_ + rh_e], color="#d0d0cb", lw=0.35)
        for j_, (x_, v_) in enumerate(zip(xs_e, r_)):
            p_ess.text(ae, x_ + 0.008, y_ + rh_e / 2, v_, fontsize=6.05 if j_ < 2 else 5.8,
                       weight="bold" if j_ == 0 else "normal", va="center", color="#222")
    # Zone décision & signatures
    ae.add_patch(Rectangle((0, 0.005), 1, 0.115, fc="#fafaf7", ec="#444", lw=0.6))
    p_ess.text(ae, 0.015, 0.088, "DÉCISION :   ☐ BON POUR SERVICE   ☐ BON POUR ROUTE (avec 5 push-locks, BFr1/BFr2 serrés et E3–E5 vidées)   ☐ RÉSERVES", fontsize=6.2, weight="bold", va="center", color="#111")
    p_ess.text(ae, 0.015, 0.042, "Réserves / observations : ______________________________________________________________________   Signature : ___________________", fontsize=5.9, va="center", color="#333")
    p_ess.note("INFO", "Conserver cette fiche remplie avec le dossier de bord. Aucun roulage avant validation des 2 lignes « Mode route (13.2) » et « Pesée essieux ».")
    return out + [p_ess]

def _short(s, n=300):
    s = s.replace("**", "").strip()
    if len(s) <= n: return s
    cut = s[:n]; i = max(cut.rfind(". "), cut.rfind("; "))
    return (cut[:i + 1] if i > n * 0.5 else cut.rstrip()) + " …"

ACTION_D21 = {
    "V3":  "Faire essai biais 17° (4×50) sur chute bouleau 21 (solution retenue PU, sans dominos).",
    "V5":  "RÉGLÉ : 2 capots U amovibles CP 12 (65×200×15,3, Z 1800–2000) + barre arrière 65×30 (4× 3,5×20).",
    "V7":  "Coller D3 sous M6 contre joue unique pleine J5+J6 (N5/FN5 supprimées, CM7 entière, Ta23 18×18 standard).",
    "V8":  "Avant-trou Ø3,2 S1 oblig. + serrage 4× 5×30 TX25 PL1/PL2 (L 260, Z 1965/1990, réserve 8mm, EC5 ~345–430 kg) et marche 230mm.",
    "V10": "Vérifier aplomb V1 derrière Tm6 (Y 417) ; poser 2 vis 5×80 (F14–F15) + colle D3.",
    "V11": "Valider collage D3 de CL2 sur les 3 faces de l'entaille FM2 (sans vis ; Lc3 supprimée).",
    "V14": "Vérifier plan 1 couche 18mm (noyau peuplier) : appuis, étanchéité, vissage ; frigo non porteur.",
    "V15": "POINT D'ARRÊT avant perçage : relevé chevrons, coupe/section lisse, réf. pitons et tension/arrêt corde ; volée 1 & est ouverts.",
    "V16": "Vérifier Tv5 raidisseur seul + Ta26/EQ-L7 opt. A (40×40×3 L 42, 4× 4×25 + 2× 4×30) + AP1–AP4 ; essai charge plan (C:3.4).",
    "V17": "Mesurer flèche de Tv4 (portée 613mm entre AP1/AP2) sous charge d'usage à fixer avant collage définitif.",
    "V18": "Beldeko 121 L (380 €, 32 kg) : 0 plinthe fermée (>200 cm²), prise libre, BFr1/BFr2 en 12.4.",
    "V19": "Imprégner découpe bac, robinet, chants PT (Resoltech 1010+1014) et PlEv ; silicone + 4× 3,5×16 tranche PT (0 rainure U).",
    "V20": "Respecter avant-trous C:2.2 et visser 4×40 sous tasseaux (0 vis chant PT hors 4× 3,5×16).",
    "V21": "RÉGLÉ (opt. a) : L7 vissée dans MC1 (2× 5×80 + Tescon) + pied AP4 (0 vis MC2) ; tracer X/Y avant 4.1.",
    "V22": "RÉGLÉ (opt. A ~104–114 €) : Resoltech 1010+1014 (1 kg) + Blanchon Révélation-2K (1 L).",
    "V23": "Contrôler au pied à coulisse l'épaisseur réelle de TOUS panneaux/stocks (CP 12 [11,3], CP 15, CP 5, CP 21, CP 18) + densité avant débit.",
    "V24": "Trous tests Ø2mm avant vis mur ; KC6 (5 mm) + lambris 16 mm autour après escalier OK (ressaut 11 mm & EQ1–EQ4 en mémo D:1.1).",
    "V25": "Contrôler fiche coulisses (12,7mm / jeu 13,0mm) et faire essai vis 3,5×25 dans chant chute CP 12 (11,3) en 2.2 ; caisses sur J5+J6 (B:4.4 p.2).",
    "V26": "POINT D'ARRÊT charnières Ø35 (vérif. stock en cours ; sinon Salice 200 / Blum 71B3550+175H3100) avant 2.1 ; KC6 réglée ; robinet & poubelle.",
}

# ------------------------------------------------------------------ Document D, chap. 2 : Vigilances ouvertes
@chap("D:2.1", "Points de vigilance ouverts", late=True)
def c21d(n):
    V = json.load(open(os.path.join(os.path.dirname(__file__), "..", "model", "vigilances.json"), encoding="utf-8"))
    rows = []
    for v in V:
        if v.get("statut") == "RÉGLÉ":
            continue
        code = v["code"]
        ref = M.ANCRES.get(code); g = CTX["pages"].get(ref); pg_ = lib.ref_tag(g) if g else "?"
        act = ACTION_D21.get(code, _short(v["texte"], 130))
        sujet = re.sub(r"\s*\([^)]*(?:\d{2}/\d{2}|\b\d+:[AC]\b|\bD\d{2}\b)[^)]*\)", "", v["titre"])
        rows.append([code, sujet, act, v["statut"], pg_])
    nb_ver = sum(1 for v in V if v.get("statut") == "À VÉRIFIER")
    nb_ouv = sum(1 for v in V if v.get("statut") == "OUVERT")
    reg_codes = [v["code"] for v in V if v.get("statut") == "RÉGLÉ"]
    return table_pages("D:2.1", "Points de vigilance ouverts", n,
                       ["Réf.", "Sujet", "À faire / contrôle chantier", "Statut", "Astérisque"],
                       rows, [.055, .235, .52, .10, .09], fs=6.4, ratio=0.90,
                       sub=f"Vigilances ouvertes uniquement ({nb_ver} À VÉRIFIER + {nb_ouv} OUVERT) — 1 action chantier par point",
                       note=("INFO", f"Les {len(reg_codes)} vigilances réglées ({', '.join(reg_codes)}) sont masquées ici et archivées intégralement dans model/vigilances.json et l'index web."))
