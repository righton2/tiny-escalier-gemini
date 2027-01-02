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
    ("C1", "Caisson fermé C1 · marche M1 (Z 0–225)", "SUD", (820, 1280, -15, 255),
     ["L1", "L2", "J14n1", "J12s1", "CM1", "CM2", "Ta9", "Ta19", "Ta29a", "Ta29b", "Tp1a", "Tp1b", "Tp2a", "Tp2b", "M1"],
     ["M1 (21) : coiffante (200 × 550 × 21mm)", "CM1 / CM2 (11,3) : CP 12 stock (0 contrecoll.)", "J12s (sud) / J14n (nord) (11,3) : filent à Z 0", "Tp1a–Tp2b + Ta29a/b (18×18) : devant L1/L2"],
     "M1 coiffe CM1, CM2, J12s et J14n (C1 fermé 4 côtés, filant à Z 0 devant L1/L2). Option 1 : N1 supprimée.",
     "Ta9/Ta19/Ta29 (3,5×25) + Tp1/2 (4×40 par haut ouvert) ; M1 par dessus 4×30 (lamage Ø10×6 + bouchons).",
     "Atelier 2.1 (taquets) → à blanc 7.1 → Tp1–2 + D3 7.2 → pose M1 par dessus."),
    ("C2", "Caisson fermé C2 · marche M2 (Z 0–450)", "SUD", (820, 1080, -15, 480),
     ["L1", "L2", "J14n2", "J12s", "CM2", "CM3", "Ta10", "Ta20", "Ta30a", "Ta30b", "Tp3a", "Tp3b", "Tp7a", "Tp7b", "M2"],
     ["M2 (21) : coiffante (200 × 550 × 21mm)", "CM2 / CM3 (11,3) : montants C2 (coulisses CM3)", "J12s (sud) / J14n (nord) (11,3) : filent à Z 0", "Tp3/Tp7 + Ta30a/b (18×18) : devant L1/L2"],
     "M2 coiffe CM2, CM3, J12s et J14n (C2 fermé 4 côtés ; option trappe M2 vissée sans D3). N2–N3 supprimées.",
     "Ta10/Ta20/Ta30 (3,5×25) + Tp3/Tp7 (4×40 haut ouvert) ; M2 par dessus 4×30 (lamage+bouchons ou trappe).",
     "Coulisses CM3 (2.2) → à blanc 7.1 → Tp3/Tp7 + D3 7.2 → pose M2 par dessus."),
    ("C3", "Tiroirs T1–T3 · marche M3 (Z 0–675)", "SUD", (430, 880, -15, 705),
     ["L1", "L2", "L5", "J14n3", "J12s3", "J5", "CM3", "Tv1", "Tv2", "Ta7", "Ta21", "CT1", "CT2", "CT3", "M3"],
     ["M3 (21) : coiffante (200 × 550 × 21mm)", "Tv1 / Tv2 (27×45 plat) : cadre haut", "CM3 / J12s3 (11,3) + J5 (15) : joues tiroirs", "CT1–CT3 (362,7mm) + T1–T3 (15)"],
     "M3 coiffe J5, CM3, J12s, J14n, Tv1 et Tv2 (27×45 plat, jeu CT3 = 6mm). J12s ferme le bas sud jusqu'au sol Z 0.",
     "Ta7 (J6) + Ta21 (CM3) + Tv1/Tv2 (4×40 sous M3) + 36× 3,5×10 coulisses (2.2) + 4×50 Tv2→Tv1.",
     "J6 + CM3 (coulisses à plat 2.2) → cadre/M3 7.1–7.2 → CT1–CT3 en 11.1."),
    ("C4", "Niche N4 (538,7mm) · marche M4 (Z 0–900)", "SUD", (430, 680, -15, 930),
     ["L1", "L5", "J14n", "J5", "J6", "CM4", "E2", "Ta8", "Ta14", "Ta22", "M4", "PTa"],
     ["M4 (21) : 200 × 550 × 21mm (Z 900)", "CM4 (11,3) : CP 12 stock (0 contrecoll.)", "J6 unique (15) + J14n fond (11,3) + E2 (11,3)", "Ta14 (18×18) : Y 311,3–329,3 sous M4"],
     "M4 coiffe J6, CM4 et J14n (11,3mm) et affleure PTa (Z 900). N4 libre sur 538,7mm ; J14n ferme côté frigo.",
     "Ta8 + Ta22 (3,5×25/4×30) + W1/W2 (2× 4×50 à 17° PTa→M4 + PU) + arête M4–PTa.",
     "J6 unique en 6.1 → N4/J14n en 7.1 → collage M4 + liaison W1/W2 PTa en 7.2."),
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
     ["M8 (21) : oblique 7,68° (brut 450×184,5)", "TQ1 (40×40×3) : 390 X / 393,5mm réel", "PL1/PL2 (40×3, L 260) : soudées TQ1", "E5 (11,3) + CM8 (11,3mm CP 12)"],
     "M8 repose sur Ta25 (CM8→E5→Ta5/Ta6) + TQ1 (aile sous M8, soudée PL1/PL2 fixées sur S1 + capots V5 CP 12).",
     "4× 4×20 (TQ1→M8, prise 17mm) + 4× 5×30 (PL1/PL2→S1 Z 1965/1990, Ø5,5/Ø3,2) + 3× 4×30 (Ta25→M8).",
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
    if vue != "SUD":
        h0, h1 = -win[1], -win[0]
    for k in keys:
        p = M.PIECES[k]
        b = p.box
        u0, u1, v0, v1 = (b[0], b[1], b[4], b[5]) if vue == "SUD" else (-b[3], -b[2], b[4], b[5])
        ad.add_patch(Rectangle((u0, v0), u1 - u0, v1 - v0, fc=_mat_col(p.mat), ec="#222", lw=0.55, alpha=0.92, zorder=2))
    ad.set_xlim(h0, h1); ad.set_ylim(z0, z1)
    ad.axis("off")
    # Étiquettes compactes sans collision sur les pièces majeures du schéma (centroïde recadré dans win)
    items = []
    for k in keys:
        b = M.PIECES[k].box
        u0, u1, v0, v1 = (b[0], b[1], b[4], b[5]) if vue == "SUD" else (-b[3], -b[2], b[4], b[5])
        ch0, ch1 = max(u0, h0), min(u1, h1)
        cv0, cv1 = max(v0, z0), min(v1, z1)
        if ch0 >= ch1 or cv0 >= cv1:
            continue
        cx, cz = (ch0 + ch1) / 2, (cv0 + cv1) / 2
        if k.startswith(("M", "CM", "E", "J", "C", "T", "P", "F", "L")) and (len(k) <= 4 or k in ("J12s1", "J12s3", "J14n1", "J14n2", "J14n3")):
            items.append((k, (cx, cz)))
    seen = set()
    labeled_keys = set()
    for k, (px, pz) in items:
        if k in seen:
            continue
        seen.add(k)
        if (k.startswith(("M", "CT", "CL", "TQ", "PL"))
            or k in ("J12s", "J12s1", "J12s3", "J14n", "J5", "J6", "J10", "J10h", "E2", "E3", "E4", "E5",
                     "CM1", "CM2", "CM3", "CM4", "CM6", "CM7", "CM8", "PP", "PTa", "PS",
                     "Tv1", "Tv2", "Tv3", "FM1", "FM3", "Tm6")):
            offs = ([(-1.0, 0.0)] if k == "PL2" else
                    [(1.0, 0.0)] if k == "PL1" else
                    [(-1.1, 0.0), (-0.8, 0.7)] if k == "PTa" else
                    [(0.9, 0.0), (0.0, 0.7)] if k == "M4" else
                    [(0.0, 0.0), (0.0, 0.7), (0.8, 0.0), (-0.8, 0.0), (0.0, -0.7), (-0.9, 0.7), (0.9, -0.7)])
            if auto_label(pg, ad, k, (px, pz), fs=4.4, offs=offs):
                labeled_keys.add(k)
    # Mention compacte des pièces dessinées sans étiquette (taquets 18×18, lisses/fonds)
    unlbl = [k for k in keys if k not in labeled_keys]
    if unlbl:
        ul_txt = "Non étiqu. : " + ", ".join(unlbl)
        pg.text(ax_bg, 0.025, 0.022, ul_txt[:62] + ("…" if len(ul_txt) > 62 else ""), fontsize=3.9, color="#666", va="bottom")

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
                  sub="Éclaté / coupe, cotes de coupe, recouvrements, vis/colle par joint et ordre de montage")
        for rect, spec in zip(rects, chunk):
            _draw_caisson_card(pg, rect, spec)
        pg.note("INFO", "Couleurs : beige clair = bouleau 21 · ocre = sapin · sable = CP 5/12/15 · gris = acier (TQ1/PL) · gris bleuté = Okoumé 18.\nColle D3 + tasseau vissé à plat (0 vis chant 5/11,3mm). Essai 120 kg après S1 + collage + 24h (10.1).")
        pages.append(pg)
    return pages


# ------------------------------------------------------------------ Document C, chap. 1.8 : Feuille de traçage mur + sol
@chap("C:1.8", "Feuille de traçage chantier (mur + sol)")
def c18_tracage(n):
    pg = Page("Feuille de traçage chantier : mur (X = 0) et sol (Z = 0) — cotes cumulées", "C:1.8", n,
              sub="Plan unique d'implantation : ossature, tasseaux, ancrages garde-corps, lisses de sol et nez oblique depuis Y = 0 / X = 0")

    # Gauche : mur X = 0 (vue EST : -Y horizontal, Z vertical)
    am = pg.fig.add_axes((0.055, 0.15, 0.43, 0.72)); am.set_aspect("equal", adjustable="box")
    # Parements muraux X = 0 : crédence KC6 5 mm (Z 900→~1479 sous Fen-C & gauche) + lambris peuplier 16 mm autour après pose
    am.add_patch(Polygon([(920, 900), (195, 900), (195, 1222), (920, 1222)], fc="#d6f0f5", ec="#1a6f8a", lw=0.55, hatch="..", alpha=0.55, zorder=0.7))
    am.add_patch(Polygon([(195, 900), (-6, 900), (-6, 1479), (195, 1479)], fc="#d6f0f5", ec="#1a6f8a", lw=0.55, hatch="..", alpha=0.55, zorder=0.7))
    am.plot([-6, 195], [1479, 1479], color="#c0504d", lw=0.8, ls="--", zorder=2.3)
    pg.text(am, 580, 1085, "KC6 5 mm", fontsize=4.1, ha="center", va="center", color="#12556b", weight="bold",
            bbox=dict(fc="white", ec="none", alpha=0.75, pad=0.25), zorder=2.4)
    pg.text(am, 95, 1492, "ressaut 11", fontsize=3.8, ha="center", va="bottom", color="#c0504d", weight="bold", zorder=2.4)
    am.add_patch(Rectangle((-1060, 15), 187, 1207, fc="#efe2c8", ec="#8c6d3f", lw=0.4, hatch="...", alpha=0.35, zorder=0.6))
    am.add_patch(Rectangle((-1060, 1695), 187, 2320 - 1695, fc="#efe2c8", ec="#8c6d3f", lw=0.4, hatch="...", alpha=0.35, zorder=0.6))
    am.add_patch(Rectangle((-873, 1736), 873 + 920, 2320 - 1736, fc="#efe2c8", ec="#8c6d3f", lw=0.4, hatch="...", alpha=0.35, zorder=0.6))
    pg.text(am, -966, 2005, "Lambris\n16 mm", fontsize=4.0, ha="center", va="center", color="#6d4c1d", weight="bold",
            bbox=dict(fc="white", ec="none", alpha=0.78, pad=0.25), zorder=2.4)
    for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
        if y0 > 1050 or y1 < -980:
            continue
        am.add_patch(Rectangle((-y1, z0), y1 - y0, min(z1, 2320) - z0, fc=lib.ORANGE, ec="#a55a00", lw=0.5, alpha=0.45, zorder=1))
        if k not in ("TR2", "TR3"):
            ly_t = 1152 if k == "V3" else min(2260, (z0 + min(z1, 2320)) / 2)
            pg.text(am, -(y0 + y1) / 2, ly_t, k, fontsize=4.8, ha="center", va="center", weight="bold", color="#7a3e00",
                    bbox=dict(fc="white", ec="none", alpha=0.78, pad=0.2) if k == "V3" else None, zorder=2.5)
    for fk, (fy0, fy1, fz0, fz1) in M.FENETRES.items():
        am.add_patch(Rectangle((-fy1, fz0), fy1 - fy0, fz1 - fz0, fc=lib.BLEU, ec="#3b8aa3", lw=0.7, alpha=0.5, zorder=1.5))
        pg.text(am, -(fy0 + fy1) / 2, (fz0 + fz1) / 2, fk, fontsize=5.5, ha="center", va="center", color="#1a5e75", weight="bold", zorder=2.5)
    for tk in ("FM1", "FM2", "FM3", "Tm6", "L7"):
        b = M.PIECES[tk].box
        am.add_patch(Rectangle((-b[3], b[4]), b[3] - b[2], b[5] - b[4], fc="#333", ec="#000", lw=0.7, alpha=0.82, zorder=3))
        if tk == "Tm6":
            pg.text(am, -b[3] - 20, (b[4] + b[5]) / 2, tk, fontsize=4.7, ha="right", va="center", color="#222", weight="bold", zorder=4.5)
        elif tk == "FM3":
            pg.text(am, -b[3] - 18, 520, tk, fontsize=4.7, ha="right", va="center", color="#222", weight="bold", zorder=4.5)
        else:
            pg.text(am, -(b[2] + b[3]) / 2, (b[4] + b[5]) / 2, tk, fontsize=5.0, ha="center", va="center", color="white", weight="bold", zorder=4)
    # Repères discrets TR2 (derrière FM1) & TR3 (derrière FM2)
    pg.text(am, -600, 1135, "TR2", fontsize=4.1, color="#7a3e00", ha="center", va="bottom", weight="bold", zorder=4)
    pg.text(am, -210, 945, "TR3", fontsize=4.1, color="#7a3e00", ha="center", va="top", weight="bold", zorder=4)
    for _, fy, fz, _, _ in M.FPOINTS:
        am.plot([-fy], [fz], marker="o", ms=3.0, mfc="white", mec="#d62728", mew=0.9, zorder=5)
    # 2 vis 5×80 de L7 dans MC1 (V21 opt. a RÉGLÉ : Y −195..−160, Z 855..882)
    for fy_l7, fz_l7 in ((-184, 868.5), (-171, 868.5)):
        am.plot([-fy_l7], [fz_l7], marker="o", ms=3.0, mfc="#fff3f3", mec="#d62728", mew=0.95, zorder=5.2)
    am.plot([-M.DECROCHE_TOIT["y"]], [M.DECROCHE_TOIT["z_mur"]], marker="v", ms=3.5, mfc="#2a6f97", mec="white", mew=0.5, zorder=5)
    for zc in M.GARDE_CORPS["ancrages"]["A-GC3"]["z"]:
        am.plot([-M.GARDE_CORPS["ancrages"]["A-GC3"]["y"]], [zc], marker="s", ms=3.0, mfc="#1a9641", mec="white", mew=0.5, zorder=5)
    am.plot([-M.GARDE_CORPS["ancrages"]["A-GC4"]["y"]], [M.GARDE_CORPS["ancrages"]["A-GC4"]["z"][0]], marker="s", ms=3.2, mfc="#7b1fa2", mec="white", mew=0.5, zorder=5)
    am.axvline(0, color="#c0504d", lw=0.9, ls="--", zorder=2.2)
    am.axhline(0, color="#111", lw=1.0, zorder=2.2)
    pg.text(am, 0.5, 1.02, "MUR GAUCHE (X = 0) : ossature, tasseaux, ancrages & parements", transform=am.transAxes, ha="center", fontsize=6.5, weight="bold")
    mz_top = M.MEZZANINE["plancher_z"][1]
    ticks(am, [-850, -417, -205, 0, 195, 950], [0, 855, 975, 1033, 1104, 1329, mz_top], "Y cumulé depuis 0 (mm)", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    lib.positions(am, [-850, -805, -417, -205, 0, 195, 950], [0, 855, 975, 1033, 1104, 1329, mz_top], fx=lambda v: f"{-v:g}", tol=65, tolx=115, rot=0)
    am.set_xlim(-1060, 1020); am.set_ylim(-60, 2360)
    pg.triad(am, None, [(-1, 0, "Y"), (0, 1, "Z")], 0, cote="gauche")

    # Droite haut : sol Z = 0 (vue DESSUS : X horizontal, -Y vertical)
    as_ = pg.fig.add_axes((0.555, 0.34, 0.41, 0.53)); as_.set_aspect("equal", adjustable="box")
    as_.set_xlim(-90, 1340); as_.set_ylim(-990, 980)
    for k in ("LM", "L1", "L2", "L3", "L4", "L5", "AP1", "AP2", "AP3", "AP4", "J5", "J6", "CL2"):
        b = M.PIECES[k].box
        fc = "#cfa968" if M.PIECES[k].mat.startswith("Sapin") else "#d9d9d9"
        as_.add_patch(Rectangle((b[0], -b[3]), b[1] - b[0], b[3] - b[2], fc=fc, ec="#222", lw=0.7, alpha=0.88, zorder=2))
        offs_k = ([(0, -0.85), (1.0, 0)] if k == "CL2" else
                  [(1.0, 0), (0, -0.85)] if k == "AP4" else
                  [(0, 0), (1.1, 0.4), (-1.1, 0.4), (0, -0.9), (0, 0.9)])
        auto_label(pg, as_, k, ((b[0] + b[1]) / 2, -(b[2] + b[3]) / 2), fs=4.9, offs=offs_k)
    # Butées frigo démontables BFr1/BFr2 (retrait socle 80–100, X 520–538, centre 330 libre)
    for bid, by0, by1, lbl_dy in (("BFr1", -330, -210, 0), ("BFr2", 120, 240, 0)):
        as_.add_patch(Rectangle((520, -by1), 18, by1 - by0, fc="#b58900", ec="#4a3700", lw=0.8, alpha=0.95, zorder=3.5))
        for vy_b in (by0 + 25, by1 - 25):
            as_.plot([529], [-vy_b], marker="o", ms=2.1, mfc="white", mec="#7b1fa2", mew=0.65, zorder=4.5)
        as_.annotate(bid, xy=(538, -(by0 + by1) / 2), xytext=(690, -(by0 + by1) / 2 + lbl_dy),
                     fontsize=4.6, weight="bold", color="#7a4e00", va="center", ha="left",
                     bbox=dict(fc="#fff8e1", ec="#b58900", lw=0.35, pad=0.45),
                     arrowprops=dict(arrowstyle="-", color="#b58900", lw=0.5), zorder=5)
    for vx, vy in M.SOLVIS:
        as_.plot([vx], [-vy], marker="o", ms=2.6, mfc="white", mec="#1f4fd8", mew=0.8, zorder=4)
    as_.axvline(0, color="#c0504d", lw=0.9, ls="--", zorder=1.5)
    as_.axhline(0, color="#c0504d", lw=0.8, ls=":", zorder=1.5)
    dim(pg, as_, (1180, -850), (1238.7, -850), -95, "marge 58,7", fs=5.2)
    pg.text(as_, 0.5, 1.02, "PLANCHER (Z = 0) : lisses LM/L1–L5, pieds AP1–AP4, BFr1/BFr2, J5/J6/CL2", transform=as_.transAxes, ha="center", fontsize=6.2, weight="bold")
    ticks(as_, [0, 45, 450, 585, 836, 1240], [-850, -562.5, -250, 0, 350, 920], "X depuis mur (mm)", "Y cumulé (mm)", yfmt=lambda v: f"{-v:g}")
    lib.positions(as_, [0, 45, 450, 585, 836, 1240], [-850, -562.5, -250, 0, 350, 920], fy=lambda v: f"{-v:g}", tol=125, tolx=140, rot=0)
    pg.triad(as_, None, [(1, 0, "X"), (0, 1, "−Y")], 0)

    # Droite bas : cartouche traçage nez oblique & légende symboles
    ab = pg.fig.add_axes((0.545, 0.125, 0.425, 0.18)); ab.set_xlim(0, 1); ab.set_ylim(0, 1); ab.axis("off")
    ab.add_patch(Rectangle((0, 0), 1, 1, fc="#f7f7f7", ec="#444", lw=0.7))
    pg.text(ab, 0.022, 0.94, "TRACÉ NEZ OBLIQUE (7,68° — Y = 0,1348·X), PERÇAGE & PAREMENTS", fontsize=5.6, weight="bold", color="#222", va="top")
    pg.text(ab, 0.022, 0.78, "• Nez depuis mur (X=0) : X 45 → Y 6,1 · X 225 → Y 30,3 · X 405 → Y 54,6 · X 450 → Y 60,7 mm", fontsize=4.65, color="#222", va="top")
    pg.text(ab, 0.022, 0.62, "• Trous tests Ø2 mm avant vis mur : MC2 (−950), MC1 (−195), V1 (417), V3 (855), TR2 (1033), TR3 (997)", fontsize=4.65, color="#222", va="top")
    pg.text(ab, 0.022, 0.46, "• Symboles : ○ rouge = 5×80 (F1–F15 + 2 L7/MC1) · ○ bleu = 5×70 sol (23) · ○ violet = 4×40 BFr1/BFr2 (4)", fontsize=4.55, color="#1d2d44", weight="bold", va="top")
    pg.text(ab, 0.022, 0.30, "• Ancrages : ■ vert = A-GC3 (TR1) + M-Cr X 60 (3× 6×90) · ■ violet = A-GC4 (V1) · ▼ bleu = toit X 32 (Y 850)", fontsize=4.5, color="#333", va="top")
    pg.text(ab, 0.022, 0.14, "• Pare-vapeur X=0 : Tescon + patch vis · KC6 5 mm & lambris 16 mm autour posés APRÈS escalier (0 derrière frigo/L7)", fontsize=4.45, color="#c0504d", weight="bold", va="top")
    return [pg]


# ------------------------------------------------------------------ Document C, chap. 1.9 : Descentes de charges & Lot mode route
@chap("C:1.9", "Descentes de charges et mode route")
def c19_charges_route(n):
    # ---- Page 1 : Descentes de charges (EST) + Perspectives SE (salon) & NE (cuisine / escalier haut)
    pg1 = Page("Descentes de charges et repérage « mode route » (SE / NE)", "C:1.9", n,
               sub="Chemin des efforts C7–C8 → plan → sol et vues 3D des points verrouillés (salon et cuisine)")

    ac = pg1.fig.add_axes((0.055, 0.145, 0.43, 0.72)); ac.set_aspect("equal", adjustable="box")
    keys_dc = ["M8", "TQ1", "PL1", "M7", "M6", "M5", "J5", "J6", "J7", "J8", "J9", "J10b", "J10", "J10h",
               "CL2", "E3", "E4", "E5", "PT", "L7", "Tv6", "Ta26", "Tv4", "Tv5", "AP1", "AP2", "AP3", "AP4", "FRIGO"]
    lib.draw_vue(pg1, ac, "EST", pieces=set(keys_dc))
    for x0, z0, x1, z1 in [
        (-100, 1980, -100, 1810),
        (-280, 1620, -280, 1140),
        (-200, 1080, -200, 905),
        (228, 860, 228, 690),
        (-275, 830, -275, 45),
        (890, 830, 890, 45),
    ]:
        ac.annotate("", xy=(x1, z1), xytext=(x0, z0), zorder=8,
                    arrowprops=dict(arrowstyle="-|>,head_length=0.45,head_width=0.25", color="#c0504d", lw=1.4))
    pg1.text(ac, -100, 2065, "M8 (120 kg) → TQ1+PL1/2\n+ Ta25 (CM8→E5)", fontsize=5.1, ha="center", va="bottom", weight="bold", color="#900", bbox=dict(fc="#fff8f8", ec="#c0504d", lw=0.5, pad=0.8), zorder=9)
    pg1.text(ac, -350, 1320, "Descente C7–C8\nsur PT via J8/J9 + CL2", fontsize=5.1, ha="center", va="center", weight="bold", color="#900", bbox=dict(fc="#fff8f8", ec="#c0504d", lw=0.5, pad=0.8), zorder=9)
    pg1.text(ac, 260, 745, "L7 (365mm) → Tv6\n+ Ta26 + EQ-L7\n(+19mm sur FRIGO)", fontsize=4.9, ha="left", va="top", weight="bold", color="#1a5e2a", bbox=dict(fc="#f5fbf6", ec="#1a5e2a", lw=0.5, pad=0.8), zorder=9)
    pg1.text(ac, -220, 520, "Tv5 : RAIDISSEUR SEUL\n(0 appui au sol !)", fontsize=4.9, ha="center", va="center", weight="bold", color="#7a4e00", bbox=dict(fc="#fff7e6", ec="#b58900", lw=0.5, pad=0.8), zorder=9)
    pg1.text(ac, 905, 450, "AP3 / AP4\npions Ø8 + MS\n(sol)", fontsize=4.9, ha="center", va="center", weight="bold", color="#1f4fd8", bbox=dict(fc="#f3f6fc", ec="#1f4fd8", lw=0.5, pad=0.8), zorder=9)
    ticks(ac, [-400, 0, 345, 920], [0, 818, 900, 1554, 1800, 2030], "Y (mm)", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    ac.set_xlim(-580, 1080); ac.set_ylim(-60, 2260)
    pg1.text(ac, 0.5, 1.02, "DESCENTES DE CHARGES : C7–C8 → PT → APPUIS → SOL", transform=ac.transAxes, ha="center", fontsize=6.4, weight="bold")
    pg1.triad(ac, None, [(-1, 0, "Y"), (0, 1, "Z")], 0, cote="gauche")

    # Haut droite : vue SE (salon : T1–T3, PP, M5)
    ar_se = pg1.fig.add_axes((0.505, 0.515, 0.455, 0.365))
    iso.draw_iso(pg1, ar_se, "SE", keys=[k for k in M.PIECES if k not in ("PL1", "PL2")], color_mode="gris", ossature=False, fenetres=False, evier=True, garde_corps=False)
    xl = ar_se.get_xlim(); yl = ar_se.get_ylim()
    ar_se.set_xlim(xl[0] - 120, xl[1] + 90); ar_se.set_ylim(yl[0] - 40, yl[1] + 40); ar_se.axis("off")
    iso.triad_iso(pg1, ar_se, "SE")
    for lbl, xyz, off, col in [
        ("Push-lock T1", (644, 850, 137), (-1.45, -0.75), "#c0504d"),
        ("Push-lock T2", (644, 850, 355), (-1.55, -0.25), "#c0504d"),
        ("Push-lock T3", (644, 850, 558), (-1.10, 0.72), "#c0504d"),
        ("Push-lock PP", (239, 850, 565), (-1.20, -0.20), "#c0504d"),
        ("M5 (marche Z 1125)", (225, 620, 1125), (1.35, 0.75), "#7a4e00"),
    ]:
        px, py = iso.proj("SE", *xyz)
        ar_se.plot([px], [py], marker="o", ms=3.2, mfc="white", mec=col, mew=1.0, zorder=8)
        ar_se.annotate(lbl, xy=(px, py), xytext=(px + off[0] * 170, py + off[1] * 150), fontsize=4.8, weight="bold", color=col,
                       bbox=dict(fc="white", ec=col, lw=0.45, pad=0.6),
                       arrowprops=dict(arrowstyle="-", color=col, lw=0.55), ha="center", va="center", zorder=9)
    pg1.text(ar_se, 0.5, 1.01, "VUE SE (côté salon) : 4 push-locks T1–T3 / PP", transform=ar_se.transAxes, ha="center", fontsize=6.1, weight="bold")

    # Bas droite : vue NE (cuisine : BFr1/BFr2, PEv, Évier, M8 vs E3–E5)
    ar_ne = pg1.fig.add_axes((0.505, 0.135, 0.455, 0.355))
    iso.draw_iso(pg1, ar_ne, "NE", keys=[k for k in M.PIECES if k not in ("PL1", "PL2")], color_mode="gris", ossature=False, fenetres=False, evier=True, garde_corps=False)
    xl2 = ar_ne.get_xlim(); yl2 = ar_ne.get_ylim()
    ar_ne.set_xlim(xl2[0] - 120, xl2[1] + 120); ar_ne.set_ylim(yl2[0] - 40, yl2[1] + 40); ar_ne.axis("off")
    iso.triad_iso(pg1, ar_ne, "NE")
    for lbl, xyz, off, col in [
        ("Push-lock PEv", (600, -636, 475), (-1.45, -0.35), "#c0504d"),
        ("Évier 4× 3,5×16 + silic.", (335, -660, 906), (-1.45, 0.7), "#1f4fd8"),
        ("BFr1/2 retrait socle", (530, -45, 10), (-1.55, -0.75), "#1f4fd8"),
        ("E3–E5 vidées (opt. c)", (220, 140, 1345), (1.45, 0.15), "#1a5e2a"),
        ("M8 (8e marche Z 1800)", (225, 110, 1800), (1.35, 0.65), "#7a4e00"),
    ]:
        px, py = iso.proj("NE", *xyz)
        ar_ne.plot([px], [py], marker="o", ms=3.2, mfc="white", mec=col, mew=1.0, zorder=8)
        ar_ne.annotate(lbl, xy=(px, py), xytext=(px + off[0] * 170, py + off[1] * 150), fontsize=4.8, weight="bold", color=col,
                       bbox=dict(fc="white", ec=col, lw=0.45, pad=0.6),
                       arrowprops=dict(arrowstyle="-", color=col, lw=0.55), ha="center", va="center", zorder=9)
    pg1.text(ar_ne, 0.5, 1.01, "VUE NE (côté cuisine) : BFr1/2, évier, PEv, M8 & E3–E5", transform=ar_ne.transAxes, ha="center", fontsize=6.1, weight="bold")

    pg1.note("ATTENTION", f"3 protocoles d'essai (C:3.4) : marches 120 kg (≤ 2,0 / ≤ 0,5 mm) · plan PT/Tv4 · corde.\nROULAGE INTERDIT sans (13.2) : 5 push-locks ({', '.join(M.MODE_ROUTE['loquets'])}), butées frigo BFr1/BFr2 (détail p.2), E3–E5 vidées (opt. c), évier 4× 3,5×16 + silicone, pions Ø8/MS, pesée essieu.")

    # ---- Page 2 : Lot mode route coté & vue NORD M5/M8 vs E3–E5
    pg2 = Page("Lot mode route : cotes, visserie et repère M5 / M8 / E3–E5", "C:1.9 (2/2)", n + 1,
               sub="Butées frigo BFr1/BFr2 (opt. a), fixation évier tranche PT (0 rainure U) et vue NORD fléchée")

    # 1a. Haut gauche-gauche : Butées frigo BFr1 / BFr2 — Vue DESSUS au sol (Z = 0)
    bf = M.MODE_ROUTE["butee_frigo"]; ff = M.FRIGO_FICHE
    ab_top = pg2.fig.add_axes((0.055, 0.545, 0.215, 0.32)); ab_top.set_aspect("equal", adjustable="box")
    ab_top.set_xlim(405, 655); ab_top.set_ylim(-325, 415)
    # Sol & pièces encadrantes (repère DESSUS : horiz = X, vert = -Y)
    for k, fc in [("CL2", "#d6d6d6"), ("FAP2", "#d6d6d6"), ("AP2", "#cfa968"),
                  ("AP1", "#cfa968"), ("JEv", "#e6e6e6")]:
        b = M.PIECES[k].box
        ab_top.add_patch(Rectangle((b[0], -b[3]), b[1] - b[0], b[3] - b[2], fc=fc, ec="#222", lw=0.6, alpha=0.85, zorder=2))
    # Emprise frigo (Y -345..250 -> -Y -250..345) et zone retrait socle 80–100 (X 500–520 devant avant X 600)
    fb = M.PIECES["FRIGO"].box
    ab_top.add_patch(Rectangle((fb[0], -fb[3]), fb[1] - fb[0], fb[3] - fb[2], fc="#f2f6fa", ec="#246680", lw=0.7, ls="--", alpha=0.7, zorder=1.5))
    ab_top.add_patch(Rectangle((500, -250), 20, 595, fc="#dce8f5", ec="#1f4fd8", lw=0.5, ls=":", alpha=0.6, zorder=1.8))
    # Butées BFr1 (Y -330..-210 -> -Y 210..330) et BFr2 (Y 120..240 -> -Y -240..-120) à X 520..538 (retrait socle Beldeko)
    for zinfo, yf_lbl in zip(bf["zones"], (-270, 180)):
        y0b, y1b = zinfo["y"]
        ab_top.add_patch(Rectangle((520, -y1b), 18, y1b - y0b, fc="#cfa968", ec="#000", lw=0.8, zorder=4))
        for vy in (y0b + 25, y1b - 25):
            lib.vis(ab_top, 529, -vy, "4×40", ms=5.0)
        pg2.text(ab_top, 513, -yf_lbl, zinfo["id"], fontsize=5.0, weight="bold", color="#7b1fa2", ha="right", va="center", bbox=dict(fc="white", ec="none", pad=0.35, alpha=0.92), zorder=8)
    # Cotes clés : 330 libre au centre (-Y -120..210), 120 longueur (-Y -240..-120), X 600
    dim(pg2, ab_top, (538, -120), (538, 210), 26, "330 libre", fs=4.6, horiz=False)
    dim(pg2, ab_top, (538, 210), (538, 330), 26, "120", fs=4.5, horiz=False)
    ab_top.axvline(600, color="#c0504d", lw=0.8, ls="--", zorder=2.5)
    pg2.text(ab_top, 604, -180, "X 600\nfaçade", fontsize=4.2, color="#c0504d", weight="bold", ha="left", va="center",
             bbox=dict(fc="white", ec="none", alpha=0.88, pad=0.25), zorder=8)
    pg2.text(ab_top, 466, 45, "FRIGO\n595×545", fontsize=4.5, color="#246680", weight="bold", ha="center", va="center", bbox=dict(fc="white", ec="none", pad=0.45, alpha=0.92), zorder=7)
    pg2.text(ab_top, 562, 396, "AP1 / JEv", fontsize=4.4, weight="bold", color="#333", ha="center", va="center")
    pg2.text(ab_top, 462, -280, "CL2 / AP2", fontsize=4.4, weight="bold", color="#333", ha="center", va="center")
    ticks(ab_top, [435, 520, 600], [-250, -120, 0, 210, 350], "X (mm)", "Y (mm)", yfmt=lambda v: f"{-v:g}")
    pg2.text(ab_top, 0.5, 1.03, "BFr1/BFr2 DESSUS (Z=0)", transform=ab_top.transAxes, ha="center", fontsize=5.8, weight="bold")

    # 1b. Haut gauche-droite : Coupe S–N / X–Z retrait socle Beldeko & 4×40 dans plancher 24
    ab_cut = pg2.fig.add_axes((0.315, 0.545, 0.17, 0.32)); ab_cut.set_aspect("equal", adjustable="box")
    ab_cut.set_xlim(445, 625); ab_cut.set_ylim(-35, 220)
    ab_cut.add_patch(Rectangle((445, -24), 180, 24, fc="#e8dfd0", ec="#333", lw=0.6, hatch="////", zorder=1))
    # Porte + grille + socle retrait Beldeko (notice : socle 100 mm à H=818, bas porte 164, retrait 80–100 -> X 500–520)
    ab_cut.add_patch(Rectangle((500, 0), 20, 100, fc="#d8dce2", ec="#333", lw=0.6, zorder=2))
    ab_cut.add_patch(Rectangle((500, 100), 100, 64, fc="#eef6f9", ec="#246680", lw=0.7, hatch="xxxx", zorder=2))
    ab_cut.add_patch(Rectangle((520, 164), 80, 52, fc="#f8f8f8", ec="#222", lw=0.7, zorder=2))
    # Tasseau BFr 18×18 + vis 4×40 prise 22 mm dans plancher 24
    ab_cut.add_patch(Rectangle((520, 0), 18, 18, fc="#cfa968", ec="#000", lw=0.8, zorder=4))
    ab_cut.plot([529, 529], [18, -22], color="#7b1fa2", lw=1.4, zorder=5)
    ab_cut.plot([525, 533], [18, 18], color="#7b1fa2", lw=1.6, zorder=5)
    dim(pg2, ab_cut, (520, 10), (600, 10), 62, "retrait\n80–100", fs=4.4)
    pg2.text(ab_cut, 529, 25, "BFr\n18×18", fontsize=4.4, weight="bold", color="#7a4e00", ha="center", va="bottom", bbox=dict(fc="white", ec="none", pad=0.35, alpha=0.92), zorder=9)
    pg2.text(ab_cut, 540, -12, "4×40 (22mm)", fontsize=4.2, weight="bold", color="#7b1fa2", ha="left", va="center", bbox=dict(fc="white", ec="none", pad=0.35, alpha=0.92), zorder=9)
    pg2.text(ab_cut, 560, 132, "grille\n>200 cm²", fontsize=4.4, weight="bold", color="#1a5e2a", ha="center", va="center", bbox=dict(fc="white", ec="#1a5e2a", lw=0.35, pad=0.5, alpha=0.95), zorder=9)
    pg2.text(ab_cut, 560, 190, "porte ≥164", fontsize=4.4, weight="bold", color="#222", ha="center", va="center")
    ticks(ab_cut, [450, 520, 600], [-24, 0, 100, 164], "X (mm)", "Z (mm)")
    pg2.text(ab_cut, 0.5, 1.03, "COUPE RETRAIT SOCLE", transform=ab_cut.transAxes, ha="center", fontsize=5.8, weight="bold")

    # 2. Bas gauche : Coupe tranche PT 18 mm (évier inox 0,6 mm, 4 languettes 20×2 mm + 4× 3,5×16, 0 rainure U)
    ae = pg2.fig.add_axes((0.055, 0.145, 0.43, 0.315)); ae.set_aspect("equal", adjustable="box")
    ae.set_xlim(500, 622); ae.set_ylim(826, 926)
    # PT découpé à X 548, chant avant X 600
    ae.add_patch(Rectangle((548, 882), 52, 18, fc="#8d9096", ec="#000", lw=0.75, hatch="////", zorder=2))
    # Tv4 (X 558..585) et BTv (X 585..600)
    ae.add_patch(Rectangle((558, 837), 27, 45, fc="#cfa968", ec="#000", lw=0.7, zorder=2))
    ae.add_patch(Rectangle((585, 837), 15, 45, fc="#d6d6d6", ec="#000", lw=0.7, zorder=2))
    # Évier inox 0,6 mm : rebord 12 mm sur PT (X 548..560) + descente bac à X 548
    ae.add_patch(Rectangle((546.5, 836), 1.5, 65, fc="#eef6f9", ec="#246680", lw=0.65, zorder=4))
    ae.add_patch(Rectangle((546.5, 900.8), 13.5, 1.8, fc="#eef6f9", ec="#246680", lw=0.65, zorder=4))
    # Silicone continu sous appui 12 mm
    ae.add_patch(Rectangle((548.5, 900), 11, 0.8, fc="#4f9d5d", ec="#1a5e2a", lw=0.4, zorder=4.5))
    # Languette 20×2 mm + vis 3,5×16 horizontale dans tranche PT 18 mm
    ae.add_patch(Rectangle((546, 880), 2, 20, fc="#7d838a", ec="#111", lw=0.6, zorder=5))
    ae.plot([546, 564], [891, 891], color="#d62728", lw=1.6, zorder=6)
    ae.plot([545.5, 545.5], [888.5, 893.5], color="#d62728", lw=1.8, zorder=6)
    dim(pg2, ae, (548, 900), (558, 900), 17, "10 avant Tv4", fs=4.5)
    dim(pg2, ae, (560, 900), (600, 900), 9, "40 chant avant", fs=4.5)
    pg2.text(ae, 581, 891, "PT 18 (tranche)", fontsize=4.6, weight="bold", color="#222", ha="center", va="center", bbox=dict(fc="#f7f7f7", ec="#333", lw=0.35, pad=0.45, alpha=0.95), zorder=7)
    pg2.text(ae, 571.5, 859, "Tv4", fontsize=5.0, weight="bold", color="#222", ha="center", va="center", zorder=7)
    pg2.text(ae, 592.5, 859, "BTv", fontsize=4.8, weight="bold", color="#222", ha="center", va="center", zorder=7)
    pg2.text(ae, 523, 893, "Languette 20×2\n+ 4× 3,5×16 horiz.\n(avant-trou Ø2,0)", fontsize=4.7, weight="bold", color="#c0504d", ha="center", va="center")
    pg2.text(ae, 523, 862, "Inox 0,6 mm\nsilicone continu\n(0 rainure U)", fontsize=4.7, weight="bold", color="#1a5e2a", ha="center", va="center")
    ae.annotate("", xy=(546, 891), xytext=(538, 893), arrowprops=dict(arrowstyle="->", color="#c0504d", lw=0.7), zorder=8)
    ticks(ae, [520, 548, 560, 585, 600], [837, 882, 900], "X (mm)", "Z (mm)")
    pg2.text(ae, 0.5, 1.03, "COUPE TRANCHE PT 18 (ÉVIER : 4 LANGUETTES 3,5×16 SANS RAINURE U)", transform=ae.transAxes, ha="center", fontsize=5.7, weight="bold")

    # 3. Haut droite : Vue NORD fléchée — lever toute ambiguïté M5 / M8 vs E3–E5 (depuis la cuisine)
    an = pg2.fig.add_axes((0.525, 0.455, 0.435, 0.415)); an.set_aspect("equal", adjustable="box")
    an.set_xlim(-670, 260); an.set_ylim(950, 1900)
    # J10/J10h (mur) & J6/J8/J9 (est)
    for k, fc in [("J10b", "#d6d6d6"), ("J10", "#d6d6d6"), ("J10h", "#d6d6d6"), ("J6", "#d6d6d6"), ("J8", "#d6d6d6"), ("J9", "#d6d6d6")]:
        h0, h1, z0, z1 = lib.box_rect("NORD", M.PIECES[k].box)
        an.add_patch(Rectangle((h0, max(950, z0)), h1 - h0, z1 - max(950, z0), fc=fc, ec="#222", lw=0.5, zorder=2))
    # M5 derrière (Y 363–850) en hachuré discret + M8 devant en haut (Z 1779–1800)
    m5r = lib.box_rect("NORD", M.PIECES["M5"].box)
    an.add_patch(Rectangle((m5r[0], m5r[2]), m5r[1] - m5r[0], m5r[3] - m5r[2], fc="#e9d1a3", ec="#7a4e00", lw=0.9, ls="--", alpha=0.55, zorder=2.5))
    for k, fc, ec in [("CM6", "#e6e6e6", "#444"), ("CM7", "#e6e6e6", "#444"), ("CM8", "#e6e6e6", "#444"),
                      ("E3", "#f6f0dc", "#1a5e2a"), ("E4", "#f6f0dc", "#1a5e2a"), ("E5", "#f6f0dc", "#1a5e2a"),
                      ("M8", "#e9d1a3", "#7a4e00"), ("TQ1", "#909090", "#222")]:
        h0, h1, z0, z1 = lib.box_rect("NORD", M.PIECES[k].box)
        an.add_patch(Rectangle((h0, z0), h1 - h0, z1 - z0, fc=fc, ec=ec, lw=0.75, zorder=3.5 if k in ("E3", "E4", "E5", "M8") else 3))
    for k in ("Ta1", "Ta2", "Ta3", "Ta4", "Ta5", "Ta6", "Ta17", "Ta18"):
        h0, h1, z0, z1 = lib.box_rect("NORD", M.PIECES[k].box)
        an.add_patch(Rectangle((h0, z0), h1 - h0, z1 - z0, fc="#cfa968", ec="#333", lw=0.4, zorder=4))
    # Étiquettes fléchées nettes : MARCHES à droite (côté mur X 0), ÉTAGÈRES à gauche (côté J8/J6)
    for lbl, xy, xyt, col in [
        ("M8 (8e MARCHE, Z 1800)", (-160, 1790), (20, 1845), "#7a4e00"),
        ("M5 (5e MARCHE derrière,\nY 363–850, Z 1125)", (-140, 1114), (20, 1020), "#7a4e00"),
        ("E5 (étagère Z 1554)", (-310, 1560), (-480, 1615), "#1a5e2a"),
        ("E4 (étagère Z 1332)", (-310, 1338), (-480, 1385), "#1a5e2a"),
        ("E3 (étagère Z 1110)", (-310, 1116), (-480, 1175), "#1a5e2a"),
    ]:
        an.annotate(lbl, xy=xy, xytext=xyt, fontsize=4.6, weight="bold", color=col,
                    bbox=dict(fc="#fffdf7", ec=col, lw=0.5, pad=0.5),
                    arrowprops=dict(arrowstyle="-|>,head_length=0.35,head_width=0.2", color=col, lw=0.75),
                    ha="left" if xyt[0] > -225 else "right", va="center", zorder=9)
    pg2.text(an, -225, 1705, "OPT. c : VIDER E3, E4, E5\navant roulage (0 rebord, 0 vis)", fontsize=4.8, weight="bold", color="#1a5e2a",
             ha="center", va="center", bbox=dict(fc="#f5fbf6", ec="#1a5e2a", lw=0.6, pad=0.8), zorder=9)
    ticks(an, [-450, -225, 0], [1000, 1110, 1332, 1554, 1779], "−X (mur X=0 à droite)", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    pg2.text(an, 0.5, 1.03, "VUE NORD FLÉCHÉE : MARCHES (M5, M8) ≠ ÉTAGÈRES (E3–E5)", transform=an.transAxes, ha="center", fontsize=5.8, weight="bold")

    # 4. Bas droite : Tableau récapitulatif quincaillerie route & règles notice Beldeko
    at = pg2.fig.add_axes((0.525, 0.135, 0.435, 0.255))
    lib.table(pg2, at,
              ["Lot mode route", "Solution retenue", "Cotes / Vis / Règle notice"],
              [
                  ["BFr1, BFr2 (frigo)", "Opt. a : 2× Sapin 18×18×120", "4× 4×40 (Ø2,5) · retrait 80–100 · centre 330 libre"],
                  ["Beldeko 121 L (32 kg)", f"{ff['fournisseur']} · {ff['prix_eur']:.0f} € (à ach.)", "0 plinthe fermée · grille >200 cm² · prise libre"],
                  ["Étagères E3–E5", "Opt. c : vidées avant route", "0 rebord bois · 0 vis · ≠ M5 (Z1125) / M8 (Z1800)"],
                  ["Évier inox 0,6 mm", "4 languettes 20×2 + silicone", "4× 3,5×16 tranche PT 18 (Ø2,0) · 0 rainure U"],
                  ["5 Push-locks", "T1, T2, T3, PP, PEv", "Verrouillage mécanique positif (0 aimant seul)"],
                  ["AP1–AP4 & Essieu", "Pions Ø8 + MS + équerres L", "Équilibre G/D + pesée réelle avec 32 kg Beldeko"],
              ],
              [0.27, 0.34, 0.39], y0=0.98, rh=0.135, fs=5.2)

    pg2.note("INFO", f"Beldeko 121 L ({ff['dim_mm'][0]}×{ff['dim_mm'][1]}×{ff['dim_mm'][2]} mm, pieds au mini) : jeu 19 mm sous Tv4 et 64 mm sous PT ; retrait socle 80–100 mm (BFr1/2 sans saillie X ≤ 600). Languette paillasse évier : repliée ou découpée à plat au silicone.")
    return [pg1, pg2]

