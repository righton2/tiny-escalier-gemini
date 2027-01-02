"""Chapitres : couverture, sommaire, lecture, 1 (ouvrage), 2 (support), 3 (fixation)."""
import math
import lib, iso, ens
from lib import M, Page, Rectangle, Polygon, plt, auto_label, dim, ticks, CTX
from reg import chap

KEYS_ESC = [k for k in M.PIECES if k not in M.ENVIRONNEMENT[1:]]        # FRIGO gardé, enveloppes CT retirées
FMT_Y = lambda v: f"{-v:g}"

def nom_oss(k):
    """désignation d'un repère de plan : ossature, fenêtre, mezzanine ou pièce du modèle"""
    if k in M.FENETRES: return "Fenêtre (ouverture)"
    if k in M.OSSATURE: return M.OSSATURE[k][0]
    if k in ("J5", "J7", "J8", "J9"): return f"J5+J6 (zone {k} : repère contrôle)"
    if k in ("J12s1", "J12s3"): return f"J12s (zone {k} : repère contrôle)"
    if k in ("J14n1", "J14n2", "J14n3"): return f"J14n (zone {k} : repère contrôle)"
    if k == "N4": return "Niche N4 sous M4 (tableau A:3.2)"
    if k == "EVIER": return "Évier 757 × 450mm (bac + robinet)"
    if k == "ROBINET": return f"Robinet mitigeur (haut. {M.EVIER['robinet']['hauteur']}mm)"
    if k == "Tringle": return f"Tringle penderie Ø{M.TRINGLE['diam']}mm (Y {M.TRINGLE['y']}, Z {M.TRINGLE['z']})"
    if k == "A-GC5": return "Corde tissée Ø10–12 (M4+M5 → toit)"
    if k == "A-GC3": return "Ancrage main courante TR1 (Y 568, Z 2128)"
    if k == "A-GC4": return "Ancrage main courante V1 (Y 417, Z 2310)"
    if k == "M-Cr": return "Main courante volée 2 (+50°)"
    if k == "Butée": return "Baguette chêne 12×15 arrondie (Y 300)"
    if k == "BFr1": return "Butée sol frigo 18×18×120 (Y −330→−210)"
    if k == "BFr2": return "Butée sol frigo 18×18×120 (Y 120→240)"
    if k == "BFr1/BFr2": return "Butées sol frigo 2× 18×18×120 (4× 4×40)"
    if k == "KC6": return "Crédence cuisine 5 mm (Z 900→~1479)"
    if k == "Lambris": return "Lambris peuplier 16 mm (autour escalier)"
    if k == "S1": return "Solive nez de mezzanine (35×82mm)"
    return "Mezzanine (plancher et S1)" if k == "Mezz." else M.PIECES[k].desc

def cachee(a, k, lw=0.7):
    """contour en tirets d'une pièce cachée (vue de dessus), forme réelle pour les pièces obliques"""
    a.add_patch(Polygon([(x, -y) for x, y in iso.piece_poly(k)], fc="none", ec="#000", lw=lw, ls=(0, (3, 2)), zorder=6))

# ------------------------------------------------------------------ couverture, sommaire, lecture
class Plain(Page):
    def __init__(self):
        self.fig = plt.figure(figsize=(lib.W, lib.H)); self.texts = []; self.titre = ""

CONTENU = {"A": "vues, support, éléments, plan de travail", "B": "liste des éléments, débit, calepinage",
           "C": "fixations, ordre de pose", "D": "meuble cuisine, vigilances"}

@chap("0c", "Couverture, sommaire et repères", late=True)
def cover(n):
    """page d'en-tête unique par document : blueprint N&B + sommaire p.X + repères X/Y/Z compacts + perspective + cartouche"""
    from reg import CH, VOLS, CHAP_TITRES
    pg = Plain(); f = pg.fig; BG, LN, AC = "#ffffff", "#000000", "#444444"; f.patch.set_facecolor(BG)
    GR = "#888888"
    Wi, Hi = lib.W, lib.H
    g = f.add_axes((0, 0, 1, 1)); g.set_xlim(0, Wi); g.set_ylim(0, Hi); g.axis("off"); g.set_zorder(0)
    for i in range(int(Wi / 0.25) + 1):
        mj = i % 4 == 0; g.plot([i * 0.25] * 2, [0, Hi], color=GR, lw=0.55 if mj else 0.25, alpha=0.35 if mj else 0.18, zorder=0)
    for i in range(int(Hi / 0.25) + 1):
        mj = i % 4 == 0; g.plot([0, Wi], [i * 0.25] * 2, color=GR, lw=0.55 if mj else 0.25, alpha=0.35 if mj else 0.18, zorder=0)
    for m, lw in ((0.25, 1.4), (0.40, 0.5)):
        g.add_patch(Rectangle((m, m), Wi - 2 * m, Hi - 2 * m, fc="none", ec=LN, lw=lw, zorder=1))
    nx, ny = 8, 6
    for i in range(nx + 1):
        x = 0.40 + (Wi - 0.80) * i / nx
        g.plot([x, x], [0.25, 0.40], color=LN, lw=0.5, zorder=1); g.plot([x, x], [Hi - 0.40, Hi - 0.25], color=LN, lw=0.5, zorder=1)
        if i < nx:
            xm = x + (Wi - 0.80) / nx / 2
            for y in (0.325, Hi - 0.325): g.text(xm, y, str(i + 1), color=LN, fontsize=6.5, ha="center", va="center")
    for j in range(ny + 1):
        y = 0.40 + (Hi - 0.80) * j / ny
        g.plot([0.25, 0.40], [y, y], color=LN, lw=0.5, zorder=1); g.plot([Wi - 0.40, Wi - 0.25], [y, y], color=LN, lw=0.5, zorder=1)
        if j < ny:
            ym = y + (Hi - 0.80) / ny / 2
            for x in (0.325, Wi - 0.325): g.text(x, ym, "FEDCBA"[j], color=LN, fontsize=6.5, ha="center", va="center")
    # titre (haut gauche)
    g.text(0.65, 7.36, "E S C A L I E R   T I N Y", fontsize=21, weight="bold", color=LN, va="center")
    g.plot([0.65, 4.45], [7.06, 7.06], color=lib.GOLD, lw=1.4)
    g.text(0.65, 6.82, f"Doc {CTX['vol']} — {CTX['noms'][CTX['vol']]}" if CTX["vol"] else "Étude complète — plan A850", fontsize=11.5, weight="bold", color=AC, va="center")

    # sommaire compact du document (colonne gauche, y 6.45 -> 2.15)
    vol = CTX["vol"]
    refs = VOLS[vol][1].split(",") if vol else list(CH)
    items = [(r, CH[r][0]) for r in refs if CH[r][1] and r != "0c"]
    CHAP = CHAP_TITRES.get(vol, {})
    som_lines, last = [], None
    for r, t in items:
        gp = CTX["pages"].get(r); p = lib.lieu(gp)[1] if gp else ""
        code = r.split(":", 1)[1] if ":" in r else r
        top = code.split(".")[0]
        if top != last:
            som_lines.append((True, f"{vol}:{top}" if vol else top, CHAP.get(top, ""), p))
            last = top
        som_lines.append((False, r, t, p))
    g.text(0.65, 6.44, "SOMMAIRE", fontsize=7.5, weight="bold", color=LN, va="center")
    g.plot([0.65, 4.45], [6.31, 6.31], color=AC, lw=0.7)
    ys, ye = 6.14, 2.22
    step = min(0.20, (ys - ye) / max(1, len(som_lines)))
    fs_s = 6.0 if len(som_lines) <= 18 else 5.45
    yc = ys
    for is_h, ref_s, tit_s, p_s in som_lines:
        if is_h:
            g.text(0.65, yc, ref_s, fontsize=fs_s + 0.5, weight="bold", color=lib.GOLD, va="center")
            g.text(1.06, yc, tit_s.upper(), fontsize=fs_s + 0.3, weight="bold", color=LN, va="center")
            g.text(4.45, yc, f"p.{p_s}" if p_s else "", fontsize=fs_s + 0.3, weight="bold", color=LN, ha="right", va="center")
        else:
            g.text(0.78, yc, ref_s, fontsize=fs_s, weight="bold", color="#555", va="center")
            g.text(1.22, yc, tit_s, fontsize=fs_s, color=LN, va="center")
            g.text(4.45, yc, f"p.{p_s}" if p_s else "", fontsize=fs_s, color=LN, ha="right", va="center")
        g.plot([0.65, 4.45], [yc - step * 0.48, yc - step * 0.48], color="#e0e0dc", lw=0.35)
        yc -= step

    # repères compacts (bas gauche, aligné sur le cartouche)
    g.add_patch(Rectangle((0.65, 0.40), 4.95, 1.50, fc=BG, ec=LN, lw=0.8, zorder=2))
    g.text(0.77, 1.74, "REPÈRES & LECTURE (v" + lib.EDITION + " · cotes mm)", fontsize=6.8, weight="bold", color=AC, va="center", zorder=3)
    g.plot([0.77, 5.48], [1.62, 1.62], color=lib.GOLD, lw=0.8, zorder=3)
    reps = [
        "X : mur gauche (0) → est  ·  Y : nez mezz. mur (0), salon > 0, évier < 0  ·  Z : sol (0)",
        "Vues : SUD (X), EST (−Y), NORD (−X), DESSUS (−Y haut)  ·  Nez oblique : 7,68° (0,1348·X)",
        "Vigilances : *Vn détaillés en D:2.1  ·  Renvois : Fichier:Chapitre (docs A, B, C, D)",
        "Couleurs : gris = pièces bois/acier · hachures = mezzanine · orange = ossature · bleu = fenêtres",
    ]
    for i, ln in enumerate(reps):
        g.text(0.77, 1.43 - i * 0.25, ln, fontsize=5.8, color=LN, va="center", zorder=3)

    # cartouche (bas à droite)
    x0, x1, y0, y1, ym = 5.85, Wi - 0.40, 0.40, 1.90, 1.30
    g.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=BG, ec=LN, lw=1.2, zorder=2)); g.plot([x0, x1], [ym, ym], color=LN, lw=0.8, zorder=3)
    g.text(x0 + 0.15, (ym + y1) / 2, "ESCALIER TINY", fontsize=17, weight="bold", color=LN, va="center", zorder=3)
    g.text(x1 - 0.15, (ym + y1) / 2, f"DOCUMENT {CTX['vol']}\nPLAN A850" if CTX["vol"] else "ÉTUDE COMPLÈTE\nPLAN A850", fontsize=8.5, weight="bold", color=AC, va="center", ha="right", zorder=3, linespacing=1.4)
    cell = [("OUVRAGE", "escalier le long du mur gauche vers la mezzanine"), ("DIMENSIONS", f"L 850 × P 1250\n× H {M.MEZZANINE['plancher_z'][1]}mm"),
            ("CONTENU", CONTENU.get(CTX["vol"], "plans, fixation, éléments, débit, mise en œuvre")), ("ÉDITION", f"version {lib.EDITION}\ncotes en mm")]
    cw = (x1 - x0) / len(cell)
    for i, (t, v) in enumerate(cell):
        cx = x0 + i * cw
        if i: g.plot([cx, cx], [y0, ym], color=LN, lw=0.8, zorder=3)
        g.text(cx + 0.1, ym - 0.13, t, fontsize=5.8, weight="bold", color=AC, va="center", zorder=3)
        g.text(cx + 0.1, ym - 0.3, "\n".join(lib.textwrap.wrap(v, 19)) if "\n" not in v else v, fontsize=6.4, color=LN, va="top", zorder=3, linespacing=1.35)

    # perspective sud-est (droite, sans toucher le sommaire ni les repères)
    a = f.add_axes((0.39, 0.245, 0.585, 0.685)); a.set_aspect("equal"); a.axis("off"); a.set_zorder(2)
    iso.draw_iso(pg, a, "SE", keys=KEYS_ESC, color_mode="blueprint", ossature=True, fenetres=True, evier=True)
    def cote3(p0, p1, off, txt):
        q0 = tuple(u + v for u, v in zip(p0, off)); q1 = tuple(u + v for u, v in zip(p1, off))
        for p, q in ((p0, q0), (p1, q1)):
            s, t = iso.proj("SE", *p), iso.proj("SE", *q); a.plot([s[0], t[0]], [s[1], t[1]], color=AC, lw=0.5, zorder=9)
        t0, t1 = iso.proj("SE", *q0), iso.proj("SE", *q1)
        a.annotate("", xy=t1, xytext=t0, arrowprops=dict(arrowstyle="<->", lw=0.8, color=AC, shrinkA=0, shrinkB=0), zorder=9)
        ang = math.degrees(math.atan2(t1[1] - t0[1], t1[0] - t0[0])); ang = ang + 180 if ang > 90 or ang < -90 else ang
        a.text((t0[0] + t1[0]) / 2, (t0[1] + t1[1]) / 2, txt, rotation=ang, color=AC, fontsize=7.5, weight="bold", ha="center", va="center", zorder=10,
               bbox=dict(fc=BG, ec="none", pad=1.5))
    cote3((0, 850, 0), (1250, 850, 0), (0, 260, 0), "1250")
    cote3((1250, 0, 0), (1250, 850, 0), (260, 0, 0), "850")
    cote3((1400, -920, 0), (1400, -920, M.MEZZANINE["plancher_z"][1]), (180, 0, 0), str(M.MEZZANINE["plancher_z"][1]))
    xl, yl = a.get_xlim(), a.get_ylim(); a.set_xlim(xl[0] - 80, xl[1] + 240); a.set_ylim(yl[0] - 80, yl[1] + 20)
    ox_in, oy_in = 4.95, 2.35
    dx0, dy0 = iso.proj("SE", 0, 0, 0)
    vecs = [(iso.proj("SE", *d)[0] - dx0, iso.proj("SE", *d)[1] - dy0, nom) for d, nom in (((1, 0, 0), "X"), ((0, 1, 0), "Y"), ((0, 0, 1), "Z"))]
    vm = max(math.hypot(vx, vy) for vx, vy, _ in vecs)
    for vx, vy, nom in vecs:
        ux, uy = vx / vm * 0.36, vy / vm * 0.36
        g.annotate("", xy=(ox_in + ux, oy_in + uy), xytext=(ox_in, oy_in), arrowprops=dict(arrowstyle="->", lw=1.0, color=LN, shrinkA=0, shrinkB=0), zorder=9)
        g.text(ox_in + ux * 1.25, oy_in + uy * 1.25, nom, color=LN, fontsize=7.5, weight="bold", ha="center", va="center", zorder=9)
    g.text(Wi - 0.55, Hi - 0.62, "perspective sud-est", fontsize=7.5, color=AC, ha="right", va="center", style="italic")
    return [pg]


# ------------------------------------------------------------------ chapitre 1
@chap("A:1.1", "Fiche de l'ouvrage")
def c11(n):
    pg = Page("Fiche de l'ouvrage", "A:1.1", n, sub="Caissons, chiffres clés, poids estimé et environnement")
    a = pg.fig.add_axes((0.04, 0.13, 0.50, 0.77)); a.set_xlim(0, 1); a.set_ylim(0, 1); a.axis("off")
    pg.sec(a, 0, 0.97, "Les 8 caissons")
    cols = ["Caisson", "h", "l", "p", "Contenu"]; xs = [0, .13, .24, .35, .46]; ph = 0.042
    a.add_patch(Rectangle((0, 0.88), 1, 0.05, fc="#222", ec="none"))
    for x, c in zip(xs, cols): pg.text(a, x + .01, 0.905, c, color="white", fontsize=7.5, va="center", weight="bold")
    for i, (c, h, l, p, t) in enumerate(M.CAISSONS):
        y = 0.88 - ph * (i + 1)
        if i % 2 == 0: a.add_patch(Rectangle((0, y), 1, ph, fc=lib.ALT, ec="none"))
        a.plot([0, 1], [y, y], color="#b9b9b4", lw=0.4, solid_capstyle="butt")                 # filet sous chaque ligne
        for x, v in zip(xs, (c, lib.mm(h), lib.mm(l), lib.mm(p), t)): pg.text(a, x + .01, y + ph / 2, v, fontsize=7, va="center")
    # poids estimé : volumes du modèle × densités supposées (lot D)
    pg.sec(a, 0, 0.495, "Poids estimé (densités supposées)"); y = 0.452
    lignes, total = ens.poids_par_ensemble()
    for nom, desc, kg in lignes:
        pg.kv(a, 0, y, f"{nom} ({desc})" + (" : indicatif" if nom == "Tiroirs" else ""), f"{kg:.0f}kg", xv=0.82, fs=6.7, fil=0.0155); y -= 0.033
    pg.kv(a, 0, y, "Sous-total ouvrage (frigo exclu)", f"{total:.0f}kg", xv=0.82, fs=6.9, fil=0.0155, bold=True); y -= 0.033
    pg.kv(a, 0, y, "Frigo Beldeko 121 L (380 €, à acheter)", "32kg", xv=0.82, fs=6.7, fil=0.0155); y -= 0.034
    pg.kv(a, 0, y, "Total avec frigo", f"{total + 32:.0f}kg", xv=0.82, fs=7.3, fil=0.016, bold=True); y -= 0.038
    for l in lib.textwrap.wrap(f"Poids = volume des pièces du modèle (échancrures et entailles non déduites) × densité supposée : {ens.texte_densites()}. "
                               "Estimation théorique (hors finitions, ferrures, évier, poubelle) — à vérifier avec fiches fournisseur (V23) et pesée réelle (0.1 & 13.2).", 130):
        pg.text(a, 0, y, l, fontsize=5.8, va="center", color="#555"); y -= 0.024
    b = pg.fig.add_axes((0.58, 0.13, 0.38, 0.77)); b.set_xlim(0, 1); b.set_ylim(0, 1); b.axis("off")
    pb = lambda k: M.PIECES[k].box
    ymg = -min(y for _, y in M.MEZZANINE["plancher_poly"])
    ymd = max(y for _, y in M.MEZZANINE["plancher_poly"]) + ymg
    ang = f"{90 - math.degrees(math.atan(M.K)):.2f}".replace(".", ",")
    g_m6 = pb("M6")[3] - pb("M6")[2]
    g_m8_min = g_m6 - M.pi(pb("M8")[1], 3)
    g_m8_max = g_m6 - M.pi(pb("M8")[0], 3)
    cles = [("Marches", "8 de 225mm"), ("Dernière contremarche", "230mm"),
            ("Largeurs volée 1 / volée 2", f"{pb('M1')[3] - pb('M1')[2]:g} / {pb('M6')[1] - pb('M6')[0]:g}mm (emprise Y {pb('M1')[3]:g})"),
            ("Profondeur (emprise X)", lib.mm(pb("M1")[1])),
            ("Hauteur de l'ouvrage", f"{lib.mm(M.MEZZANINE['plancher_z'][1])} (plancher de la mezzanine)"),
            ("Hauteur du dessus de M8", lib.mm(pb("M8")[5])),
            ("Giron des marches M1 à M4", lib.mm(pb("M1")[1] - pb("M1")[0])),
            ("Giron des marches M6 et M7", lib.mm(g_m6)),
            ("Giron utile de M8 (oblique)", f"{g_m8_min:.1f} à {g_m8_max:.1f}mm".replace(".", ",")),
            ("Plate-forme M5", f"{pb('M5')[1] - pb('M5')[0]:g} × {pb('M5')[3] - pb('M5')[2]:g}mm"),
            ("Rive au mur", f"Z {lib.mm(M.MEZZANINE['rive_z0'])}"),
            ("Profondeur mezz. (SDB→nez)", f"{ymg:g}mm (G) / {ymd:g}mm (D)"),
            ("Nez oblique (Y = 0,1348·X)", f"Y 0→{M.pi(2300):.0f}mm (M8 : 0→{M.pi(450):.1f}) · {ang}°".replace(".", ",")),
            ("Plafond au mur gauche", f"Z {lib.mm(M.PLAFOND_Z)}"),
            ("Faîtage (milieu mezz.)", f"Z {lib.mm(M.PLAFOND_FAITAGE_Z)} (X {M.PLAFOND_FAITAGE_X})")]
    env = [("Frigo", "Beldeko 121 L · 32kg · 380 €"), ("Jeu latéral du frigo", f"{lib.mm(350 + M.PIECES['FRIGO'].box[2])} côté AP1, 0 côté CL2"), ("Plan de travail", "CP Twin Okoumé 18mm"),
           ("Dessus du plan de travail", f"Z {lib.mm(M.PIECES['PT'].box[5])}"), ("Nez de la mezzanine", "S1 (35×82mm)"), ("Porte la mezzanine", "R1 (80mm)"),
           ("Modèle", f"{len(M.PIECES)} boîtes ({len(M.PIECES) - 2} sans PL1 et PL2)")]
    pg.sec(b, 0, 0.97, "Chiffres clés"); y = 0.92
    for k, v in cles: pg.kv(b, 0, y, k, v, xv=0.5, fs=7.0, fil=0.02); y -= 0.0345
    y -= 0.026; pg.sec(b, 0, y, "Environnement"); y -= 0.046
    for k, v in env: pg.kv(b, 0, y, k, v, xv=0.5, fs=7.0, fil=0.02); y -= 0.0355
    pg.ast("A:1.1"); pg.note("ATTENTION", "Mezzanine relevée au mètre (V8) : PL1/PL2 L 260 (Z 1740–2000), 4× 5×30 dans S1 (Z 1965/1990) + 2 capots U CP 12 validés (V5 réglé) ; plan porteur (V14). Voir A:2.4 et D:2.1.")
    return [pg]

def persp(ref, cam, titre, n, sub):
    pg = Page(titre, ref, n, sub=sub); a = pg.ax(lib.PLAN)
    iso.draw_iso(pg, a, cam, keys=KEYS_ESC, ossature=True, fenetres=True, evier=True)
    iso.triad_iso(pg, a, cam)
    pg.text(a, 0.5, 1.015, f"perspective {cam} (observateur au {'sud-est' if cam == 'SE' else 'nord-est'}) ; mur gauche et mezzanine en transparence", transform=a.transAxes, ha="center", va="bottom", fontsize=7)
    if cam == "SE":
        vis_ids = ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8",
                   "CM1", "CM2", "CM3", "CM4", "CM6", "CM7", "CM8",
                   "T1", "T2", "T3", "PP", "FM3", "J12s", "J5", "J6", "PT", "PTa", "BTv", "FAP2", "FRIGO", "PEv", "Plth", "TQ1", "PL1", "PL2"]
        targets = {
            "M1": (1150, 440, 225), "M2": (950, 440, 450), "M3": (750, 440, 675), "M4": (550, 440, 900),
            "M5": (225, 680, 1125), "M6": (225, 470, 1350), "M7": (225, 280, 1575), "M8": (225, 115, 1800),
            "CM1": (1250, 600, 102), "CM2": (1050, 600, 325), "CM3": (850, 600, 550), "CM4": (650, 600, 770),
            "CM6": (190, 562.5, 1230), "CM7": (190, 375, 1445), "CM8": (190, 187.5, 1675),
            "J12s": (1044, 850, 214),
            "T1": (644, 850, 137), "T2": (644, 850, 355), "T3": (644, 850, 558),
            "PP": (239, 850, 565), "FM3": (13.5, 827, 550), "J5": (450, 700, 1000), "J6": (450, 310, 1210),
            "PT": (535, 35, 900), "PTa": (525, 275, 891),
            "BTv": (600, -100, 860),
            "FAP2": (600, 275, 810),
            "FRIGO": (545, -60, 480),
            "PEv": (600, -636, 475),
            "Plth": (590, -636, 35),
            "TQ1": (225, M.pi(225, 20), 1758),
            "PL1": (55, M.pi(55, 1.5), 1875), "PL2": (395, M.pi(395, 1.5), 1875),
        }
        offs = {
            "M3": [(-0.9, 1.1), (-1.4, 0.6), (0.0, 1.3)],
            "M5": [(-1.5, 0.3), (-2.0, 0.8), (-1.4, -0.5)],
            "M6": [(-1.5, 0.4), (-2.0, 0.9), (-1.4, -0.4)],
            "M7": [(-1.5, 0.4), (-2.0, 0.9), (-1.4, -0.4)],
            "M8": [(-1.3, 1.2), (-1.8, 0.6), (0.8, 1.6)],
            "CM1": [(1.5, -0.8), (1.9, -0.2), (0.9, -1.4)],
            "CM2": [(1.6, -0.5), (2.0, 0.2), (1.1, -1.2)],
            "CM3": [(1.6, -0.3), (2.0, 0.4), (1.2, 1.0)],
            "CM4": [(1.7, -0.2), (1.9, 0.5), (1.3, -1.0)],
            "CM6": [(-1.7, 0.2), (-2.2, 0.7), (-1.4, -0.6)],
            "CM7": [(-1.7, 0.3), (-2.2, 0.8), (-1.4, -0.5)],
            "CM8": [(-1.7, 0.3), (-2.2, 0.8), (-1.4, -0.5)],
            "J12s": [(-0.6, -1.5), (1.1, -1.3), (-1.3, -1.1)],
            "T1": [(-1.6, -0.7), (-2.2, -0.2), (-1.2, -1.3)],
            "T2": [(-1.8, -0.4), (-2.3, -0.8), (-1.3, -1.1)],
            "T3": [(-1.9, 0.0), (-2.3, -0.5), (-1.4, 0.7)],
            "PP": [(-1.9, -0.5), (-2.4, 0.1), (-1.4, -1.2)],
            "FM3": [(-1.8, 0.2), (-2.2, -0.4), (-1.4, 0.9)],
            "J5": [(1.5, 0.5), (2.0, 0.0), (1.0, 1.2)],
            "J6": [(1.7, -0.2), (2.2, 0.4), (1.2, 1.0)],
            "PT": [(1.6, 0.7), (2.0, -0.3), (1.1, 1.3)],
            "PTa": [(1.5, -0.3), (1.9, 0.3), (1.1, -0.9)],
            "BTv": [(1.5, -0.5), (1.9, 0.2), (1.1, -1.0)],
            "FAP2": [(1.6, 0.4), (2.0, -0.3), (1.1, 0.9)],
            "FRIGO": [(1.5, -0.2), (1.6, 0.5), (1.0, -1.0)],
            "PEv": [(1.5, -0.2), (1.8, 0.5), (1.2, -0.8)],
            "Plth": [(1.3, -0.8), (1.7, -0.3), (0.8, -1.2)],
            "TQ1": [(1.6, 0.2), (2.1, -0.3), (1.3, 0.8)],
            "PL1": [(-1.6, 1.2), (-2.2, 0.6), (-1.0, 1.9)],
            "PL2": [(-1.2, 1.7), (0.8, 2.0), (-1.9, 1.1)],
        }
        ids = iso.label_ids(pg, a, cam, vis_ids, fs=5.5, targets=targets, offs=offs)
        nic_pts = {
            "N4": ((544, 850, 772), [(-1.6, 0.5), (-2.2, 0.1), (-1.3, 1.2)]),
        }
        nics = [nm for nm, (pt, of) in nic_pts.items() if auto_label(pg, a, nm, iso.proj(cam, *pt), fs=5.6, offs=of)]
        R_ev = M.EVIER["robinet"]
        extra_cfg = {
            "A-GC5": ((313, 821, 1650), [(-1.7, 0.4), (-2.2, -0.2), (-1.4, 1.0)]),
            "A-GC3": ((0, 568, 2128), [(-1.6, 0.9), (-2.1, 0.3), (-1.0, 1.5)]),
            "A-GC4": ((0, 417, 2310), [(-1.4, 1.1), (-1.9, 0.6), (0.6, 1.5)]),
            "M-Cr": ((M.GARDE_CORPS["main_courante_volee2"]["x"], 377, 2356), [(-1.5, 0.6), (-2.0, 0.1), (-1.1, 1.2)]),
            "Butée": ((525, 300, 908), [(1.5, 0.9), (1.9, 0.3), (0.9, 1.4)]),
            "S1": ((1150, 140, 1975), [(1.2, 1.0), (1.8, 0.5), (0.5, 1.5)]),
            "R1": ((0, 120, 2020), [(1.5, 0.8), (2.0, 0.2), (1.0, 1.4)]),
            "V1": ((0, 417, 1950), [(-1.5, 0.7), (-2.0, 0.1), (-0.9, 1.3)]),
            "V3": ((0, 855, 1950), [(-1.5, 0.3), (-2.0, -0.3), (-1.0, 0.9)]),
            "TR1": ((0, 640, 2127), [(-1.1, 1.0), (-1.7, 0.4), (0.6, 1.4)]),
            "ROBINET": ((R_ev["x"], R_ev["y"], 1080), [(1.4, 1.0), (0.6, 1.5), (1.9, 0.3)]),
        }
        extras = [k for k, (pt, of) in extra_cfg.items() if auto_label(pg, a, k, iso.proj(cam, *pt), fs=5.2, offs=of)]
        fen_cfg = {
            "Fen-C": ((-1, -860, 1340), [(1.6, -0.8), (2.2, -0.3), (1.2, -1.5)]),
            "Fen-S": ((-1, 1020, 1520), [(0.0, 1.2), (1.3, 0.4), (0.0, -1.2), (1.5, -0.5)]),
        }
        fen = [k for k, (pt, of) in fen_cfg.items() if auto_label(pg, a, k, iso.proj(cam, *pt), fs=5.8, offs=of)]
        ev_lbl = [("EVIER", nom_oss("EVIER"))] if auto_label(pg, a, "EVIER", iso.proj(cam, 410, -660, 912), fs=5.8, offs=[(1.6, 0.6), (1.0, 1.4), (2.1, -0.2)]) else []
        all_ids = ids + nics + extras + fen
    else:
        vis_ids = ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8",
                   "J14n", "E3", "E4", "E5", "CL2", "CM8", "J6", "J9", "J10b", "J10", "J10h", "FM2", "PT", "PTa", "L7", "BTv", "FAP2", "PEv", "Plth", "AP3", "AP4", "FRIGO", "TQ1", "PL1", "PL2"]
        targets = {
            "PT": (535, 35, 900), "PTa": (525, 275, 891),
            "TQ1": (225, M.pi(225, 20), 1758),
            "PL1": (55, M.pi(55, 1.5), 1875),
            "PL2": (395, M.pi(395, 1.5), 1875),
            "J14n": (850, 300, 420), "J9": (442.5, 218, 1220),
            "E3": (220, 160, 1116), "E4": (220, 160, 1338), "E5": (220, 130, 1560),
            "CM8": (200, 175.5, 1675), "CL2": (220, 250, 960),
            "FM2": (13.5, 120, 1010),
            "J10b": (2.5, 120, 938), "J10": (2.5, 130, 1225), "J10h": (2.5, 95, 1665),
            "BTv": (600, -100, 860),
            "FAP2": (600, 275, 440),
            "PEv": (600, -636, 475),
            "Plth": (590, -636, 35),
            "AP3": (562, -906, 420), "AP4": (14, -898, 420),
            "L7": (22, -935, 868),
        }
        offs = {
            "J14n": [(-1.3, -0.7), (-1.8, -0.2), (-0.8, -1.3)],
            "J9": [(1.4, 0.2), (1.9, -0.4), (1.0, 0.8)],
            "FM2": [(1.4, 0.4), (1.8, -0.1), (0.9, 1.0)],
            "TQ1": [(-1.6, 0.4), (-2.1, -0.2), (-1.2, 1.0)],
            "PL1": [(-1.4, 1.4), (-1.8, 0.8), (0.8, 1.8)],
            "PL2": [(-1.2, 1.6), (-1.8, 1.0), (0.9, 1.7)],
            "J10h": [(1.5, 0.6), (1.8, 0.1), (1.2, 1.1)],
            "J10": [(1.7, 0.2), (2.1, -0.3), (1.4, 0.8)],
            "J10b": [(1.8, -0.3), (2.2, 0.2), (1.4, -0.9)],
            "PT": [(-1.3, 1.1), (-1.8, 0.4), (0.6, 1.6)],
            "PTa": [(-1.5, 0.4), (-1.9, -0.2), (-1.0, 1.0)],
            "BTv": [(-1.0, -0.9), (-1.5, -0.4), (-0.4, -1.3)],
            "FAP2": [(-1.3, -0.3), (-1.7, 0.4), (-1.0, -0.9)],
            "PEv": [(0.0, -1.3), (-1.0, -1.1), (1.1, -0.9)],
            "Plth": [(1.2, -0.7), (0.2, -1.2), (-1.1, -0.8)],
            "AP3": [(1.6, -0.4), (2.0, -0.9), (1.0, -1.3)],
            "AP4": [(-1.4, -0.3), (-1.0, -1.2), (1.3, -0.6)],
        }
        ids = iso.label_ids(pg, a, cam, vis_ids, fs=5.5, targets=targets, offs=offs)
        R_ev = M.EVIER["robinet"]
        extra_cfg = {
            "A-GC5": ((313, 821, 1650), [(-1.6, 0.7), (-2.1, 0.1), (-1.2, 1.2)]),
            "A-GC3": ((0, 568, 2128), [(1.6, 0.2), (2.1, -0.3), (1.2, 0.8)]),
            "A-GC4": ((0, 417, 2310), [(1.4, 1.0), (1.9, 0.4), (0.7, 1.5)]),
            "M-Cr": ((M.GARDE_CORPS["main_courante_volee2"]["x"], 377, 2356), [(-1.5, 0.6), (-2.0, 0.1), (-1.1, 1.2)]),
            "Butée": ((525, 300, 908), [(-1.6, 0.6), (-2.0, 0.0), (-1.1, 1.2)]),
            "S1": ((1150, 140, 1975), [(-1.2, 1.0), (-1.8, 0.4), (0.4, 1.4)]),
            "R1": ((0, 120, 2020), [(-1.5, 0.8), (-2.0, 0.2), (-1.0, 1.4)]),
            "V1": ((0, 417, 1950), [(-1.5, 0.4), (-2.0, -0.2), (-1.0, 1.0)]),
            "MC1": ((0, -177.5, 2400), [(1.4, 0.5), (1.9, 0.0), (0.8, 1.1)]),
            "MC2": ((0, -932.5, 2400), [(1.4, 0.5), (1.9, 0.0), (0.8, 1.1)]),
            "ROBINET": ((R_ev["x"], R_ev["y"], 1080), [(-1.3, 1.1), (-1.8, 0.4), (0.7, 1.5)]),
        }
        extras = [k for k, (pt, of) in extra_cfg.items() if auto_label(pg, a, k, iso.proj(cam, *pt), fs=5.2, offs=of)]
        fen_cfg = {
            "Fen-C": ((-1, -680, 1500), [(-1.4, 0.4), (-1.4, -0.6), (0.0, 1.3), (-0.8, 1.1)]),
            "Fen-S": ((-1, 1150, 1630), [(-1.4, 0.8), (-1.8, 0.2), (0.8, 1.4)]),
        }
        fen = [k for k, (pt, of) in fen_cfg.items() if auto_label(pg, a, k, iso.proj(cam, *pt), fs=5.8, offs=of)]
        cx0, cx1, cy0, cy1 = M.EVIER["decoupe"]
        ev_lbl = [("EVIER", nom_oss("EVIER"))] if auto_label(pg, a, "EVIER", iso.proj(cam, (cx0 + cx1) / 2, (cy0 + cy1) / 2, 912), fs=5.8) else []
        all_ids = ids + extras + fen
    lib.legend(pg, lib.LEG, [(k, nom_oss(k)) for k in all_ids] + ev_lbl, ref, n, note="orange : ossature ; bleu : fenêtres ; bleu pâle : évier/robinet ; BFr1/BFr2 au sol sous frigo (C:1.8)")
    return [pg]
@chap("A:1.2", "Perspective depuis le sud-est", late=True)
def c12(n): return persp("A:1.2", "SE", "Perspective depuis le sud-est", n, "Vue d'ensemble, côté salon")
@chap("A:1.3", "Perspective depuis le nord-est", late=True)
def c13(n): return persp("A:1.3", "NE", "Perspective depuis le nord-est", n, "Vue d'ensemble, côté cuisine")

def cotes_vue(pg, a, vue):
    """lot C : taille de chaque élément (flèches) et report des positions sur les axes, vues SUD / EST / NORD"""
    mar = [f"M{i}" for i in range(1, 9)]; R = lib.rects(vue, mar + ["PP", "T1", "PL1"])
    zs = [0] + [M.PIECES[m].box[5] for m in mar]; z_pl = M.MEZZANINE["plancher_z"][1]
    rises = lambda bord: [(zs[i], zs[i + 1], bord) for i in range(8)]
    hs = sorted({v for k in mar for v in R[k][:2]})
    if vue == "SUD":
        lib.cotes(pg, a, [(R[k][0], R[k][1], 0) for k in ("PP", "T1")], -190, -60)
        lib.cotes(pg, a, rises(1250), 1520, 80, horiz=False)
        lib.cotes(pg, a, [(R[k][2], R[k][3], R[k][0]) for k in ("PP", "PL1")], -95, -60, horiz=False)
    elif vue == "NORD":
        lib.cotes(pg, a, [(R[k][0], R[k][1], 0) for k in mar], -190, -60)
        lib.cotes(pg, a, rises(-1250), -1480, -80, horiz=False)
    else:
        lib.cotes(pg, a, [(R["M1"][0], R["M1"][1], 0)], -190, -60)
        lib.cotes(pg, a, rises(0), 70, 80, horiz=False)
        for k, (y0, y1, z0, z1) in M.FENETRES.items():
            h0, h1 = -y1, -y0
            lib.cotes(pg, a, [(h0, h1, z0 + (z1 - z0) * 0.13)], z0 + (z1 - z0) * 0.13, 1, fs=5.5)
            lib.cotes(pg, a, [(z0, z1, h0)], (h0 + h1) / 2 + (h1 - h0) * 0.28, 1, horiz=False, fs=5.5)
        hs = sorted({v for k in mar for v in R[k][:2]} | {v for k, (y0, y1, z0, z1) in M.FENETRES.items() for v in (-y1, -y0)})
    zt = zs + [z_pl] + ([v for _, (y0, y1, z0, z1) in M.FENETRES.items() for v in (z0, z1)] if vue == "EST" else [])
    lib.positions(a, hs, zt, fx=(lambda v: f"{-v:g}") if vue != "SUD" else (lambda v: f"{v:g}"), tol=18, tolx=35 if vue == "EST" else None, rot=0)

def vue_page(ref, vue, titre, n, sub, ossature=False, evier=False):
    """vue SUD / EST / NORD : schéma à gauche (fenêtre de tracé réservée aux étiquettes en marge), légende à droite.
    Retourne (page, axes, fenêtre x, fenêtre y) ; l'appelant pose les étiquettes puis la légende."""
    pg = Page(titre, ref, n, sub=sub); a = pg.ax(lib.PLAN)
    lib.draw_vue(pg, a, vue, ossature=ossature, evier=evier)
    if vue == "SUD":
        xw, yw = (-150, 2400), (-250, 2200); mg = lib.marge(lib.PLAN, (2550, 2450), cols=1); marges = (mg, 0)
        ticks(a, list(range(0, 2400, 250)), list(range(0, 2001, 250)), "X (mm)", "Z (mm)")
        xs = [0, 450, 650, 850, 1050, 1250]
        for x0, x1 in zip(xs, xs[1:]): dim(pg, a, (x0, 0), (x1, 0), -110, f"{x1 - x0:g}")
        pg.triad(a, (1500, 300), [(1, 0, "X"), (0, 1, "Z")], 250)
    elif vue == "NORD":
        xw, yw = (-2400, 150), (-250, 2200); mg = lib.marge(lib.PLAN, (2550, 2450), cols=1); marges = (0, mg)
        ticks(a, list(range(-2250, 1, 250)), list(range(0, 2001, 250)), "−X (mm) : mur à droite", "Z (mm)", xfmt=lambda v: f"{-v:g}")
        dim(pg, a, (-1250, 0), (0, 0), -110, "1250")
        pg.triad(a, (-1900, 300), [(-1, 0, "X"), (0, 1, "Z")], 250)
    else:
        xw, yw = (-1100, 1100), (-250, 2200); mg = lib.marge(lib.PLAN, (2200, 2450), cols=2); marges = (mg, mg)
        ticks(a, list(range(-1000, 1001, 250)), list(range(0, 2001, 250)), "Y (mm) : salon à gauche, mezzanine à droite", "Z (mm)", xfmt=lambda v: f"{-v:g}")
        ys = [850, 562.5, 375, 187.5, 0]
        for y0, y1 in zip(ys, ys[1:]): dim(pg, a, (-y0, 0), (-y1, 0), -110, f"{y0 - y1:g}")
        pg.triad(a, (700, 300), [(-1, 0, "Y"), (0, 1, "Z")], 250)
    if vue in ("SUD", "NORD"):
        zm8 = M.PIECES["M8"].box[5]; zpl = M.MEZZANINE["plancher_z"][1]
        dim(pg, a, (1330 if vue == "SUD" else -1330, 0), (1330 if vue == "SUD" else -1330, zm8), 60, f"{zm8:g}", horiz=False)
        dim(pg, a, (1330 if vue == "SUD" else -1330, zm8), (1330 if vue == "SUD" else -1330, zpl), 60, f"{zpl - zm8:g}", horiz=False)
    cotes_vue(pg, a, vue)
    pg.text(a, 0.5, 1.012, lib.VUES[vue]["title"], transform=a.transAxes, ha="center", fontsize=8)
    lib.clip(a, xw, yw, marges)
    return pg, a, xw, yw

def etiquetes(pg, a, items, xw, ref, n, xl=True, xr=False, mid=None, note="", fs=6.0, leg_ids=None):
    """étiquettes en marge (colonne gauche et/ou droite de la fenêtre xw) + légende encadrée à droite"""
    lib.side_labels(pg, a, items, xl=xw[0] - 45 if xl else None, xr=xw[1] + 45 if xr else None, mid=mid, fs=fs)
    ids = leg_ids if leg_ids is not None else [k for k, _ in items]
    lib.legend(pg, lib.LEG, [(k, nom_oss(k)) for k in ids], ref, n, note=note)

@chap("A:1.4", "Vue SUD", late=True)
def c14(n):
    pg, a, xw, yw = vue_page("A:1.4", "SUD", "Vue SUD — depuis le salon", n, "Façade des marches et des caissons")
    pts = {}
    for k in ("M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "PP", "T1", "T2", "T3", "J12s", "J5", "J6", "FM3", "LM", "L5", "PT", "PTa", "TQ1", "CM6", "CM7", "CM8", "PL1", "PL2"):
        b = M.PIECES[k].box
        if k == "J5": pts[k] = (b[1], 990)
        elif k == "J6": pts[k] = (b[1], 1450)
        elif k == "J12s": pts[k] = (1044, 130)
        elif k == "PL2": pts[k] = (b[1], (b[4] + b[5]) / 2)
        elif k == "FM3": pts[k] = (13.5, 550)
        elif k == "PT": pts[k] = (225, 891)
        elif k == "TQ1": pts[k] = (225, 1759)
        elif k in ("CM6", "CM7", "CM8"): pts[k] = (442, {"CM6": 1227, "CM7": 1440, "CM8": 1670}[k])
        else: pts[k] = ((b[0] + b[1]) / 2, (b[4] + b[5]) / 2)
    b = M.PIECES["CM4"].box; pts["CM4"] = ((b[0] + b[1]) / 2, 770)
    for nm, x, z, *_ in M.NICHES:
        x0, x1 = (float(v) for v in x.split("–")); z0, z1 = (float(v) for v in z.split("–"))
        pts[nm] = ((x0 + x1) / 2, (z0 + z1) / 2)
    pts["Butée"] = (525, 908)
    placed = set()
    for k in ("PP", "T1", "T2", "T3", "J12s", "N4"):
        if lib.inline_label(pg, a, k, *pts[k], fs=5.8, fc=None):
            placed.add(k)
    local_offs = {
        "M4": [(0.0, 1.0), (-0.5, 1.15), (0.6, 1.0)],
        "M3": [(0.0, 1.0), (-0.5, 1.15), (0.6, 1.0)],
        "M2": [(0.0, 1.0), (-0.5, 1.15), (0.6, 1.0)],
        "M1": [(0.0, 1.0), (-0.5, 1.15), (0.6, 1.0)],
        "CM4": [(1.1, 0.9), (1.3, 0.4), (0.7, 1.5)],
        "PTa": [(1.3, -0.1), (1.3, -0.6), (1.0, 0.5)],
        "Butée": [(1.2, 0.6), (0.7, 1.2), (1.5, 0.2)],
        "J5": [(1.2, 1.1), (1.5, 0.6), (0.8, 1.5)],
        "CM6": [(1.3, 0.0), (1.3, 0.6), (1.3, -0.6)],
        "J6": [(1.4, 0.0), (1.4, 0.6), (1.4, -0.6)],
        "CM7": [(1.3, 0.0), (1.3, 0.6), (1.3, -0.6)],
        "CM8": [(1.3, 0.0), (1.3, 0.6), (1.3, -0.6)],
        "TQ1": [(1.4, -0.2), (1.4, 0.4), (1.1, -0.8)],
        "PL2": [(1.3, 0.0), (1.3, -0.6), (1.3, 0.6)],
    }
    for k, of in local_offs.items():
        if auto_label(pg, a, k, pts[k], unit=105, fs=5.4, offs=of):
            placed.add(k)
    # Baguette chêne 12×15 mm (P5) à l'arête M4–PTa (X 450–600, Y 300, Z 900)
    a.add_patch(Rectangle((450, 900), 150, 15, fc="#b8864b", ec="#3d270c", lw=0.6, zorder=6.5))
    # Sens d'ouverture porte PP (3 paumelles de surface côté FM3 / mur gauche X 30, ouverture vers gauche)
    b_pp = M.PIECES["PP"].box
    for zp_ in (180, 565, 950):
        a.add_patch(Rectangle((b_pp[0] - 8, zp_ - 14), 10, 28, fc="#333", ec="#111", lw=0.35, zorder=7.0))
    a.plot([b_pp[0], b_pp[1], b_pp[0]], [b_pp[4], (b_pp[4] + b_pp[5]) / 2, b_pp[5]], color="#1f4fd8", lw=0.55, ls=(0, (3, 2)), zorder=6.8)
    items = [(k, pts[k]) for k in pts if k not in placed] + [("S1", (900, sum(M.MEZZANINE["S1_z"]) / 2)), ("A-GC5", (313, 1650))]
    etiquetes(pg, a, items, xw, "A:1.4", n, fs=5.5, leg_ids=list(pts) + ["S1", "A-GC5"])
    pg.note("INFO", "Mur gauche vu par la tranche (fenêtres : A:1.5, A:2.3, C:1.6). PP : 3× paumelles de surface côté mur FM3 (tirets bleus = ouverture). Baguette chêne 12×15mm (P5) à Y 300 / Z 900.")
    return [pg]
@chap("A:1.5", "Vue EST", late=True)
def c15(n):
    pg, a, xw, yw = vue_page("A:1.5", "EST", "Vue EST — depuis l'entrée", n, "Profil de la volée, de la mezzanine et du mur", ossature=True, evier=True)
    nez = M.pi(450, 0); bout = max(y for _, y in M.MEZZANINE["S1_poly"])
    pg.note("INFO", f"Nez oblique (A:2.4) : mezzanine jusqu'à Y {lib.mm(bout)} (droit escalier ≤ Y {lib.mm(round(nez))}). Joue J5+J6 pleine. PEv : charnières Ø35 côté frigo Y −354 (ouv. 95°, A:4.5). BFr1/BFr2 au sol (violet, C:1.8).")
    all_pts = [(k, (-(y0 + y1) / 2, (z0 + z1) / 2)) for k, (y0, y1, z0, z1) in M.FENETRES.items()]
    for k in ("M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "J5", "J6", "PTa", "Tv4", "BTv", "FAP2", "PEv", "Plth", "AP1", "AP2", "AP3", "FRIGO", "TQ1", "PL2"):
        p = (-110, 1759) if k == "TQ1" else lib.visible("EST", k)
        if p: all_pts.append((k, p))
    all_pts.append(("PT", (200, 891)))
    E = M.EVIER; R_ev = E["robinet"]
    all_pts += [("EVIER", (-(E["contour"][2] + E["contour"][3]) / 2, 906)),
                ("ROBINET", (-R_ev["y"], 900 + R_ev["hauteur"] - 40)),
                ("S1", (-140, sum(M.MEZZANINE["S1_z"]) / 2)),
                ("A-GC5", (-821, 1650)),
                ("M-Cr", (-377, 2356)),
                ("Butée", (-294, 908)),
                ("BFr1/BFr2", (270, 9)),
                ("V3", (-855.5, 1950)), ("V1", (-417.5, 2550)),
                ("TR1", (-640, 2127)), ("R1", (120, 2020)),
                ("MC1", (177.5, 2550)), ("MC2", (932.5, 2550))]
    inline_pos = {"FRIGO": (-100, 420), "PEv": (636, 475), "Plth": (636, 35), "BTv": (50, 859.5),
                  "J5": (-705, 1000), "J6": (-280, 1450),
                  "Fen-S": (-1075, 1560), "Fen-C": (560, 1560)}
    placed = {k for k, pos in inline_pos.items() if lib.inline_label(pg, a, k, *pos, fs=5.2 if k == "BTv" else 5.7, fc="white" if k == "BTv" else None, pad=0.25)}
    pg.texts.append(a.text(-275, 610, "FAP2", fontsize=5.1, ha="center", va="center", weight="bold", color="#111", rotation=90, zorder=9.2))
    placed.add("FAP2")
    pt_map = dict(all_pts)
    for k, of in (("M4", [(0.0, 1.0), (-0.7, 1.0)]), ("PTa", [(0.9, 0.8), (0.2, 1.2)]), ("Butée", [(-0.8, 1.1), (0.0, 1.3)])):
        if k in pt_map and auto_label(pg, a, k, pt_map[k], unit=95, fs=5.3, offs=of):
            placed.add(k)
    # Cote hauteur FRIGO 818mm (côté nord intérieur libre)
    dim(pg, a, (265, 0), (265, 818), 0, "818", fs=5.0, horiz=False)
    # Baguette chêne 12×15 mm (P5) en coupe vue EST (Y 288–300, Z 900–915)
    a.add_patch(Rectangle((-300, 900), 12, 15, fc="#b8864b", ec="#3d270c", lw=0.6, zorder=6.5))
    # Butées sol frigo BFr1/BFr2 (retrait socle, Z 0–18, violet)
    for y0_b, y1_b in ((-330, -210), (120, 240)):
        a.add_patch(Rectangle((-y1_b, 0), y1_b - y0_b, 18, fc="#7b1fa2", ec="#3b0764", lw=0.5, alpha=0.85, zorder=6.4))
    items = [(k, p) for k, p in all_pts if k not in placed]
    etiquetes(pg, a, items, xw, "A:1.5", n, xl=True, xr=True, mid=0, note="orange : ossature ; bleu : fenêtres ; bleu pâle : évier/robinet ; violet : BFr1/BFr2", fs=5.1, leg_ids=[k for k, _ in all_pts])
    return [pg]
@chap("A:1.6", "Vue NORD", late=True)
def c16(n):
    pg, a, xw, yw = vue_page("A:1.6", "NORD", "Vue NORD — depuis la cuisine, mur à droite", n, "Vue depuis la cuisine, mur à droite", evier=True)
    all_pts = []
    for k in ("M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "J14n", "J10b", "J10", "J10h", "E5", "E4", "E3", "CM7", "CM8", "TQ1", "CL2", "Tv4", "AP3", "AP4", "L7", "PEv", "Plth", "JEv", "FTk", "PlEv", "PL1", "PL2"):
        if k == "J10": p = (-2.5, 1225)
        elif k == "J14n": p = (-850, 320)
        elif k == "CM7": p = (-225, 1210)
        elif k == "L7": p = (-22.5, 868.5)
        elif k == "AP4": p = (-13.5, 420)
        elif k == "Plth": p = (-25, 35)
        else: p = lib.visible("NORD", k)
        if p: all_pts.append((k, p))
    all_pts.append(("PT", (-25, 891)))
    pts_c = M.garde_corps_path(True)
    agc_x = -pts_c[0][0]
    for p0_, p1_ in zip(pts_c, pts_c[1:]):
        if (p0_[2] - 1865) * (p1_[2] - 1865) <= 0 and p1_[2] != p0_[2]:
            t_ = (1865 - p0_[2]) / (p1_[2] - p0_[2])
            agc_x = -(p0_[0] + t_ * (p1_[0] - p0_[0]))
            break
    E = M.EVIER; R_ev = E["robinet"]
    all_pts += [("EVIER", (-(E["decoupe"][0] + E["decoupe"][1]) / 2, 775)),
                ("ROBINET", (-R_ev["x"], 900 + R_ev["hauteur"] - 40)),
                ("S1", (-900, sum(M.MEZZANINE["S1_z"]) / 2)),
                ("A-GC5", (agc_x, 1865))]
    inline_pos = {"J14n": (-750, 280), "CM8": (-220, 1665), "EVIER": (-335, 766),
                  "FTk": (-195, 325), "PlEv": (-367.5, 98)}
    placed = {k for k, pos in inline_pos.items() if lib.inline_label(pg, a, k, *pos, fs=5.2 if k in ("FTk", "PlEv") else 6.0, fc=lib.PALE if k == "J14n" else ("white" if k in ("FTk", "PlEv") else None), pad=0.25)}
    pg.texts.append(a.text(-225, 1430, "CL2\n2×360", fontsize=4.6, ha="center", va="center", color="#246680", weight="bold", zorder=8.8, bbox=dict(fc="white", ec="none", alpha=0.88, pad=0.6)))
    placed.add("CL2")
    pt_map = dict(all_pts)
    for k in ("M1", "M2", "M3", "M4"):
        if k in pt_map and auto_label(pg, a, k, pt_map[k], unit=105, fs=5.6, offs=[(0.0, 1.15), (-0.5, 1.15)]):
            placed.add(k)
    items = [(k, p) for k, p in all_pts if k not in placed]
    etiquetes(pg, a, items, xw, "A:1.6", n, xl=False, xr=True, note="bleu pâle : évier et robinet (bac sous le plan)", fs=5.1, leg_ids=[k for k, _ in all_pts])
    pg.note("INFO", "CL2 ajourée au-dessus d'E3 (2 fenêtres 360mm, E3 Y 363 / E4 Y 363,7mm ; B:4.3). Joue murale J10/J10b/J10h (CP marine 5, X 0–5, taquets Ta1–Ta6, Ta17, Ta18 ; B:4.6) :\nE3–E5 recalées à 430mm (X 5–435, CP 12 [11,3]). Meuble évier affleurant X 600 (PEv, JEv, FTk 15 cm, PlEv CP 12, Plth) en A:4.2.")
    return [pg]

def dessus_page(ref, titre, n, sub="", xl=(-120, 2400), yl=(-1100, 1000), keys=None, alpha_panels=False, evier=False):
    pg = Page(titre, ref, n, sub=sub); a = pg.ax(lib.PLAN); lib.draw_dessus(pg, a, evier=evier); a.set_xlim(*xl); a.set_ylim(*yl)
    ticks(a, [v for v in range(int(xl[0] // 250 * 250), int(xl[1]), 250)], [v for v in range(int(yl[0] // 250 * 250), int(yl[1]), 250)],
          "X (mm)", "Y (mm) : mezzanine en haut", yfmt=FMT_Y)
    return pg, a
@chap("A:1.7", "Vue de DESSUS", late=True)
def c17(n):
    xw, yw = (-330, 1500), (-1120, 1110)
    pg, a = dessus_page("A:1.7", "Vue de DESSUS — depuis le plafond, mezzanine en haut", n, "Emprise au sol (cotes X, Y), niveau Z de chaque marche", xl=xw, yl=yw, evier=True)
    B = {k: M.PIECES[k].box for k in M.PIECES}; nord = M.pi(0, 3)       # M8 : bord nord oblique, cote au mur
    mar = [f"M{i}" for i in range(1, 9)]
    lib.cotes(pg, a, [(B[k][0], B[k][1], -B[k][3]) for k in mar], -910, -75)
    lib.cotes(pg, a, [(0, B["M1"][1], -B["M1"][3])], -1060, -75)
    lib.cotes(pg, a, [(B[k][0], B[k][1], -B[k][2]) for k in ("PTa", "PT")], -B["PT"][2] + 50, 70)
    lib.cotes(pg, a, [(-B[k][3], -(nord if k == "M8" else B[k][2]), 0) for k in ("M5", "M6", "M7", "M8", "PT")], -80, -95, horiz=False)
    lib.cotes(pg, a, [(-B[k][3], -B[k][2], B[k][1]) for k in ("M1", "PTa")], 1330, 95, horiz=False)
    lib.positions(a, [0, 450, 600, 650, 850, 1050, 1250], [-v for v in (-920, 0, round(M.pi(450, 3), 1), 187.5, 250, 300, 375, 562.5, 850)], fy=FMT_Y)
    for k in mar:
        x0, x1, y0, y1, z0, z1 = B[k]
        pg.text(a, (x0 + x1) / 2, -(y0 + y1) / 2 + (0 if k != "M8" else -20), f"{k}\nZ {lib.mm(z1)}", fontsize=6, ha="center", va="center", zorder=9, bbox=dict(fc=lib.PALE, ec="none", pad=0.6))
    pg.triad(a, None, [(1, 0, "X"), (0, 1, "−Y")], 0)
    giron_450 = f"{187.5 - M.pi(450, 3):.1f}".replace(".", ",")
    pg.text(a, 0.5, 1.01, f"mezzanine hachurée ; Z = dessus de marche ; M8 : bord nord oblique (giron utile {giron_450}mm à X 450mm)", transform=a.transAxes, ha="center", fontsize=6.4)
    mg = lib.marge(lib.PLAN, (1830, 2230), cols=1); lib.clip(a, xw, yw, (0, mg))
    # Emprises cachées en vue dessus : FRIGO, PL1, PL2, TQ1, Butée chêne P5
    cachee(a, "FRIGO", lw=0.75)
    for ck_ in ("PL1", "PL2", "TQ1"):
        cachee(a, ck_, lw=0.65)
    a.add_patch(Rectangle((450, -300), 150, 12, fc="#b8864b", ec="#3d270c", lw=0.6, zorder=6.5))
    # M1..M8 sont déjà inscrits sur chaque marche ; évier écrit dans son bac
    E = M.EVIER; R_ev = E["robinet"]; ev_pt = ((E["decoupe"][0] + E["decoupe"][1]) / 2, -(E["decoupe"][2] + E["decoupe"][3]) / 2)
    items = [
        ("L7", (22.5, 935)), ("PTa", (525, -275)), ("PT", (300, 40)), ("Butée", (525, -294)),
        ("FRIGO", (325, 100)), ("ROBINET", (R_ev["x"], -R_ev["y"])),
        ("PL1", (55, -M.pi(55, 1.5))), ("PL2", (395, -M.pi(395, 1.5))),
        ("TQ1", (225, -M.pi(225, 20))), ("S1", (950, -M.pi(950, -17.5))),
    ]
    if not lib.inline_label(pg, a, "EVIER", *ev_pt, fs=5.8, fc=lib.PALE, pad=0.6):
        items.append(("EVIER", ev_pt))
    leg_keys = ["M1–M8"] + [k for k, _ in items] + (["EVIER"] if all(k != "EVIER" for k, _ in items) else [])
    leg_ent = [("M1–M8", "Marches CP bouleau 21 (Z 225 → 1800)", lib.CTX["elem"].get("M1"))] + [(k, nom_oss(k)) for k in leg_keys[1:]]
    lib.side_labels(pg, a, items, xr=xw[1] + 45, fs=5.6)
    lib.legend(pg, lib.LEG, leg_ent, "A:1.7", n, note="tirets : cachées (FRIGO, PL1/PL2, TQ1) ; bleu pâle : évier/robinet")
    return [pg]

# ------------------------------------------------------------------ chapitre 2
def ossature_est(pg, a, with_labels=True):
    for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
        a.add_patch(Rectangle((-y1, z0), y1 - y0, z1 - z0, fc=lib.ORANGE, ec="#a55a00", lw=0.3, alpha=0.5, zorder=1.5))
    for k, (y0, y1, z0, z1) in M.FENETRES.items():
        a.add_patch(Rectangle((-y1, z0), y1 - y0, z1 - z0, fc=lib.BLEU, ec="#3b8aa3", lw=0.6, alpha=0.6, zorder=1.6))

@chap("A:2.1", "Élévation de l'ossature (vue EST)", late=True)
def c21(n):
    pg = Page("Élévation de l'ossature du mur gauche (vue EST, plan Y-Z)", "A:2.1", n, sub="Montants, traverses et fenêtres du mur (tableau en A:2.2, coupe E en A:2.3)")
    a = pg.fig.add_axes((0.045, 0.13, 0.66, 0.75)); a.set_aspect("equal", adjustable="box")
    ossature_est(pg, a)
    for h0, h1, z0, z1 in lib.mezzanine_rect("EST"): a.add_patch(Rectangle((h0, z0), h1 - h0, z1 - z0, fc="#cfcfcf", ec="#555", lw=0.4, hatch="\\\\", zorder=1.7))
    # Parements muraux X = 0 : crédence 5 mm KC6 (Z 900→~1479 sous Fen-C & gauche vers J10) + lambris peuplier 16 mm autour (hors escalier/frigo/L7)
    a.add_patch(Polygon([(920, 900), (195, 900), (195, 1222), (920, 1222)], fc="#d6f0f5", ec="#1a6f8a", lw=0.65, hatch="..", alpha=0.65, zorder=1.4))
    a.add_patch(Polygon([(195, 900), (-6, 900), (-6, 1479), (195, 1479)], fc="#d6f0f5", ec="#1a6f8a", lw=0.65, hatch="..", alpha=0.65, zorder=1.4))
    a.plot([-6, 195], [1479, 1479], color="#c0504d", lw=0.9, ls="--", zorder=2.2)
    pg.text(a, 560, 1055, "Crédence KC6 (5 mm)\nZ 900 → 1222 / ~1479", fontsize=4.4, ha="center", va="center", color="#12556b", weight="bold",
            bbox=dict(fc="white", ec="none", alpha=0.82, pad=0.35), zorder=2.4)
    pg.text(a, 95, 1495, "ressaut 11 mm", fontsize=4.0, ha="center", va="bottom", color="#c0504d", weight="bold", zorder=2.4)
    a.add_patch(Rectangle((-1480, 15), 607, 1207, fc="#efe2c8", ec="#8c6d3f", lw=0.45, hatch="...", alpha=0.35, zorder=1.2))
    a.add_patch(Rectangle((-1480, 1695), 607, M.PLAFOND_Z - 1695, fc="#efe2c8", ec="#8c6d3f", lw=0.45, hatch="...", alpha=0.35, zorder=1.2))
    a.add_patch(Rectangle((-873, 1736), 1793, M.PLAFOND_Z - 1736, fc="#efe2c8", ec="#8c6d3f", lw=0.45, hatch="...", alpha=0.35, zorder=1.2))
    pg.text(a, -1200, 620, "Lambris 16 mm\n(autour escalier)", fontsize=4.5, ha="center", va="center", color="#6d4c1d", weight="bold",
            bbox=dict(fc="white", ec="none", alpha=0.78, pad=0.35), zorder=2.4)
    # Contour fantôme discret : plan de travail (Z 900) et escalier (M5–M8 / M4) pour calage des appuis
    a.add_patch(Rectangle((-300, 882), 1220, 18, fc="none", ec="#444", lw=0.55, ls=(0, (3, 2)), zorder=1.8))
    for mk in ("M4", "M5", "M6", "M7", "M8"):
        b_ = M.PIECES[mk].box
        a.add_patch(Rectangle((-b_[3], b_[4]), b_[3] - b_[2], b_[5] - b_[4], fc="none", ec="#666", lw=0.45, ls=":", zorder=1.8))
    a.plot([-1500, 1100], [0, 0], color="k", lw=0.8); a.plot([-1500, 1100], [M.PLAFOND_Z] * 2, color="k", lw=0.8)
    ticks(a, list(range(-1000, 1001, 250)), list(range(0, 3000, 250)), "Y (mm) : salon à gauche", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    for k, (y0, y1, z0, z1) in M.FENETRES.items():
        lib.cotes(pg, a, [(-y1, -y0, z0 + (z1 - z0) * 0.2)], z0 + (z1 - z0) * 0.2, 1, fs=5.5)
        lib.cotes(pg, a, [(z0, z1, -y1)], -y1 + (y1 - y0) * 0.28, 1, horiz=False, fs=5.5)
    lib.positions(a, [-v for m in M.OSSATURE.values() for v in m[1:3]] + [-v for f in M.FENETRES.values() for v in f[:2]],
                  [v for m in M.OSSATURE.values() for v in m[3:5]] + [M.PLAFOND_Z], fx=lambda v: f"{-v:g}", tol=34, rot=90)
    lib.clip(a, (-1480, 970), (-100, 2960), (330, 330))
    all_pts = []
    for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
        h = -(y0 + y1) / 2; v = (z0 + z1) / 2
        if k == "LB": h = -1300
        elif k == "R1": h = 700
        elif k in ("V1", "MC1", "MC2"): v = 2550
        elif k == "V3": v = 1500
        elif y1 - y0 > z1 - z0: h = -y1 + (y1 - y0) * 0.25           # traverses : point au quart, hors montants
        else: v = z0 + (z1 - z0) * 0.62
        all_pts.append((k, (min(max(h, -1470), 960), v)))
    for k, (y0, y1, z0, z1) in M.FENETRES.items():
        all_pts.append((k, ((max(-y1, -1480) + min(-y0, 970)) / 2, (z0 + z1) / 2)))
    all_pts.append(("S1", (-150, sum(M.MEZZANINE["S1_z"]) / 2)))
    all_pts.append(("Mezz.", (600, sum(M.MEZZANINE["plancher_z"]) / 2)))
    all_pts.append(("PT", (-150, 891)))
    inline_pos = {"Fen-S": (-1150, 1550), "Fen-C": (560, 1550)}
    placed = {k for k, pos in inline_pos.items() if lib.inline_label(pg, a, k, *pos, fs=5.8, fc=None)}
    lib.side_labels(pg, a, [i for i in all_pts if i[0] not in placed], xl=-1540, xr=1030, mid=0)
    leg_pts = all_pts + [("KC6", (0, 0)), ("Lambris", (0, 0))]
    lib.legend(pg, (0.74, 0.23, 0.245, 0.65), [(k, nom_oss(k)) for k, _ in leg_pts], "A:2.1", n, note="pointillés : gabarit escalier M4–M8 & PT ; hachures cyan : KC6 5 mm ; sable : lambris 16 mm (autour)")
    pg.triad(a, None, [(-1, 0, "Y"), (0, 1, "Z")], 0) ; pg.ast("A:2.1")
    pg.text(a, 0.5, 1.02, "vue EST : salon à gauche, mezzanine à droite ; ossature + zones parements (crédence 5 mm & lambris 16 mm)", transform=a.transAxes, ha="center", fontsize=6.7)
    return [pg]

@chap("A:2.2", "Tableau de l'ossature")
def c22_tab(n):
    for k in list(M.OSSATURE) + list(M.FENETRES):
        lib.CTX["elem"][k] = n
    rows = [[k, v[0], f"{v[1]} → {v[2]}mm", f"{v[3]} → {v[4]}mm", v[5], v[6]] for k, v in M.OSSATURE.items()]
    rows += [["S1", "Solive nez de mezzanine", "suit nez oblique (0 → 169mm)", f"{M.MEZZANINE['S1_z'][0]} → {M.MEZZANINE['S1_z'][1]}mm", "35 en Y × 82 en Z", "porte PL1/PL2 (nez oblique, A:2.4)"]]
    rows += [[k, "Fenêtre (ouverture)", f"{v[0]} → {v[1]}mm", f"{v[2]} → {v[3]}mm", "—", "dans le plan du mur (X < 0)"] for k, v in M.FENETRES.items()]
    return lib.table_pages("A:2.2", "Tableau de l'ossature", n, ["ID", "Désignation", "Y", "Z", "Section (plan Y-Z)", "Rôle"], rows, [.07, .26, .18, .13, .13, .23], fs=6.7, sub="Position, section et rôle de chaque pièce d'ossature (élévation en A:2.1, coupe E en A:2.3)")

@chap("A:2.3", "Coupe E horizontale (Z 1500mm)", late=True)
def c23_coupeE(n):
    pe = Page("Coupe E : coupe horizontale à Z 1500mm (vue de dessus)", "A:2.3", n, sub="Montants et fenêtres du mur, vus en plan")
    b = pe.fig.add_axes((0.045, 0.13, 0.66, 0.75)); b.set_aspect("equal", adjustable="box")
    cut = lib.draw_cut(pe, b, 2, 1500, "Z"); items = []
    for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
        if z0 < 1500 < z1:
            b.add_patch(Rectangle((-45, -y1), 45, y1 - y0, fc=lib.ORANGE, ec="#a55a00", lw=0.4, alpha=0.6, zorder=2))
            items.append((k, (-22, -(y0 + y1) / 2)))
    for k, (y0, y1, z0, z1) in M.FENETRES.items():
        b.add_patch(Rectangle((-45, -y1), 45, y1 - y0, fc=lib.BLEU, ec="#3b8aa3", lw=0.5, zorder=2.5))
        items.append((k, (-22, (max(-y1, -1000) + min(-y0, 1000)) / 2)))
    for k in M.PIECES:
        if k in cut:
            x0, x1, y0, y1, *_ = M.PIECES[k].box
            items.append((k, (22.5, -(y0 + y1) / 2) if k == "CL2" else ((x0 + x1) / 2, -(y0 + y1) / 2)))
    b.plot([0, 1300, 1300, 0, 0], [0, -M.pi(1300), 920, 920, 0], color="#555", lw=0.6, ls=":")   # mezzanine (pointillés)
    all_items = list(items) + [("Mezz.", (850, 620))]
    side_items = list(items)
    if not lib.inline_label(pe, b, "Mezz.", 850, 620, fs=6.0, fc=None):
        side_items.append(("Mezz.", (900, 600)))
    ticks(b, list(range(0, 1500, 250)), list(range(-1000, 1001, 250)), "X (mm)", "Y (mm) : mezzanine en haut", yfmt=FMT_Y)
    ck = [k for k in M.PIECES if k in cut]; Rz = lib.rects("DESSUS", ck)
    lib.cotes(pe, b, [(r[0], r[1], r[2]) for r in Rz.values()], -930, -60, minlen=130)
    lib.cotes(pe, b, [(r[2], r[3], r[1]) for r in Rz.values()], 520, 70, horiz=False, minlen=130)
    lib.positions(b, [v for r in Rz.values() for v in r[:2]] + [-45], [v for r in Rz.values() for v in r[2:]] + [-920, 0], fy=FMT_Y, tol=25)
    lib.clip(b, (-60, 1350), (-1100, 1000), (260, 0))
    xl_items = [i for i in side_items if i[1][0] < 0 or i[0] == "J10"]
    xr_items = [i for i in side_items if i not in xl_items]
    lib.side_labels(pe, b, xl_items, xl=-120)
    lib.side_labels(pe, b, xr_items, xr=1080)
    lib.legend(pe, (0.74, 0.3, 0.245, 0.58), [(k, nom_oss(k)) for k, _ in all_items], "A:2.3", n)
    pe.triad(b, None, [(1, 0, "X"), (0, 1, "−Y")], 0)
    pe.text(b, 0.5, 1.02, "coupe E (Z = 1500mm), vue de dessus ; mezzanine en pointillés ; mur à gauche", transform=b.transAxes, ha="center", fontsize=7)
    entr = lambda k1, k2: f"{((M.OSSATURE[k2][1] + M.OSSATURE[k2][2]) - (M.OSSATURE[k1][1] + M.OSSATURE[k1][2])) / 2:g}mm"
    pe.note("INFO", f"Entraxes montants : MC2→MC1 {entr('MC2','MC1')} ; MC1→V1 {entr('MC1','V1')} ; V1→V3 {entr('V1','V3')} (Y 0 = nez au mur). CL2 ajourée (2× 360mm), taquets Ta17/Ta18/Ta6 ; J7/J8/J9 = zones de la joue unique J5+J6.")
    return [pe]

@chap("A:2.4", "Nez oblique de mezzanine", late=True)
def c24(n):
    pg = Page("Nez de mezzanine oblique (vue de dessus, mezzanine en haut)", "A:2.4", n, sub="Tracé du nez, solive S1 (35mm) et giron utile de M8")
    rect = (0.04, 0.13, 0.55, 0.77)
    a = pg.fig.add_axes(rect); a.set_aspect("equal", adjustable="box")
    lib.draw_dessus(pg, a)
    xs = [0, 700]; a.plot(xs, [-M.pi(x) for x in xs], color="#c0504d", lw=1.0, zorder=6)
    a.plot(xs, [-M.pi(x, 3) for x in xs], color="#c0504d", lw=0.5, ls="--", zorder=6)
    # Bande solive S1 (35 mm sous nez oblique, vers mezzanine −Y)
    a.add_patch(Polygon([(0, -M.pi(0)), (700, -M.pi(700)), (700, -M.pi(700, -35)), (0, -M.pi(0, -35))],
                        fc="#f28c28", ec="#a55a00", lw=0.55, ls="--", alpha=0.22, zorder=5.2))
    ticks(a, list(range(0, 701, 100)), list(range(-300, 261, 100)), "X (mm)", "Y (mm)", yfmt=FMT_Y)
    pg.triad(a, (560, -230), [(1, 0, "X"), (0, 1, "−Y")], 80)
    lib.cotes(pg, a, [(0, 450, -187.5)], -235, -45)
    lib.cotes(pg, a, [(-187.5, -M.pi(0, 3), 0)], -35, 1, horiz=False)
    lib.cotes(pg, a, [(-187.5, -M.pi(450, 3), 450)], 490, 1, horiz=False)
    lib.positions(a, [0, 45, 225, 405, 450], [-187.5, -round(M.pi(450, 3), 1), -3, 0], fy=FMT_Y, tol=8)
    items = [("nez oblique", (520, -M.pi(520))), ("S1", (290, -M.pi(290, -18))), ("nez + 3mm", (140, -M.pi(140, 3)))]
    for k in ("M8", "TQ1", "PL1", "PL2"):
        b = M.PIECES[k].box; items.append((k, ((b[0] + b[1]) / 2, -(b[2] + b[3]) / 2)))
    xw, yw = (-60, 700), (-300, 260); mg = lib.marge(rect, (760, 560), cols=1); lib.clip(a, xw, yw, (0, mg))
    lib.side_labels(pg, a, items, xr=xw[1] + 40, fs=5.8)
    t = pg.fig.add_axes((0.635, 0.13, 0.325, 0.77)); t.set_xlim(0, 1); t.set_ylim(0, 1); t.axis("off")
    ymg = -min(y for _, y in M.MEZZANINE["plancher_poly"]); ymd = max(y for _, y in M.MEZZANINE["plancher_poly"]) + ymg
    ang = f"{90 - math.degrees(math.atan(M.K)):.2f}".replace(".", ",")
    pg.text(t, 0, 0.97, f"Prof. mezz. (SDB→nez) : {ymg:g}mm mur G, {ymd:g}mm mur D ; {ang}°", fontsize=6.6, va="center")
    cols = ["X", "Y nez oblique", "Y de M8", "Giron utile"]; xs2 = [0, .14, .42, .68]
    t.add_patch(Rectangle((0, .86), 1, .05, fc="#222", ec="none"))
    for x, c in zip(xs2, cols): pg.text(t, x + .01, .885, c, color="white", fontsize=6.6, va="center", weight="bold")
    for i, x in enumerate((0, 45, 225, 405, 450)):
        y = .86 - .05 * (i + 1)
        if i % 2 == 0: t.add_patch(Rectangle((0, y), 1, .05, fc=lib.ALT, ec="none"))
        t.plot([0, 1], [y, y], color="#b9b9b4", lw=0.4, solid_capstyle="butt")
        for xx, v in zip(xs2, (f"{x}mm", f"{M.pi(x):.0f}mm", f"{M.pi(x, 3):.1f}mm".replace(".", ","), f"{187.5 - M.pi(x, 3):.1f}mm".replace(".", ","))):
            pg.text(t, xx + .01, y + .025, v, fontsize=6.6, va="center")
    pg.text(t, 0, 0.50, "Y de M8 = nez oblique + 3mm", fontsize=6.9, va="center")
    pg.text(t, 0, 0.45, f"Giron(X) = 187,5mm − ({str(M.K).replace('.', ',')}·X + 3mm)", fontsize=6.7, va="center")
    ent = [("nez oblique", f"Y = {str(M.K).replace('.', ',')}·X"), ("S1", "Solive nez de mezzanine (35mm, orange)"), ("nez + 3mm", "canal des platines")] + [(k, nom_oss(k)) for k, _ in items[3:]]
    lib.legend(pg, (0.635, 0.13, 0.325, 0.30), ent, "A:2.4", n, xn=0.38)
    pg.ast("A:2.4"); pg.note("NE PAS OUBLIER", "Tracer le nez oblique sur le plancher de la mezzanine (phase 3.1, C:3.2) : Y = 6mm, 30mm, 55mm, 61mm aux X = 45mm, 225mm, 405mm, 450mm. Atelier : B:4.2 et B:4.5.")
    return [pg]

# ------------------------------------------------------------------ Document C, chap. 1 : Fixation
_C1_CFG = (
    ("C:1.1", (-1100, 1100), (-250, 2960), "Fixation murale : vue EST, ossature transparente", "Tasseaux muraux, équerres d'angle EQ1–EQ4 et repérage des vis (détail C:2.1)"),
    ("C:1.2", (-920, 170), (900, 1400), "Zoom sur les tasseaux muraux FM1, FM2 et Tm6", "Cotes des tasseaux et entraxes des vis 5×80 (détail C:2.1)"),
    ("C:1.3", (-960, -690), (-80, 1220), "Zoom sur le tasseau mural FM3 et EQ1–EQ4", "4 équerres d'angle L 25×20×2 : chant sud FM3 / plat V3 (détail C:2.1)"),
)

def _c1_page(z, n):
    ref, xl, yl, title, sub = _C1_CFG[z]
    P_ = {k: M.PIECES[k].box for k in ("FM1", "FM2", "FM3", "Tm6")}
    pg = Page(title, ref, n, sub=sub)
    a = pg.ax((0.065, 0.13, 0.34, 0.73) if z == 2 else lib.PLAN)
    lib.draw_vue(pg, a, "EST", pieces={"FM1", "FM2", "FM3", "Tm6"}, ossature=True)
    if z == 0: ticks(a, list(range(-1000, 1001, 250)), list(range(0, 2960, 250)), "Y (mm)", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    else: ticks(a, list(range(-900, 1, 100)), list(range(0, 1401, 100)), "Y (mm)", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    items, ent = [], []
    # Vis représentées par leur symbole uniquement (pas de flèches vers chaque vis : détail en C:2.1)
    for ref_f, y, zz, cible, el in M.FPOINTS:
        if el == "FM3":
            idx = int(ref_f[1:]) - 9  # F10->1 .. F13->4
            eq_id = f"EQ{idx}"
            # Équerre d'angle en L 25×20×2 : aile 20mm à plat sur V3 (Y 850→870) + tranche 2mm le long du chant sud FM3 (Y 850)
            a.add_patch(Rectangle((-870, zz - 10), 20, 20, fc="#c7ccd2", ec="#222", lw=0.85, zorder=5.2))
            a.add_patch(Rectangle((-852, zz - 10), 2, 20, fc="#6f7782", ec="#222", lw=0.6, zorder=5.35))
            for dz in (-5, 5):
                a.plot(-860, zz + dz, marker="o", ms=2.1 if z == 0 else 3.2, mfc="white", mec="#111", mew=0.65, zorder=5.45)
            if xl[0] < -860 < xl[1] and yl[0] < zz < yl[1]:
                items.append((eq_id, (-860, zz)))
                if not any(k == "EQ1–EQ4" for k, _ in ent):
                    ent.append(("EQ1–EQ4", f"4 équerres L 25×20×2 + 4 vis 4×30 (chant sud {el} / plat {cible})"))
        else:
            lib.vis(a, -y, zz, "5×80", ms=4.2 if z == 0 else 6.4)
    for k in P_:
        h0, h1, z0, z1 = lib.box_rect("EST", M.PIECES[k].box); h0, h1, z0, z1 = max(h0, xl[0]), min(h1, xl[1]), max(z0, yl[0]), min(z1, yl[1])
        if h0 < h1 and z0 < z1: items.append((k, ((h0 + h1) / 2, (z0 + z1) / 2))); ent.append((k, M.PIECES[k].desc))
    for ok in (("V1", "V3", "TR2", "TR3") if z == 0 else ("V1", "TR2", "TR3") if z == 1 else ()):
        _, y0, y1, z0, z1, *_ = M.OSSATURE[ok]
        h = max(xl[0] + 15, min(xl[1] - 15, -(y0 + y1) / 2))
        v = z0 + (z1 - z0) * (0.72 if ok.startswith("V") else 0.5)
        if xl[0] < h < xl[1] and yl[0] < v < yl[1]:
            items.append((ok, (h, v))); ent.append((ok, M.OSSATURE[ok][0]))
    if z == 0:
        lib.cotes(pg, a, [(-P_[k][3], -P_[k][2], P_[k][5]) for k in ("FM1", "FM2")], 750, -110)
        lib.cotes(pg, a, [(0, P_["FM3"][5], -P_["FM3"][3])], -960, -90, horiz=False)
        lib.positions(a, [-860, -805, -400, 0], [0, P_["FM3"][5], 1329], fx=lambda v: f"{-v:g}")
        for fk, (fy0, fy1, fz0, fz1) in M.FENETRES.items():
            cx_f = -(max(fy0, xl[0]) + min(fy1, xl[1])) / 2
            pg.text(a, cx_f, (fz0 + fz1) / 2, fk, fontsize=5.4, color="#1a5e75", weight="bold", ha="center", va="center", zorder=6)
        s1z0, s1z1 = M.MEZZANINE["S1_z"]
        pg.text(a, -175, (s1z0 + s1z1) / 2, "S1 (mezz.)", fontsize=4.6, color="#333", weight="bold", ha="center", va="center",
                bbox=dict(fc="#f0f0f0", ec="none", alpha=0.86, pad=0.45), zorder=6)
        pg.text(a, -630, 18, "sol (Z 0)", fontsize=4.4, color="#444", ha="center", va="bottom", zorder=6)
    elif z == 1:
        pg.text(a, -417, 1380, "V1", fontsize=4.9, color="#7a3e00", weight="bold", ha="center", va="bottom", zorder=6)
        pg.text(a, -855, 1380, "V3", fontsize=4.9, color="#7a3e00", weight="bold", ha="center", va="bottom", zorder=6)
        f_ = [p for p in M.FPOINTS if p[4] != "FM3"]
        lib.cotes(pg, a, [(-P_[k][3], -P_[k][2], P_[k][5]) for k in ("FM1", "FM2")], 1200, 70)
        lib.cotes(pg, a, [(-P_["Tm6"][3], -P_["Tm6"][2], P_["Tm6"][5])], 1365, 50)
        lib.cotes(pg, a, [(P_["FM2"][4], P_["FM2"][5], 0)], 30, 40, horiz=False)
        lib.cotes(pg, a, [(P_["FM1"][4], P_["FM1"][5], -P_["FM1"][3])], -905, -40, horiz=False)
        lib.cotes(pg, a, [(P_["Tm6"][4], P_["Tm6"][5], -P_["Tm6"][3])], -590, -40, horiz=False)
        lib.chaine(pg, a, [(-y, zz) for _, y, zz, _, el in f_ if el != "Tm6"], 945, cote=-1)
        lib.chaine(pg, a, [(zz, -y) for _, y, zz, _, el in f_ if el == "Tm6" or y in (60, 500)], 80, horiz=False)
        lib.positions(a, [-800, -P_["Tm6"][3], -400, 0], [P_[k][i] for k in ("FM1", "FM2", "Tm6") for i in (4, 5)], fx=lambda v: f"{-v:g}", tol=18, tolx=24)
        # Cotes vis–bord explicites (P8) sur le zoom FM1 / FM2 / Tm6
        _c_vb = "#b01818"
        a.annotate("18 bas\n(Z 1015→1033)", xy=(-790, 1024), xytext=(-855, 955), fontsize=4.3, color=_c_vb, weight="bold", ha="center",
                   arrowprops=dict(arrowstyle="->", lw=0.55, color=_c_vb, shrinkA=1, shrinkB=0), bbox=dict(fc="white", ec=_c_vb, lw=0.35, pad=0.6), zorder=9)
        a.annotate("18/18 TR2\n(Z 1033)", xy=(-500, 1033), xytext=(-520, 1145), fontsize=4.3, color=_c_vb, weight="bold", ha="center",
                   arrowprops=dict(arrowstyle="->", lw=0.55, color=_c_vb, shrinkA=1, shrinkB=0), bbox=dict(fc="white", ec=_c_vb, lw=0.35, pad=0.6), zorder=9)
        a.annotate("10 bout", xy=(-795, 1033), xytext=(-835, 1075), fontsize=4.2, color=_c_vb, ha="right",
                   arrowprops=dict(arrowstyle="->", lw=0.5, color=_c_vb, shrinkA=1, shrinkB=0), bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.88), zorder=9)
        a.annotate("17 bout", xy=(-408, 1033), xytext=(-408, 1148), fontsize=4.2, color=_c_vb, ha="center",
                   arrowprops=dict(arrowstyle="->", lw=0.5, color=_c_vb, shrinkA=1, shrinkB=0), bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.88), zorder=9)
        a.annotate("22 bas / 60–40 bouts", xy=(-260, 997), xytext=(-200, 932), fontsize=4.2, color=_c_vb, ha="center",
                   arrowprops=dict(arrowstyle="->", lw=0.5, color=_c_vb, shrinkA=1, shrinkB=0), bbox=dict(fc="white", ec=_c_vb, lw=0.3, pad=0.5), zorder=9)
        a.annotate("17,5 bord / 11 haut", xy=(-417, 1318), xytext=(-280, 1358), fontsize=4.2, color=_c_vb, ha="left",
                   arrowprops=dict(arrowstyle="->", lw=0.5, color=_c_vb, shrinkA=1, shrinkB=0), bbox=dict(fc="white", ec=_c_vb, lw=0.3, pad=0.5), zorder=9)
    else:
        f3 = [p for p in M.FPOINTS if p[4] == "FM3"]
        lib.cotes(pg, a, [(0, P_["FM3"][5], -P_["FM3"][3])], -925, -35, horiz=False)
        lib.cotes(pg, a, [(-P_["FM3"][3], -P_["FM3"][2], 0)], -40, -40)
        lib.chaine(pg, a, [(zz, -y) for _, y, zz, *_ in f3], -740, horiz=False)
        lib.positions(a, [-870, -850, -805], [0] + [p[2] for p in f3] + [P_["FM3"][5]], fx=lambda v: f"{-v:g}")
        pg.text(a, -856, 1130, "V3 (Y 838–873)", fontsize=5.3, color="#a55a00", ha="center", va="bottom", weight="bold")
        # Repère discret des 3 paumelles de surface de PP (Z 180, 565, 950) pour confirmer le dégagement des équerres
        for zp in (180, 565, 950):
            a.plot([-805, -792], [zp, zp], color="#1f4fd8", lw=1.0, zorder=5.0)
            a.plot(-792, zp, marker="s", ms=2.6, mfc="#dfe8ff", mec="#1f4fd8", mew=0.7, zorder=5.1)
            pg.text(a, -788, zp, f"paum. Z {zp}" if zp == 565 else f"Z {zp}", fontsize=3.8, color="#1f4fd8", va="center", ha="left")
        # Cote vis–bord explicite EQ1–EQ4
        a.annotate("10 bord V3\n13 chant X 0", xy=(-860, 670), xytext=(-925, 765), fontsize=4.1, color="#b01818", weight="bold", ha="center",
                   arrowprops=dict(arrowstyle="->", lw=0.5, color="#b01818", shrinkA=1, shrinkB=0), bbox=dict(fc="white", ec="#b01818", lw=0.35, pad=0.5), zorder=9)
    mg = lib.marge(lib.PLAN, (xl[1] - xl[0], yl[1] - yl[0])); lib.clip(a, xl, yl, (mg, mg))
    lib.side_labels(pg, a, items, xl=xl[0] - 45, xr=xl[1] + 45, mid=-550 if z == 0 else (xl[0] + xl[1]) / 2)
    if z == 2:
        # Coupe de dessus (X–Y) au niveau d'une équerre : montre le décroché de 27mm entre V3 et FM3
        a2 = pg.fig.add_axes((0.445, 0.34, 0.255, 0.38))
        a2.set_aspect("equal", adjustable="box")
        a2.set_xlim(-106, 78); a2.set_ylim(-902, -780)
        a2.set_xticks([]); a2.set_yticks([])
        for sp in a2.spines.values(): sp.set_color("#bbb"); sp.set_linewidth(0.7)
        a2.set_title("Coupe de dessus (X–Y) à Z 220/445/670/890", fontsize=6.4, weight="bold", pad=6)
        # V3 derrière le pare-vapeur (X -80..0, Y 838..873)
        a2.add_patch(Rectangle((-80, -873), 80, 35, fc="#f6cfa4", ec="#a55a00", lw=0.85, zorder=2))
        pg.text(a2, -42, -855.5, "V3\n(80×35)", fontsize=5.2, color="#7a3e00", ha="center", va="center", weight="bold", zorder=4)
        # Pare-vapeur + bande Tescon (X = 0)
        a2.plot([0, 0], [-892, -792], color="#2a2a2a", lw=1.4, zorder=3)
        pg.text(a2, -3, -793, "pare-vapeur\n+ bande Tescon", fontsize=4.2, color="#444", ha="right", va="top")
        # FM3 devant le mur (X 0..27, Y 805..850)
        a2.add_patch(Rectangle((0, -850), 27, 45, fc="#3a3a3a", ec="#111", lw=0.85, zorder=3.2))
        pg.text(a2, 13.5, -814, "FM3\n27×45", fontsize=4.7, color="white", ha="center", va="center", weight="bold",
                bbox=dict(fc="#3a3a3a", ec="none", pad=0.3), zorder=4.5)
        # Porte PP (X 30..58 coupée, Y 835..850) -> jeu 3mm
        a2.add_patch(Rectangle((30, -850), 28, 15, fc="#eef1f5", ec="#1f4fd8", lw=0.8, ls="--", zorder=2.8))
        pg.text(a2, 44, -842.5, "PP", fontsize=4.7, color="#1f4fd8", ha="center", va="center", weight="bold", zorder=4)
        a2.annotate("jeu 3", xy=(28.5, -834.5), xytext=(44, -821),
                    fontsize=4.2, color="#1f4fd8", ha="center", va="bottom",
                    arrowprops=dict(arrowstyle="-", lw=0.55, color="#1f4fd8", shrinkA=0, shrinkB=0))
        # Équerre d'angle L 25×20×2 (aile 25 sur chant sud FM3 Y=850, aile 20 sur plat V3 X=0 Y=850..870)
        a2.add_patch(Rectangle((0, -852), 25, 2, fc="#b9c0c8", ec="#111", lw=0.75, zorder=5))
        a2.add_patch(Rectangle((0, -870), 2, 20, fc="#b9c0c8", ec="#111", lw=0.75, zorder=5))
        # Vis 4×30 (2 dans chant FM3, 2 dans plat V3)
        a2.plot([13, 13], [-852, -824], color="#8c5a2b", lw=1.4, zorder=5.4)
        a2.plot([9, 17], [-852.8, -852.8], color="#8c5a2b", lw=1.6, zorder=5.5)
        a2.plot([2, -26], [-860, -860], color="#8c5a2b", lw=1.4, zorder=5.4)
        a2.plot([2.8, 2.8], [-856, -864], color="#8c5a2b", lw=1.6, zorder=5.5)
        # Cotes clés
        def _dim_h(x0, x1, y_, lbl, col="#333"):
            a2.annotate("", xy=(x0, y_), xytext=(x1, y_), arrowprops=dict(arrowstyle="<->", lw=0.6, color=col, shrinkA=0, shrinkB=0))
            a2.text((x0 + x1) / 2, y_ + 2.2, lbl, fontsize=4.4, ha="center", va="bottom", color=col)
        def _dim_v(y0, y1, x_, lbl, ha="left", col="#333"):
            a2.annotate("", xy=(x_, y0), xytext=(x_, y1), arrowprops=dict(arrowstyle="<->", lw=0.6, color=col, shrinkA=0, shrinkB=0))
            a2.text(x_ + (2.4 if ha == "left" else -2.4), (y0 + y1) / 2, lbl, fontsize=4.4, ha=ha, va="center", color=col)
        _dim_h(0, 27, -798, "27")
        _dim_h(0, 25, -882, "aile 25", "#222")
        _dim_v(-850, -805, 64, "45", "left")
        _dim_v(-870, -850, 34, "aile 20", "left", "#222")
        _dim_v(-873, -850, -88, "23", "right", "#a55a00")
        a2.text(12, -894, "Fen-S à Y 873 →", fontsize=4.3, color="#555", ha="left", va="center")
        a2.text(14, -858, "4×30", fontsize=4.0, color="#8c5a2b", ha="left", va="top")
        pg.triad(a2, (-88, -800), [(1, 0, "X"), (0, -1, "Y")], 10)
    lib.legend(pg, (0.725, 0.255, 0.265, 0.635), ent, ref, n, note="orange : ossature ; gris : EQ1–EQ4", xn=0.19)
    vis_lignes = [
        [("5×80", "11 vis ici (FM1: 5, FM2: 4, Tm6: 2) + 2 sur L7 (MC1, V21) — C:2.1"),
         ("4×30", "16 vis : 4 par équerre L EQ1–EQ4 (F10–F13) — C:2.1")],
        [("5×80", "11 vis ici (FM1: 5, FM2: 4, Tm6: 2) — détail C:2.1")],
        [("4×30", "16 vis : 4 par équerre L EQ1–EQ4 (2 FM3 + 2 V3) — C:2.1"),
         ("5×80", "2 vis visibles ici (FM1) / 11 au total — C:2.1")],
    ][z]
    lib.legende_vis(pg, (0.725, 0.13, 0.265, 0.105), vis_lignes)
    pg.triad(a, (xl[1] - (xl[1] - xl[0]) * .06, yl[0] + (yl[1] - yl[0]) * .75), [(-1, 0, "Y"), (0, 1, "Z")], (yl[1] - yl[0]) * .06)
    if z == 0:
        pg.ast("C:1.1")
        pg.note("INFO", "Emplacement détaillé de chaque vis (F1 à F15, L7) dans le tableau C:2.1 ; zooms en C:1.2 et C:1.3.")
    elif z == 1:
        pg.note("INFO", "Positions exactes des 11 vis 5×80 (F1–F9, F14–F15) dans C:2.1. Distances vis–bord : FM1 (27×95 recoupé H 89, P8) Y 17/10mm, Z 18mm bas/TR2 (Z 1033 centré) ;\nFM2 Y 60/40mm, Z 22mm bas (TR3 : 20/18mm) ; Tm6 Y 17,5mm bord / Z 11mm haut.")
    elif z == 2:
        pg.note("INFO", "EQ1–EQ4 (F10–F13) : 4 équerres L 25×20×2 (chant sud FM3 Y 850 / plat V3 Y 850–870, patch étanche), décalées paumelles PP (Z 220/445/670/890).\nDistances vis–bord : aile 25 à 13mm du chant X 0 sur FM3, aile 20 à 10mm du bord Y 850 sur V3, entraxe verticales 225mm (haut Z 890 à 214mm de la fin FM3).")
    return [pg]

@chap("C:1.1", "Fixation murale : vue EST d'ensemble", late=True)
def c_11(n): return _c1_page(0, n)
@chap("C:1.2", "Zoom tasseaux FM1, FM2 et Tm6", late=True)
def c_12(n): return _c1_page(1, n)
@chap("C:1.3", "Zoom tasseau FM3 et équerres EQ1–EQ4", late=True)
def c_13(n): return _c1_page(2, n)

@chap("C:1.4", "Fixation au sol et sous M8 (vue de dessus)", late=True)
def c_14(n):
    xw, yw = (-330, 1500), (-1000, 1000)
    pg, a = dessus_page("C:1.4", "Fixation au sol et sous M8 : vue de dessus (positions des vis)", n, "Vis de sol, TQ1, M5, PTa, cadre cuisine (L7, AP1–AP4, Tv5)", xl=xw, yl=yw, evier=True)
    ticks(a, list(range(0, 1500, 250)), list(range(-1000, 1001, 250)), "X (mm)", "Y (mm)", yfmt=FMT_Y)
    a.add_patch(Rectangle((-45, -960), 45, 1920, fc="#d9d9d9", ec="#777", lw=0.4, hatch="//", zorder=1))
    for mk in ("MC1", "MC2"):
        _, my0, my1, *_ = M.OSSATURE[mk]
        a.add_patch(Rectangle((-45, -my1), 45, my1 - my0, fc=lib.ORANGE, ec="#a55a00", lw=0.5, alpha=0.7, zorder=2))
        pg.text(a, -72, -(my0 + my1) / 2, mk, fontsize=5.8, color="#a55a00", ha="right", va="center", weight="bold")
    pg.text(a, -22, 420, "mur", fontsize=6.5, rotation=90, ha="center", va="center")
    tq = [(x, -M.pi(x, M.TQ1_VIS_Y_OFF)) for x in M.TQ1_VIS_X]
    for t, pts in (("5×70", [(x, -y) for x, y in M.SOLVIS]), ("4×20", tq), ("4×40", [(x, -y) for x, y in M.M5_VIS]), ("4×50", [(x, -y) for x, y in M.W_VIS])):
        for x, y in pts: lib.vis(a, x, y, t, ms=5.4)
    # Tasseaux de pied Tp1a–Tp7b (18×18 cachés) et leurs vis verticales (4×40 sur L1/L2 nues / 4×50 à travers PS)
    tp_keys = [k for k in M.PIECES if k.startswith("Tp")]
    tp_lbl = {
        "Tp1a": (0, 24, "center", "bottom"), "Tp1b": (0, 22, "center", "bottom"),
        "Tp2a": (6, 24, "left", "bottom"),   "Tp2b": (6, 22, "left", "bottom"),
        "Tp3a": (0, 24, "center", "bottom"), "Tp3b": (0, 22, "center", "bottom"),
        "Tp4a": (0, -32, "center", "top"),   "Tp4b": (0, 26, "center", "bottom"),
        "Tp5a": (-20, 0, "right", "center"), "Tp5b": (-20, 0, "right", "center"),
        "Tp6a": (0, 24, "center", "bottom"), "Tp6b": (0, 24, "center", "bottom"),
        "Tp7a": (-6, 24, "right", "bottom"), "Tp7b": (-6, 22, "right", "bottom"),
    }
    for tk in tp_keys:
        bx0, bx1, by0, by1, *_ = M.PIECES[tk].box
        a.add_patch(Rectangle((bx0, -by1), bx1 - bx0, by1 - by0, fc="#fff3cd", ec="#a55a00", lw=0.7, ls="-", zorder=4))
        ox, oy, ha, va = tp_lbl.get(tk, (0, 24, "center", "bottom"))
        a.text((bx0 + bx1) / 2 + ox, -(by0 + by1) / 2 + oy, tk, fontsize=4.1, color="#8a4b00", ha=ha, va=va, weight="bold",
               bbox=dict(boxstyle="square,pad=0.08", fc="#fbf8ec", ec="none", alpha=0.88), zorder=8)
    for x, y, vt in M.SOL_TASSEAUX_VIS:
        lib.vis(a, x, -y, vt, ms=4.2)
    B = {k: M.PIECES[k].box for k in ("L1", "L2", "L3", "L4", "L5", "LM", "FM1", "TQ1", "L7", "AP2")}
    lib.chaine(pg, a, [(x, -y) for x, y in M.SOLVIS if y in (816.2, 827.5)], -895, cote=-1)
    lib.chaine(pg, a, [(x, -y) for x, y in M.SOLVIS if y in (272.5, 333.8)], -395, cote=-1)
    lib.chaine(pg, a, tq, 20, cote=1)
    lib.chaine(pg, a, [(x, -y) for x, y in M.W_VIS], -105, cote=1)
    lib.chaine(pg, a, [(-y, x) for x, y in M.SOLVIS if x == 49.5], -110, horiz=False, cote=-1)
    lib.chaine(pg, a, [(-y, x) for x, y in M.M5_VIS], -250, horiz=False, cote=-1)
    lib.chaine(pg, a, [(-y, x) for x, y in M.SOLVIS if x == 427.5], 1320, horiz=False, cote=1)
    lib.cotes(pg, a, [(B[k][0], B[k][1], -B[k][3]) for k in ("L3", "L2")], -755, 50)
    lib.cotes(pg, a, [(B[k][0], B[k][1], -B[k][3]) for k in ("L4", "L1")], -605, -45)
    lib.cotes(pg, a, [(B["TQ1"][0], B["TQ1"][1], -60)], -115, 40)
    lib.cotes(pg, a, [(-B["L5"][3], -B["L5"][2], B["L5"][0])], 340, -80, horiz=False)
    lib.cotes(pg, a, [(-B[k][3], -B[k][2], B[k][1]) for k in ("L1", "L2")], 1270, 45, horiz=False)
    lib.positions(a, [0, 27, 45, 72, 405, 450, 600, B["L1"][1]], [-v for v in (-950, -195, B["L7"][3], 250, 300, 400, 850)], fy=FMT_Y, tol=38, tolx=34)
    pg.triad(a, (1300, 820), [(1, 0, "X"), (0, 1, "−Y")], 120)
    items, ent = [], []
    for k in [k for k, p in M.PIECES.items() if p.grp in ("L", "LM", "TQ", "PL")] + ["PT", "PTa", "L7", "AP1", "AP2", "AP3", "AP4", "Tv5"]:
        x0, x1, y0, y1, *_ = M.PIECES[k].box; p = lib.visible("DESSUS", k)
        if p is None: cachee(a, k); p = ((x0 + x1) / 2, -(y0 + y1) / 2)
        items.append((k, p)); ent.append((k, M.PIECES[k].desc))
    ent.append(("Tp1–Tp7", "14 tasseaux pied 18×18 cachés (détail p.2)"))
    E = M.EVIER; ev_pt = ((E["decoupe"][0] + E["decoupe"][1]) / 2, -(E["decoupe"][2] + E["decoupe"][3]) / 2)
    ent.append(("EVIER", "Évier 757 × 450mm (bac + robinet)"))
    mg = lib.marge(lib.PLAN, (1830, 2000)); lib.clip(a, xw, yw, (0, mg))
    a.set_position([0.045, 0.165, 0.66, 0.715])
    if not lib.inline_label(pg, a, "EVIER", *ev_pt, fs=5.8, fc=lib.PALE, pad=0.6):
        items.append(("EVIER", ev_pt))
    rb_ev = E["robinet"]
    pg.text(a, rb_ev["x"] + 28, -rb_ev["y"], "Ø35 rob.", fontsize=4.0, color="#1f4fd8", weight="bold", ha="left", va="center",
            bbox=dict(fc="white", ec="none", alpha=0.88, pad=0.25), zorder=8)
    lib.side_labels(pg, a, items, xr=xw[1] + 45)
    lib.legend(pg, (0.725, 0.285, 0.265, 0.605), ent, "C:1.4", n, note="tirets : cachée ; jaune : Tp1–Tp7 ; orange : MC1/MC2")
    nb = len(M.SOLVIS)
    lib.legende_vis(pg, (0.725, 0.125, 0.265, 0.145), [("5×70", f"{nb} vis : LM, L1–L5 → sol (+MS, P9)"),
                                                       ("4×20", f"{len(tq)} vis : TQ1 → M8 (prise 17mm)"),
                                                       ("4×40", f"{len(M.M5_VIS)} M5→FM1 + 12 Tp1–4,7→L1/L2"),
                                                       ("4×50", f"{len(M.W_VIS)} PTa→M4 + 8 Tp5–6 (PS/L4-5)")])
    pg.ast("C:1.4"); pg.note("INFO", "Sol : L1/L2 décalées 11,3 mm derrière J14n/J12s qui filent au sol Z 0 ; 5×70 L1 X 580 dégagé de Tp4a ; détail vis décalées : C:1.4 p.2.\nTp1a–Tp3b et Tp7a/b posés par le haut ouvert de C1/C2 AVANT M1/M2 (7.2). TQ1 soudée PL1/PL2 (B:4.5).")
    # Page 2 : tableau détaillé des coordonnées, vis décalées et consignes de pose
    rows_tp = []
    for tid, appui, axe, vs, hs, rmk in M.SOL_TASSEAUX_DETAIL:
        x0, x1, y0, y1, z0, z1 = M.PIECES[tid].box
        bbox_s = f"X {x0:g}–{x1:g} / Y {y0:g}–{y1:g}".replace(".", ",")
        v_s = " · ".join(f"({x:g}, {y:g}) {vt}".replace(".", ",") for x, y, vt in vs)
        h_s = " · ".join(f"({x:g}, {y:g}) {ht}".replace(".", ",") for x, y, ht in hs)
        rows_tp.append([tid, appui, bbox_s, v_s, h_s, rmk])
    pg2 = lib.table_pages(
        "C:1.4",
        "Tasseaux de pied Tp1a–Tp7b : coordonnées X/Y, vis décalées et pose",
        n + 1,
        ["Réf.", "Paroi / appui", "Emprise (mm)", "Vis vert. (X, Y)", "Vis horiz. décalée (X, Y)", "Pose / remarque"],
        rows_tp,
        [.07, .15, .17, .19, .20, .22],
        fs=5.65,
        sub="Section sapin 18×18 mm · décalage longitudinal ≥ 12 mm entre vis horizontales et verticales · contrôle tools/check.py",
        note=("ATTENTION", "Décalage horiz./vert. ≥ 12 mm (18×18). Vis vert. à 9 mm de la paroi : embout long/coudé ; tester 1 tasseau à blanc.\n5×70 L1 X 580 dégagé de Tp4a (X 480–560). Tp1a–Tp3b et Tp7a/b posés par le haut ouvert de C1/C2 AVANT M1/M2 (7.2)."),
    )
    return [pg] + pg2

