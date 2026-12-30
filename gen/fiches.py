"""Fiches complémentaires : caissons C1–C8 (B:4.7), traçage mur+sol (C:1.8), descentes de charges & mode route (C:1.9).
Aucune cote en dur : tout vient de model/model.py et gen/ens.py."""
import lib, iso
from lib import M, Page, Rectangle, Polygon, auto_label, dim, ticks
from reg import chap
from ens import dims3


def _f(v):
    return f"{v:g}".replace(".", ",")


def _mat_col(mat):
    if mat.startswith("CP bouleau"):
        return "#e9d1a3"
    if mat.startswith("Sapin"):
        return "#cfa968"
    if mat.startswith("CP Twin"):
        return "#b8bcc4"
    if mat.startswith("Acier"):
        return "#7d838a"
    return "#dfc596"


# ------------------------------------------------------------------ Document B, chap. 4.7 : Fiches par caisson C1 à C8
CAISSON_SPECS = [
    ("C1", "Niche N1 · marche M1 (Z 0–225)", "SUD", (820, 1280, -15, 255),
     ["L1", "L2", "E7", "CM1", "CM2", "J3", "CI1", "Ta9a", "Ta9b", "Ta19a", "Ta19b", "M1"],
     ["M1 (21) : coiffante (200 × 550 × 21mm)", "CM1 (11,3) : CP 12 stock (0 contrecoll.)", "CM2 (11,3) : cloison vers C2", "J3 (15) : fond penderie/tiroirs", "E7 (11,3) + CI1 (5) : fond niche N1"],
     "M1 coiffe CM1 (11,3mm), CM2 (11,3mm) et J3 (15mm). CI1 collée sur 4 bords.",
     "Ta9a/b + Ta19a/b : 3,5×25 → CM1/CM2 ; 4×30 sous M1 (fraisé 2mm) + colle D3.",
     "Atelier 2.1 (taquets) → à blanc 7.1 → collage D3 + vissage M1 en 7.2."),
    ("C2", "Niches N2/N3 · marche M2 (Z 0–450)", "SUD", (820, 1080, -15, 480),
     ["L1", "L2", "E8", "E1", "CM2", "CM3", "CI2", "CI3", "Ta10a", "Ta10b", "Ta20a", "Ta20b", "M2"],
     ["M2 (21) : coiffante (200 × 550 × 21mm)", "CM2 / CM3 (11,3) : montants C2", "E8 / E1 (11,3) : planchers N2/N3", "CI2 / CI3 (5) : fonds niches"],
     "M2 coiffe CM2 et CM3 ; CM3 porte aussi les coulisses droites de CT1–CT3 (vis 3,5×10 OK dans 11,3mm).",
     "Ta10a/b + Ta20a/b : 3,5×25 → CM2/CM3 ; 4×30 sous M2 (fraisé 2mm) + D3 ; E1/E8 collés D3.",
     "Coulisses à plat 2.2 (CM3) → à blanc 7.1 → collage/vissage M2 en 7.2."),
    ("C3", "Tiroirs T1–T3 · marche M3 (Z 0–675)", "SUD", (430, 880, -15, 705),
     ["L1", "L2", "L5", "J5", "CM3", "Tv1", "Tv2", "Ta7", "Ta21", "CT1", "CT2", "CT3", "M3"],
     ["M3 (21) : coiffante (200 × 550 × 21mm)", "Tv1 / Tv2 (27×45 plat) : cadre haut", "CM3 (11,3) / J5 (15) : joues tiroirs", "CT1–CT3 (362,7mm) + T1–T3 (15)"],
     "M3 coiffe J5, CM3, Tv1 et Tv2 (27×45 plat, jeu CT3 = 6mm). M3 vissée dans Tv1/Tv2 par 4×40.",
     "Ta7 (J6) + Ta21 (CM3) + Tv1/Tv2 (4×40 sous M3) + 36× 3,5×10 coulisses (2.2) + 4×50 Tv2→Tv1.",
     "J6 + CM3 (coulisses à plat 2.2) → cadre/M3 7.1–7.2 → CT1–CT3 en 11.1."),
    ("C4", "Niche N4 · marche M4 (Z 0–900)", "SUD", (430, 680, -15, 930),
     ["L1", "L2", "L5", "J5", "J6", "CM4", "E2", "FN4", "Ta8a", "Ta8b", "Ta14", "Ta22a", "Ta22b", "M4", "PTa"],
     ["M4 (21) : 200 × 550 × 21mm (Z 900)", "CM4 (11,3) : CP 12 stock (0 contrecoll.)", "J6 unique (15) + FN4 (CP5) + E2 (11,3)", "Ta14 (18×18) : butée Tv4 (Y 300)"],
     "M4 coiffe J6 et CM4 (11,3mm) et affleure PTa (Z 900). FN4 ferme N4 côté cuisine sous Ta14 (0 débord).",
     "Ta8a/b + Ta22a/b (3,5×25/4×30) + W1/W2 (2× 4×50 à 17° PTa→M4 + PU) + arête M4–PTa.",
     "J6 unique en 6.1 → N4 en 7.1 → collage M4 + liaison W1/W2 PTa en 7.2."),
    ("C5", "Penderie · plate-forme M5 (Z 0–1125)", "EST", (-15, 875, -15, 1155),
     ["LM", "L3", "L4", "PS", "PSb", "FPb", "FPh", "PP", "FM1", "FM3", "Tv3", "J6", "Ta12", "Ta13", "M5"],
     ["M5 (21) : 487 × 450 × 21mm (entaille J6)", "J5+J6 (15) : unique, entaille M5 15×199,5", "FPb/FPh (CP 5) : fond pare-vapeur X 0", "PS/PSb (11,3) + PP (15, jeu 3mm)"],
     "M5 (Y 363–850) s'enfile par le salon sur J6 déjà posée, et coiffe FM1, Tv3, Ta12, Ta13, zone J5.",
     "FPb/FPh cordon MS (0 vis X 0) ; 3× 4×40 M5→FM1/Tv3 ; 6× 4×30 Ta12/Ta13 ; EQ1–EQ4.",
     "FM1/FM3 (3.2) → sol/PS/FPb/FPh (3.3) → J6 (6.1) → Tv3 + enfilage M5 (8.1) → PP (11.1)."),
    ("C6", "J6 pleine (ex-N5 fermée) · marche M6 (Z 900–1350)", "EST", (230, 580, 880, 1380),
     ["J6", "J10", "CL2", "CM6", "Tm6", "E3", "Ta1", "Ta2", "Ta15", "Ta17", "Ta11", "Ta23", "M6"],
     ["M6 (21) : 187,5 × 450 × 21mm (Z 1350)", "CM6 (11,3) : CP 12 stock (0 contrecoll.)", "E3 (11,3) : traverse CL2 (Y 363)", "Ta23 (18×18) : standard (sans N5)"],
     "M6 coiffe CM6 (11,3mm) + joue J6 pleine (sans fenêtre N5, V7 réglé) + Tm6. Ta15 sous M5 renforcé.",
     "Ta15-M5 (4× 3,5×25 biais) + Ta11/Ta23 (4×30 sous M6) + 2× 4×40 M6→Tm6 (lamage+bouchons) + D3.",
     "Ta17 sur J10 (2.1) → J10+Ta15+E3+CM6 (9.1) → collage M6 (9.2) ; essai 120 kg après 24h."),
    ("C7", "Étagère E4 · marche M7 (Z 900–1575)", "EST", (160, 460, 880, 1605),
     ["J6", "J10", "CL2", "CM7", "E4", "Ta3", "Ta4", "Ta16", "Ta18", "Ta24", "M7"],
     ["M7 (21) : 187,5 × 450 × 21mm (Z 1575)", "CM7 (11,3) : CP 12 hors N5", "E4 (11,3) : traverse CL2 (Y 363,7)", "Ta24 (18×18) : nez sous M7"],
     "M7 coiffe CM7 (11,3mm) et J6/J10 ; E4 glissée à travers la fenêtre haute de CL2 sur Ta3/Ta4/Ta16/Ta18.",
     "Ta18 arrière J10 (3,5×20, 2.1) ; Ta3/Ta4/Ta16 (3,5×25/4×30) ; Ta24 (4×30 sous M7) + D3.",
     "J10+Ta18 (2.1/9.1) → Ta3/Ta4/Ta16+E4+CM7 (9.1) → collage M7 (9.2) ; essai 120 kg après 24h."),
    ("C8", "Marche oblique M8 · TQ1+PL1/PL2 (Z 1300–2030)", "EST", (-10, 270, 1300, 2050),
     ["J6", "J10h", "E5", "CM8", "Ta5", "Ta6", "Ta25", "M8", "TQ1", "PL1", "PL2"],
     ["M8 (21) : oblique 7,68° (brut 450×184,5)", "TQ1 (40×40×3) : 390 X / 393,5mm réel", "PL1/PL2 (40×3) : soudées TQ1", "E5 (11,3) + CM8 (11,3mm CP 12)"],
     "M8 repose sur Ta25 (CM8→E5→Ta5/Ta6) + TQ1 (aile sous M8, soudée PL1/PL2 fixées sur S1).",
     "4× 4×20 (TQ1→M8, prise 17mm) + 4× 4×30 (PL1/PL2→S1 Z 1955/1980) + 3× 4×30 (Ta25→M8).",
     "À blanc → percer/fixer S1 → coller + 24h → déposer étai CL2 → ESSAI 120 kg (10.1)."),
]


def _draw_caisson_card(pg, rect, spec):
    cid, titre, vue, win, keys, pcs, recouvre, vis_txt, ordre = spec
    x, y, w, h = rect
    ax_bg = pg.fig.add_axes((x, y, w, h))
    ax_bg.set_xlim(0, 1); ax_bg.set_ylim(0, 1); ax_bg.axis("off")
    ax_bg.add_patch(Rectangle((0, 0), 1, 1, fc="#fafafa", ec="#444", lw=0.75))
    ax_bg.add_patch(Rectangle((0, 0.89), 1, 0.11, fc="#222", ec="none"))
    pg.text(ax_bg, 0.025, 0.945, f"{cid} — {titre}", fontsize=6.8, color="white", weight="bold", va="center")

    # Mini coupe schématique à gauche (38 % largeur carte)
    ad = pg.fig.add_axes((x + 0.012, y + 0.025, w * 0.37, h * 0.82))
    ad.set_aspect("equal", adjustable="box")
    h0, h1, z0, z1 = win
    for k in keys:
        p = M.PIECES[k]
        b = p.box
        if vue == "SUD":
            u0, u1, v0, v1 = b[0], b[1], b[4], b[5]
        else:
            u0, u1, v0, v1 = -b[3], -b[2], b[4], b[5]
            h0, h1 = -win[1], -win[0]
        if vue == "EST":
            u0, u1 = -b[3], -b[2]
        ad.add_patch(Rectangle((u0, v0), u1 - u0, v1 - v0, fc=_mat_col(p.mat), ec="#222", lw=0.55, alpha=0.92, zorder=2))
    if vue == "SUD":
        ad.set_xlim(win[0], win[1]); ad.set_ylim(win[2], win[3])
    else:
        ad.set_xlim(-win[1], -win[0]); ad.set_ylim(win[2], win[3])
    ad.axis("off")
    # Étiquettes compactes sans collision sur les pièces majeures du schéma
    items = []
    for k in keys:
        b = M.PIECES[k].box
        cx = (b[0] + b[1]) / 2 if vue == "SUD" else -(b[2] + b[3]) / 2
        cz = (b[4] + b[5]) / 2
        if k.startswith(("M", "CM", "E", "J", "C", "T", "P", "F", "L")) and len(k) <= 4:
            items.append((k, (cx, cz)))
    seen = set()
    for k, (px, pz) in items:
        if k in seen:
            continue
        seen.add(k)
        if k.startswith(("M", "CT", "CL", "TQ", "PL")) or k in ("J3", "J5", "J6", "E1", "E2", "E3", "E4", "E5", "E7", "E8", "CM1", "CM2", "CM3", "CM4", "CM6", "CM7", "CM8", "PP"):
            offs = [(-1.0, 0.0)] if k == "PL2" else ([(1.0, 0.0)] if k == "PL1" else [(0.0, 0.0), (0.0, 0.7), (0.8, 0.0), (-0.8, 0.0), (0.0, -0.7)])
            auto_label(pg, ad, k, (px, pz), fs=4.7, offs=offs)

    # Détails texte structurés à droite (59 % largeur carte)
    tx = 0.415
    yy = 0.855
    pg.text(ax_bg, tx, yy, "Pièces & coupes :", fontsize=5.7, weight="bold", color="#222", va="top")
    yy -= 0.056
    for ln in pcs:
        pg.text(ax_bg, tx + 0.01, yy, "• " + ln, fontsize=5.2, color="#222", va="top")
        yy -= 0.050
    yy -= 0.022
    pg.text(ax_bg, tx, yy, "Qui recouvre qui :", fontsize=5.7, weight="bold", color="#7a4e00", va="top")
    yy -= 0.052
    import textwrap
    for ln in textwrap.wrap(recouvre, 56):
        pg.text(ax_bg, tx + 0.01, yy, ln, fontsize=5.1, color="#333", va="top")
        yy -= 0.045
    yy -= 0.018
    pg.text(ax_bg, tx, yy, "Vis & colle (joint) :", fontsize=5.7, weight="bold", color="#1a5e2a", va="top")
    yy -= 0.052
    for ln in textwrap.wrap(vis_txt, 56):
        pg.text(ax_bg, tx + 0.01, yy, ln, fontsize=5.1, color="#333", va="top")
        yy -= 0.045
    yy -= 0.018
    pg.text(ax_bg, tx, yy, "Ordre :", fontsize=5.7, weight="bold", color="#1f4fd8", va="top")
    yy -= 0.050
    for ln in textwrap.wrap(ordre, 56):
        pg.text(ax_bg, tx + 0.01, yy, ln, fontsize=5.1, color="#1f4fd8", va="top")
        yy -= 0.044


@chap("B:4.7", "Atelier : fiches caissons C1 à C8")
def b47_caissons(n):
    pages = []
    rects = [(0.035, 0.51, 0.455, 0.37), (0.51, 0.51, 0.455, 0.37),
             (0.035, 0.125, 0.455, 0.37), (0.51, 0.125, 0.455, 0.37)]
    for pi, chunk in enumerate((CAISSON_SPECS[:4], CAISSON_SPECS[4:])):
        lot = "C1 à C4 (volée 1)" if pi == 0 else "C5 à C8 (penderie & volée 2)"
        pg = Page(f"Atelier B:4.7 : Fiches par caisson — {lot}", "B:4.7", n + pi,
                  sub="Éclaté / coupe, cotes de coupe, recouvrements , vis/colle par joint et ordre de montage")
        for rect, spec in zip(rects, chunk):
            _draw_caisson_card(pg, rect, spec)
        pg.note("INFO", "Méthode unique : colle D3 + tasseau vissé à plat — jamais de vis dans un chant de 5 ou 11,3 mm. Contrôler équerrage à blanc (7.1 / 9.1) ; essai charge 120 kg après S1 + collage + 24 h (10.1).")
        pages.append(pg)
    return pages


# ------------------------------------------------------------------ Document C, chap. 1.8 : Feuille de traçage mur + sol
@chap("C:1.8", "Feuille de traçage chantier (mur + sol)")
def c18_tracage(n):
    pg = Page("Feuille de traçage chantier : mur (X = 0) et sol (Z = 0) — cotes cumulées", "C:1.8", n,
              sub="Plan unique d'implantation : ossature, tasseaux, ancrages garde-corps, lisses de sol et nez oblique depuis Y = 0 / X = 0")

    # Gauche : mur X = 0 (vue EST : -Y horizontal, Z vertical)
    am = pg.fig.add_axes((0.055, 0.15, 0.43, 0.72)); am.set_aspect("equal", adjustable="box")
    for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
        if y0 > 1050 or y1 < -980:
            continue
        am.add_patch(Rectangle((-y1, z0), y1 - y0, min(z1, 2320) - z0, fc=lib.ORANGE, ec="#a55a00", lw=0.5, alpha=0.45, zorder=1))
        if k not in ("TR2", "TR3"):
            pg.text(am, -(y0 + y1) / 2, min(2260, (z0 + min(z1, 2320)) / 2), k, fontsize=4.8, ha="center", va="center", weight="bold", color="#7a3e00", zorder=2)
    for fk, (fy0, fy1, fz0, fz1) in M.FENETRES.items():
        am.add_patch(Rectangle((-fy1, fz0), fy1 - fy0, fz1 - fz0, fc=lib.BLEU, ec="#3b8aa3", lw=0.7, alpha=0.5, zorder=1.5))
        pg.text(am, -(fy0 + fy1) / 2, (fz0 + fz1) / 2, fk, fontsize=5.5, ha="center", va="center", color="#1a5e75", weight="bold", zorder=2.5)
    for tk in ("FM1", "FM2", "FM3", "Tm6", "L7"):
        b = M.PIECES[tk].box
        am.add_patch(Rectangle((-b[3], b[4]), b[3] - b[2], b[5] - b[4], fc="#333", ec="#000", lw=0.7, alpha=0.82, zorder=3))
        pg.text(am, -(b[2] + b[3]) / 2, (b[4] + b[5]) / 2, tk, fontsize=5.0, ha="center", va="center", color="white", weight="bold", zorder=4)
    for _, fy, fz, _, _ in M.FPOINTS:
        am.plot([-fy], [fz], marker="o", ms=3.0, mfc="white", mec="#d62728", mew=0.9, zorder=5)
    am.plot([-M.DECROCHE_TOIT["y"]], [M.DECROCHE_TOIT["z_mur"]], marker="v", ms=3.5, mfc="#2a6f97", mec="white", mew=0.5, zorder=5)
    for zc in M.GARDE_CORPS["ancrages"]["A-GC3"]["z"]:
        am.plot([-M.GARDE_CORPS["ancrages"]["A-GC3"]["y"]], [zc], marker="s", ms=3.0, mfc="#1a9641", mec="white", mew=0.5, zorder=5)
    am.plot([-M.GARDE_CORPS["ancrages"]["A-GC4"]["y"]], [M.GARDE_CORPS["ancrages"]["A-GC4"]["z"][0]], marker="s", ms=3.2, mfc="#7b1fa2", mec="white", mew=0.5, zorder=5)
    am.axvline(0, color="#c0504d", lw=0.9, ls="--", zorder=2.2)
    am.axhline(0, color="#111", lw=1.0, zorder=2.2)
    pg.text(am, 0.5, 1.02, "MUR GAUCHE (X = 0) : montants, traverses, tasseaux & ancrages", transform=am.transAxes, ha="center", fontsize=6.7, weight="bold")
    ticks(am, [-850, -417, -205, 0, 195, 950], [0, 855, 975, 1033, 1104, 1329, 2025], "Y cumulé depuis 0 (mm)", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    lib.positions(am, [-850, -805, -417, -205, 0, 195, 950], [0, 855, 975, 1033, 1104, 1329, 2025], fx=lambda v: f"{-v:g}", tol=65, tolx=115, rot=0)
    am.set_xlim(-1060, 1020); am.set_ylim(-60, 2360)
    pg.triad(am, None, [(-1, 0, "Y"), (0, 1, "Z")], 0, cote="gauche")

    # Droite haut : sol Z = 0 (vue DESSUS : X horizontal, -Y vertical)
    as_ = pg.fig.add_axes((0.555, 0.34, 0.41, 0.53)); as_.set_aspect("equal", adjustable="box")
    as_.set_xlim(-90, 1340); as_.set_ylim(-990, 980)
    for k in ("LM", "L1", "L2", "L3", "L4", "L5", "L6", "AP1", "AP2", "AP3", "AP4", "J5", "J6", "CL2"):
        b = M.PIECES[k].box
        fc = "#cfa968" if M.PIECES[k].mat.startswith("Sapin") else "#d9d9d9"
        as_.add_patch(Rectangle((b[0], -b[3]), b[1] - b[0], b[3] - b[2], fc=fc, ec="#222", lw=0.7, alpha=0.88, zorder=2))
        auto_label(pg, as_, k, ((b[0] + b[1]) / 2, -(b[2] + b[3]) / 2), fs=4.9, offs=[(0, 0), (1.1, 0.4), (-1.1, 0.4), (0, -0.9), (0, 0.9)])
    for vx, vy in M.SOLVIS:
        as_.plot([vx], [-vy], marker="o", ms=2.6, mfc="white", mec="#1f4fd8", mew=0.8, zorder=4)
    as_.axvline(0, color="#c0504d", lw=0.9, ls="--", zorder=1.5)
    as_.axhline(0, color="#c0504d", lw=0.8, ls=":", zorder=1.5)
    dim(pg, as_, (1200, -850), (1240, -850), -95, "marge 40", fs=5.2)
    pg.text(as_, 0.5, 1.02, "PLANCHER (Z = 0) : lisses LM/L1–L6, pieds AP1–AP4, J5/J6/CL2", transform=as_.transAxes, ha="center", fontsize=6.6, weight="bold")
    ticks(as_, [0, 45, 450, 585, 836, 1240], [-850, -562.5, -250, 0, 350, 920], "X depuis mur (mm)", "Y cumulé (mm)", yfmt=lambda v: f"{-v:g}")
    lib.positions(as_, [0, 45, 450, 585, 836, 1240], [-850, -562.5, -250, 0, 350, 920], fy=lambda v: f"{-v:g}", tol=125, tolx=140, rot=0)
    pg.triad(as_, None, [(1, 0, "X"), (0, 1, "−Y")], 0)

    # Droite bas : cartouche traçage nez oblique & checklist
    ab = pg.fig.add_axes((0.545, 0.13, 0.425, 0.165)); ab.set_xlim(0, 1); ab.set_ylim(0, 1); ab.axis("off")
    ab.add_patch(Rectangle((0, 0), 1, 1, fc="#f7f7f7", ec="#444", lw=0.7))
    pg.text(ab, 0.022, 0.91, "TRACÉ NEZ OBLIQUE (7,68° — Y = 0,1348·X) & PROTOCOLE PERÇAGE", fontsize=6.0, weight="bold", color="#222", va="top")
    pg.text(ab, 0.022, 0.72, "• Cotes Y du nez depuis le mur (X=0) : X 45 → Y 6,1 · X 225 → Y 30,3 · X 405 → Y 54,6 · X 450 → Y 60,7mm", fontsize=5.0, color="#222", va="top")
    pg.text(ab, 0.022, 0.54, "• Avant toute vis murale : trous tests Ø2mm sur axes MC2 (−950), MC1 (−195), V1 (417), V3 (855),", fontsize=5.0, color="#222", va="top")
    pg.text(ab, 0.042, 0.40, "TR2 (1033 — FM1 H 89), TR3 (997)", fontsize=5.0, color="#222", va="top")
    pg.text(ab, 0.022, 0.24, "• Pare-vapeur X=0 : bande Tescon sous FM1/FM2/FM3/L7 + patch sous chaque vis", fontsize=4.8, color="#c0504d", weight="bold", va="top")
    pg.text(ab, 0.042, 0.11, "Vis bout L1/L2 à X 1200mm · 26 vis 5×70 (avec L6) · Réservations câbles avant 4.1", fontsize=4.8, color="#c0504d", weight="bold", va="top")
    return [pg]


# ------------------------------------------------------------------ Document C, chap. 1.9 : Descentes de charges & Mode route
@chap("C:1.9", "Descentes de charges et mode route")
def c19_charges_route(n):
    pg = Page("Descentes de charges et schéma « mode route »", "C:1.9", n,
              sub="Chemin des efforts C7–C8 → plan → appuis → sol et verrouillages obligatoires avant roulage")

    # Gauche : vue EST descentes de charges P1.4
    ac = pg.fig.add_axes((0.055, 0.14, 0.43, 0.73)); ac.set_aspect("equal", adjustable="box")
    keys_dc = ["M8", "TQ1", "PL1", "M7", "M6", "M5", "J5", "J6", "J7", "J8", "J9", "J10b", "J10", "J10h",
               "CL2", "E3", "E4", "E5", "PT", "L7", "Tv6", "Ta26", "Tv4", "Tv5", "AP1", "AP2", "AP3", "AP4", "FRIGO"]
    lib.draw_vue(pg, ac, "EST", pieces=set(keys_dc))
    # Flèches de descente de charges (rouge = chemin porteur)
    for x0, z0, x1, z1, txt in [
        (-100, 1980, -100, 1810, "120 kg M8\n→ TQ1+PL1/2 (S1)"),
        (-280, 1620, -280, 1140, "C7–C8 → J8/J9 + CL2\n(+ J10h sur FM2/CL2)"),
        (-200, 1080, -200, 905, "→ PT (Z 882–900)"),
        (228, 860, 228, 690, "Tv6 + Ta26 + EQ-L7\n(reprise L7 365mm)"),
        (-275, 830, -275, 45, "AP2 (sous Tv4)\npion Ø8 + MS → sol"),
        (890, 830, 890, 45, "AP3/AP4 → sol\n(AP4 : 0 vis mur)"),
    ]:
        ac.annotate("", xy=(x1, z1), xytext=(x0, z0), zorder=8,
                    arrowprops=dict(arrowstyle="-|>,head_length=0.45,head_width=0.25", color="#c0504d", lw=1.4))
    pg.text(ac, -100, 2005, "M8 (120 kg) → TQ1+PL1/2\n+ Ta25 (CM8→E5)", fontsize=5.2, ha="center", va="bottom", weight="bold", color="#900", bbox=dict(fc="#fff8f8", ec="#c0504d", lw=0.5, pad=0.8), zorder=9)
    pg.text(ac, -350, 1320, "Descente C7–C8\nsur PT via J8/J9 + CL2", fontsize=5.2, ha="center", va="center", weight="bold", color="#900", bbox=dict(fc="#fff8f8", ec="#c0504d", lw=0.5, pad=0.8), zorder=9)
    pg.text(ac, 260, 745, "L7 (365mm) → Tv6\n+ Ta26 + EQ-L7\n(+19mm sur FRIGO)", fontsize=5.0, ha="left", va="top", weight="bold", color="#1a5e2a", bbox=dict(fc="#f5fbf6", ec="#1a5e2a", lw=0.5, pad=0.8), zorder=9)
    pg.text(ac, -220, 520, "Tv5 : RAIDISSEUR SEUL\n(0 appui au sol !)", fontsize=5.0, ha="center", va="center", weight="bold", color="#7a4e00", bbox=dict(fc="#fff7e6", ec="#b58900", lw=0.5, pad=0.8), zorder=9)
    pg.text(ac, 905, 450, "AP3 / AP4\npions Ø8 + MS\n(sol)", fontsize=5.0, ha="center", va="center", weight="bold", color="#1f4fd8", bbox=dict(fc="#f3f6fc", ec="#1f4fd8", lw=0.5, pad=0.8), zorder=9)
    ticks(ac, [-400, 0, 345, 920], [0, 818, 900, 1554, 1800, 2030], "Y (mm)", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    ac.set_xlim(-580, 1080); ac.set_ylim(-60, 2180)
    pg.text(ac, 0.5, 1.02, "DESCENTES DE CHARGES : C7–C8 → PT → APPUIS → SOL", transform=ac.transAxes, ha="center", fontsize=6.5, weight="bold")
    pg.triad(ac, None, [(-1, 0, "Y"), (0, 1, "Z")], 0, cote="gauche")

    # Droite : perspective SE « mode route » P1.1
    ar = pg.fig.add_axes((0.50, 0.22, 0.47, 0.65))
    iso.draw_iso(pg, ar, "SE", keys=[k for k in M.PIECES if k not in ("PL1", "PL2")], color_mode="gris", ossature=False, fenetres=False, evier=True)
    xl = ar.get_xlim(); ar.set_xlim(xl[0] - 180, xl[1] + 80); ar.axis("off")
    iso.triad_iso(pg, ar, "SE")
    pts_route = [
        ("Push-lock T1", (644, 850, 137), (-1.4, -0.5), "#c0504d"),
        ("Push-lock T2", (644, 850, 355), (-1.5, -0.2), "#c0504d"),
        ("Push-lock T3", (644, 850, 558), (-1.5, 0.3), "#c0504d"),
        ("Push-lock PP", (239, 850, 565), (-1.2, -0.9), "#c0504d"),
        ("Push-lock PEv", (600, -636, 475), (1.3, 0.2), "#c0504d"),
        ("Butée frigo (X 600)", (595, -260, 120), (1.4, -0.7), "#1f4fd8"),
        ("Rebords E3–E5 (12–15mm)", (220, 160, 1345), (-1.5, 0.55), "#1a5e2a"),
        ("Évier silicone+pattes", (320, -650, 912), (1.3, 0.75), "#1f4fd8"),
    ]
    for lbl, xyz, off, col in pts_route:
        px, py = iso.proj("SE", *xyz)
        ar.plot([px], [py], marker="o", ms=3.5, mfc="white", mec=col, mew=1.1, zorder=8)
        ar.annotate(lbl, xy=(px, py), xytext=(px + off[0] * 180, py + off[1] * 180), fontsize=5.1, weight="bold", color=col,
                    bbox=dict(fc="white", ec=col, lw=0.45, pad=0.7),
                    arrowprops=dict(arrowstyle="-", color=col, lw=0.6), ha="center", va="center", zorder=9)
    pg.text(ar, 0.5, 1.02, "MODE ROUTE : 5 loquets, butée frigo, rebords & pieds", transform=ar.transAxes, ha="center", fontsize=6.5, weight="bold")

    # Bandeau récapitulatif mode route
    pg.note("ATTENTION", f"3 protocoles d'essai (C:3.4) : marches 120 kg (≤ 2,0 / ≤ 0,5 mm) · plan PT/Tv4 (charge d'usage à fixer) · corde (traction horiz.).\nROULAGE INTERDIT sans (13.2) : 5 push-locks ({', '.join(M.MODE_ROUTE['loquets'])}), butée frigo, rebords E3–E5 (à détailler), pions Ø8/MS, évier bridé, équilibre G/D.")
    return [pg]
