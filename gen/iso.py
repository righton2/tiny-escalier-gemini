"""Perspectives axonométriques (SE / NE) : projection, tri de profondeur par relation d'ordre des boîtes, faces ombrées.
Aucune cote ici : tout vient de model/model.py."""
import math
from matplotlib.patches import Polygon
import lib
from lib import M

PHI = math.radians(24)
S2 = math.sqrt(2) / 2
CAM = {  # r = vecteur écran-droite (x,y), d = vers l'observateur ; faces visibles : +x, (+y | -y), +z
 "SE": dict(r=(S2, -S2), d=(S2, S2), fy=+1, shade=(1.0, 0.92, 0.80)),
 "NE": dict(r=(-S2, -S2), d=(S2, -S2), fy=-1, shade=(1.0, 0.92, 0.80)),
}
WOOD = {"CP bouleau 21": "#e9d1a3", "CP peuplier 15": "#dfc596", "CP 12": "#dfc596", "CP 10": "#dfc596", "CP marine 5": "#dfc596",
        "Sapin": "#cfa968", "Acier": "#7d838a", "CP Twin": "#8d9096", "—": "#f4f4f4"}

def proj(cam, x, y, z):
    c = CAM[cam]; sx = c["r"][0] * x + c["r"][1] * y; dd = c["d"][0] * x + c["d"][1] * y
    return sx, z * math.cos(PHI) - dd * math.sin(PHI)

def piece_poly(k):
    """polygone (x,y) de la pièce : forme réelle pour les pièces obliques/entaillées, rectangle sinon"""
    if k in ("E3", "E4"):
        return lib.e_poly(k)
    x0, x1, y0, y1, z0, z1 = M.PIECES[k].box
    if k in M.OBLIQUES:
        o = M.OBLIQUES[k]; lo = o[1]
        if o[0] == "const": return [(x0, M.pi(x0, lo)), (x1, M.pi(x1, lo)), (x1, y1), (x0, y1)]
        return [(x0, M.pi(x0, lo)), (x1, M.pi(x1, lo)), (x1, M.pi(x1, o[2])), (x0, M.pi(x0, o[2]))]
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

def mat_color(mat):
    for k, v in WOOD.items():
        if mat.startswith(k): return v
    return "#cccccc"

def shade(hexc, f):
    h = hexc.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % tuple(min(255, int(c * f)) for c in (r, g, b))

def solid(a, cam, poly, z0, z1, color, ec="#333", lw=0.25, z=2, alpha=1.0, hatch=None):
    """extrusion d'un polygone (x,y) entre z0 et z1 : dessus + parois tournées vers l'observateur"""
    c = CAM[cam]; sh = c["shade"]; n = len(poly)
    area = sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n))
    sgn = 1 if area > 0 else -1
    for i in range(n):
        (xa, ya), (xb, yb) = poly[i], poly[(i + 1) % n]
        nx, ny = sgn * (yb - ya), -sgn * (xb - xa)           # normale sortante
        if nx * c["d"][0] + ny * c["d"][1] <= 1e-9: continue
        f = sh[1] if abs(nx) >= abs(ny) else sh[2]
        pts = [proj(cam, xa, ya, z0), proj(cam, xb, yb, z0), proj(cam, xb, yb, z1), proj(cam, xa, ya, z1)]
        a.add_patch(Polygon(pts, fc=shade(color, f), ec=ec, lw=lw, zorder=z, alpha=alpha))
    a.add_patch(Polygon([proj(cam, x, y, z1) for x, y in poly], fc=shade(color, sh[0]), ec=ec, lw=lw, zorder=z, alpha=alpha, hatch=hatch))

def order(cam, keys):
    """tri topologique far -> near ; A devant B si A est séparée de B du côté de l'observateur"""
    c = CAM[cam]; B = {k: M.PIECES[k].box for k in keys}
    def front(a, b):
        return a[0] >= b[1] or (a[2] >= b[3] if c["fy"] > 0 else a[3] <= b[2]) or a[4] >= b[5]
    def ivals(b):
        """projection d'une boîte sur les 3 normales d'arêtes de son hexagone écran"""
        pts = [proj(cam, x, y, z) for x in b[0:2] for y in b[2:4] for z in b[4:6]]
        e = [(1.0, 0.0)] + [(-v[1], v[0]) for v in (proj(cam, 1, 0, 0), proj(cam, 0, 1, 0))]
        return [(min(a * x + b_ * y for x, y in pts), max(a * x + b_ * y for x, y in pts)) for a, b_ in e]
    I = {k: ivals(B[k]) for k in keys}
    def recouvre(j, k):                                  # les deux silhouettes se superposent à l'écran
        return all(min(u1, v1) - max(u0, v0) > 0.5 for (u0, u1), (v0, v1) in zip(I[j], I[k]))
    behind = {k: [j for j in keys if j != k and recouvre(j, k) and front(B[k], B[j]) and not front(B[j], B[k])] for k in keys}
    out, seen = [], set()
    def visit(k):
        if k in seen: return
        seen.add(k)
        for j in behind[k]: visit(j)
        out.append(k)
    for k in sorted(keys, key=lambda k: (B[k][4], B[k][0] * c["d"][0] + B[k][2] * c["d"][1])): visit(k)
    return out

def bounds(cam, keys):
    pts = [proj(cam, x, y, z) for k in keys for x in M.PIECES[k].box[0:2] for y in M.PIECES[k].box[2:4] for z in M.PIECES[k].box[4:6]]
    return pts

def draw_evier_iso(a, cam, color_mode="gris", z=3.95, alpha=0.92):
    """Dessine l'évier (rebord, bac sous plan et robinet) en perspective."""
    E = M.EVIER; R = E["robinet"]
    kx0, kx1, ky0, ky1 = E["contour"]; cx0, cx1, cy0, cy1 = E["decoupe"]
    bz0, bz1 = E["bac_z"]; bp = color_mode == "blueprint"
    rim_fc = "#ffffff" if bp else "#eef6f9"; rim_ec = "#333333" if bp else "#246680"
    bac_fc = "#e2e2e2" if bp else "#c8e4ef"
    # bac sous le plan (visible en transparence/liseré)
    solid(a, cam, [(cx0, cy0), (cx1, cy0), (cx1, cy1), (cx0, cy1)], bz0, bz1, bac_fc, ec=rim_ec, lw=0.35, z=1.9, alpha=0.55)
    # rebord posé sur le plan
    solid(a, cam, [(kx0, ky0), (kx1, ky0), (kx1, ky1), (kx0, ky1)], 900, 912, rim_fc, ec=rim_ec, lw=0.45, z=z, alpha=alpha)
    # découpe bac
    a.add_patch(Polygon([proj(cam, x, y, 912.5) for x, y in ((cx0, cy0), (cx1, cy0), (cx1, cy1), (cx0, cy1))],
                        fc=bac_fc, ec=rim_ec, lw=0.45, zorder=z + 0.05, alpha=alpha))
    # robinet (colonne verticale simple)
    rx, ry = R["x"], R["y"]; r_ = 11
    solid(a, cam, [(rx - r_, ry - r_), (rx + r_, ry - r_), (rx + r_, ry + r_), (rx - r_, ry + r_)], 912, 900 + R["hauteur"], rim_fc, ec=rim_ec, lw=0.4, z=z + 0.1, alpha=alpha)

def _joue_yz_contour():
    bx = [M.PIECES[j].box for j in ("J5", "J6", "J7", "J8", "J9")]
    Z = sorted({b[i] for b in bx for i in (4, 5)})
    haut, bas = [], []
    for za, zb in zip(Z, Z[1:]):
        act = [b for b in bx if b[4] <= za and b[5] >= zb]
        lo, hi = min(b[2] for b in act), max(b[3] for b in act)
        bas += [(hi, za), (hi, zb)]; haut += [(lo, za), (lo, zb)]
    return bas + haut[::-1]

def _subtract_intervals(base, holes):
    """Retourne les sous-intervalles de base=(a, b) non couverts par les intervalles de holes."""
    segs = [base]
    for ha, hb in holes:
        nxt = []
        for sa, sb in segs:
            if hb <= sa + 1e-6 or ha >= sb - 1e-6:
                nxt.append((sa, sb))
            else:
                if ha > sa + 1e-6: nxt.append((sa, ha))
                if hb < sb - 1e-6: nxt.append((hb, sb))
        segs = nxt
    return [(a, b) for a, b in segs if b - a > 0.5]

def _joue_virtual_boxes(keys, merge_j=True):
    """Découpe visuellement J6 (pleine, sans N5), J7, M5 (entaille J6), CL2 (2 fenêtres 360mm) et E3/E4 pour supprimer tout cycle ou chevauchement 3D."""
    out = {}
    z_m5_0, z_m5_1 = M.PIECES["M5"].box[4], M.PIECES["M5"].box[5]
    j6x0, j6y1 = M.PIECES["J6"].box[0], M.PIECES["J6"].box[3]             # 435, 562.5
    for k in keys:
        b = M.PIECES[k].box
        if merge_j and k == "J6" and b[4] < z_m5_0 and b[5] > z_m5_1:
            out["J6#b"] = (k, (b[0], b[1], b[2], b[3], b[4], z_m5_0))
            out["J6#m"] = (k, (b[0], b[1], b[2], b[3], z_m5_0, z_m5_1))
            out["J6#h"] = (k, (b[0], b[1], b[2], b[3], z_m5_1, b[5]))
        elif merge_j and k == "J7" and b[4] < z_m5_0 and b[5] > z_m5_1:
            out["J7#b"] = (k, (b[0], b[1], b[2], b[3], b[4], z_m5_0))
            out["J7#m"] = (k, (b[0], b[1], b[2], b[3], z_m5_0, z_m5_1))
            out["J7#h"] = (k, (b[0], b[1], b[2], b[3], z_m5_1, b[5]))
        elif merge_j and k == "M5":
            out["M5#n"] = (k, (b[0], j6x0, b[2], j6y1, b[4], b[5]))
            out["M5#s"] = (k, (b[0], b[1], j6y1, b[3], b[4], b[5]))
        elif k == "CL2":
            out["CL2#b"] = (k, (b[0], b[1], b[2], b[3], b[4], 1110))
            out["CL2#lw"] = (k, (0, 45, b[2], b[3], 1110, 1524))
            out["CL2#le"] = (k, (405, 435, b[2], b[3], 1110, 1524))
            out["CL2#mid"] = (k, (45, 405, b[2], b[3], 1314, 1332))
            out["CL2#top"] = (k, (b[0], b[1], b[2], b[3], 1524, b[5]))
        elif k == "E3":
            out["E3#n"] = (k, (b[0], b[1], b[2], 250, b[4], b[5]))
            out["E3#m"] = (k, (45, 405, 250, 265, b[4], b[5]))
            out["E3#s"] = (k, (b[0], b[1], 265, b[3], b[4], b[5]))
        elif k == "E4":
            out["E4#n"] = (k, (b[0], b[1], b[2], 250, b[4], b[5]))
            out["E4#s"] = (k, (45, 405, 250, b[3], b[4], b[5]))
        else:
            out[k] = (k, b)
    return out

def _order_boxes(cam, B):
    """Tri topologique far -> near sur un dict {id: box}, avec gestion exacte de TQ1 ↔ PL1/PL2 et de l'évier."""
    c = CAM[cam]; ids = list(B.keys())
    def front(a, b):
        return a[0] >= b[1] - 1e-6 or (a[2] >= b[3] - 1e-6 if c["fy"] > 0 else a[3] <= b[2] + 1e-6) or a[4] >= b[5] - 1e-6
    def ivals(b):
        pts = [proj(cam, x, y, z) for x in b[0:2] for y in b[2:4] for z in b[4:6]]
        e = [(1.0, 0.0)] + [(-v[1], v[0]) for v in (proj(cam, 1, 0, 0), proj(cam, 0, 1, 0))]
        return [(min(a * x + b_ * y for x, y in pts), max(a * x + b_ * y for x, y in pts)) for a, b_ in e]
    I = {k: ivals(B[k]) for k in ids}
    def recouvre(j, k):
        return all(min(u1, v1) - max(u0, v0) > 0.5 for (u0, u1), (v0, v1) in zip(I[j], I[k]))
    behind = {}
    for k in ids:
        lst = [j for j in ids if j != k and recouvre(j, k) and front(B[k], B[j]) and not front(B[j], B[k])]
        # PL1/PL2 sont soudées sur la face NORD de TQ1 :
        # en SE, TQ1 est devant PL1/PL2 ; en NE, PL1/PL2 sont devant TQ1.
        if cam == "SE" and k == "TQ1":
            lst += [pl for pl in ("PL1", "PL2") if pl in B and pl not in lst]
        elif cam == "NE" and k in ("PL1", "PL2") and "TQ1" in B and "TQ1" not in lst:
            lst.append("TQ1")
        # CM6 et M5 : sécurité explicite (CM6 posée sur M5)
        for m5id in ("M5", "M5#n"):
            if k == "CM6" and m5id in B and m5id not in lst:
                lst.append(m5id)
            if cam == "NE" and k == m5id and "J7#b" in B and "J7#b" not in lst:
                lst.append("J7#b")
        if cam == "SE" and k in ("CL2", "CL2#b", "PS", "L4") and "LM" in B and "LM" not in lst:
            lst.append("LM")
        # Évier : bac sous PT, rebord sur PT, robinet sur rebord ; en SE tout l'escalier (Y >= 63) passe devant l'évier (Y <= -123)
        if k == "EVIER#rim" and "PT" in B and "PT" not in lst:
            lst.append("PT")
        if k == "EVIER#rob" and "EVIER#rim" in B and "EVIER#rim" not in lst:
            lst.append("EVIER#rim")
        if k == "PT" and "EVIER#bac" in B and "EVIER#bac" not in lst:
            lst.append("EVIER#bac")
        behind[k] = lst
    out, seen = [], set()
    def visit(k):
        if k in seen: return
        seen.add(k)
        for j in behind[k]: visit(j)
        out.append(k)
    for k in sorted(ids, key=lambda k: (B[k][4], B[k][0] * c["d"][0] + B[k][2] * c["d"][1])):
        visit(k)
    return out

def _overlap_1d(a, b):
    lo, hi = max(a[0], b[0]), min(a[1], b[1])
    return (lo, hi) if hi - lo > 0.5 else None

def _stroke_joue_slice_edges(a, cam, b, all_j_boxes, ec, lw, z, fc_x=None, fc_top=None, alpha=1.0):
    """Masque les coutures internes anti-aliasing entre tranches de J6 puis trace uniquement les arêtes EXTÉRIEURES."""
    x0, x1, y0, y1, z0, z1 = b
    fy = CAM[cam]["fy"]
    xf = x1  # face EST (+X) visible en SE et NE
    others = [ob for ob in all_j_boxes if ob != b]
    # Couture interne sur la face EST (+X) et le dessus (+Z) : recouvrement exact couleur face (zéro débord)
    if fc_x is not None:
        for zc in (z0, z1):
            for ob in others:
                if (zc == z0 and abs(ob[5] - z0) < 0.5) or (zc == z1 and abs(ob[4] - z1) < 0.5):
                    ov = _overlap_1d((y0, y1), (ob[2], ob[3]))
                    if ov:
                        p0, p1 = proj(cam, xf, ov[0], zc), proj(cam, xf, ov[1], zc)
                        a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=fc_x, lw=1.05, alpha=alpha, zorder=z - 2e-4, solid_capstyle="butt")
        for yc in (y0, y1):
            for ob in others:
                if (yc == y0 and abs(ob[3] - y0) < 0.5) or (yc == y1 and abs(ob[2] - y1) < 0.5):
                    ov = _overlap_1d((z0, z1), (ob[4], ob[5]))
                    if ov:
                        p0, p1 = proj(cam, xf, yc, ov[0]), proj(cam, xf, yc, ov[1])
                        a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=fc_x, lw=1.05, alpha=alpha, zorder=z - 2e-4, solid_capstyle="butt")
    if fc_top is not None:
        for yc in (y0, y1):
            if any(abs(ob[5] - z1) < 0.5 and ((yc == y0 and abs(ob[3] - y0) < 0.5) or (yc == y1 and abs(ob[2] - y1) < 0.5)) for ob in others):
                p0, p1 = proj(cam, x0, yc, z1), proj(cam, x1, yc, z1)
                a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=fc_top, lw=1.05, alpha=alpha, zorder=z - 2e-4, solid_capstyle="butt")
    # Bas (z=z0) et haut (z=z1) sur la face EST
    for zc in (z0, z1):
        adj_holes = [(ob[2], ob[3]) for ob in others if (zc == z0 and abs(ob[5] - z0) < 0.5) or (zc == z1 and abs(ob[4] - z1) < 0.5)]
        for ya, yb in _subtract_intervals((y0, y1), adj_holes):
            p0, p1 = proj(cam, xf, ya, zc), proj(cam, xf, yb, zc)
            a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=ec, lw=lw, zorder=z, solid_capstyle="round")
    # Côtés verticaux (y=y0 et y=y1) sur la face EST et épaisseur 15 mm des faces latérales exposées à la caméra
    for yc in (y0, y1):
        adj_holes = [(ob[4], ob[5]) for ob in others if (yc == y0 and abs(ob[3] - y0) < 0.5) or (yc == y1 and abs(ob[2] - y1) < 0.5)]
        segs = _subtract_intervals((z0, z1), adj_holes)
        for za, zb in segs:
            p0, p1 = proj(cam, xf, yc, za), proj(cam, xf, yc, zb)
            a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=ec, lw=lw, zorder=z, solid_capstyle="round")
            if (yc == y1 and fy > 0) or (yc == y0 and fy < 0):
                p0b, p1b = proj(cam, x0, yc, za), proj(cam, x0, yc, zb)
                a.plot([p0b[0], p1b[0]], [p0b[1], p1b[1]], color=ec, lw=lw, zorder=z, solid_capstyle="round")
                for zend in (za, zb):
                    q0, q1 = proj(cam, x0, yc, zend), proj(cam, x1, yc, zend)
                    a.plot([q0[0], q1[0]], [q0[1], q1[1]], color=ec, lw=lw, zorder=z, solid_capstyle="round")
    # Arêtes intérieures de la tranche 15 mm sur le dessus exposé (fenêtre N5 et sommet des gradins)
    if not any(abs(ob[4] - z1) < 0.5 and ob[2] <= y0 + 0.5 and ob[3] >= y1 - 0.5 for ob in others):
        adj_y = [(ob[2], ob[3]) for ob in others if abs(ob[4] - z1) < 0.5]
        for ya, yb in _subtract_intervals((y0, y1), adj_y):
            p0, p1 = proj(cam, x0, ya, z1), proj(cam, x0, yb, z1)
            a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=ec, lw=lw, zorder=z, solid_capstyle="round")
        for yc in (y0, y1):
            if not any(abs(ob[4] - z1) < 0.5 and ((yc == y0 and abs(ob[3] - y0) < 0.5) or (yc == y1 and abs(ob[2] - y1) < 0.5)) for ob in others):
                p0, p1 = proj(cam, x0, yc, z1), proj(cam, x1, yc, z1)
                a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=ec, lw=lw, zorder=z, solid_capstyle="round")

def _stroke_xz_stepped_edges(a, cam, b, all_boxes, ec, lw, z, fc_y=None, fc_x=None, alpha=1.0):
    """Masque les coutures internes anti-aliasing des joues en gradins X–Z (J12s, J14n) et trace uniquement le contour extérieur."""
    x0, x1, y0, y1, z0, z1 = b
    fy = CAM[cam]["fy"]
    yc = y1 if fy > 0 else y0
    yb = y0 if fy > 0 else y1
    others = [ob for ob in all_boxes if ob != b]
    if fc_y is not None:
        for xc in (x0, x1):
            for ob in others:
                if (xc == x0 and abs(ob[1] - x0) < 0.5) or (xc == x1 and abs(ob[0] - x1) < 0.5):
                    ov = _overlap_1d((z0, z1), (ob[4], ob[5]))
                    if ov:
                        p0, p1 = proj(cam, xc, yc, ov[0]), proj(cam, xc, yc, ov[1])
                        a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=fc_y, lw=1.05, alpha=alpha, zorder=z - 2e-4, solid_capstyle="butt")
        for zc in (z0, z1):
            for ob in others:
                if (zc == z0 and abs(ob[5] - z0) < 0.5) or (zc == z1 and abs(ob[4] - z1) < 0.5):
                    ov = _overlap_1d((x0, x1), (ob[0], ob[1]))
                    if ov:
                        p0, p1 = proj(cam, ov[0], yc, zc), proj(cam, ov[1], yc, zc)
                        a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=fc_y, lw=1.05, alpha=alpha, zorder=z - 2e-4, solid_capstyle="butt")
    if fc_x is not None:
        for zc in (z0, z1):
            for ob in others:
                if abs(ob[0] - x1) < 0.5 and ((zc == z0 and abs(ob[5] - z0) < 0.5) or (zc == z1 and abs(ob[4] - z1) < 0.5)):
                    p0, p1 = proj(cam, x1, y0, zc), proj(cam, x1, y1, zc)
                    a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=fc_x, lw=1.05, alpha=alpha, zorder=z - 2e-4, solid_capstyle="butt")
    for zc in (z0, z1):
        adj_holes = [(ob[0], ob[1]) for ob in others if (zc == z0 and abs(ob[5] - z0) < 0.5) or (zc == z1 and abs(ob[4] - z1) < 0.5)]
        for xa, xb in _subtract_intervals((x0, x1), adj_holes):
            p0, p1 = proj(cam, xa, yc, zc), proj(cam, xb, yc, zc)
            a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=ec, lw=lw, zorder=z, solid_capstyle="round")
            if zc == z1:
                p0b, p1b = proj(cam, xa, yb, z1), proj(cam, xb, yb, z1)
                a.plot([p0b[0], p1b[0]], [p0b[1], p1b[1]], color=ec, lw=lw, zorder=z, solid_capstyle="round")
    for xc in (x0, x1):
        adj_holes = [(ob[4], ob[5]) for ob in others if (xc == x0 and abs(ob[1] - x0) < 0.5) or (xc == x1 and abs(ob[0] - x1) < 0.5)]
        for za, zb in _subtract_intervals((z0, z1), adj_holes):
            p0, p1 = proj(cam, xc, yc, za), proj(cam, xc, yc, zb)
            a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=ec, lw=lw, zorder=z, solid_capstyle="round")
            if xc == x1:
                p0b, p1b = proj(cam, x1, yb, za), proj(cam, x1, yb, zb)
                a.plot([p0b[0], p1b[0]], [p0b[1], p1b[1]], color=ec, lw=lw, zorder=z, solid_capstyle="round")
                for zend in (za, zb):
                    q0, q1 = proj(cam, x1, y0, zend), proj(cam, x1, y1, zend)
                    a.plot([q0[0], q1[0]], [q0[1], q1[1]], color=ec, lw=lw, zorder=z, solid_capstyle="round")
    if not any(abs(ob[1] - x0) < 0.5 and ob[5] >= z1 - 0.5 for ob in others):
        p0, p1 = proj(cam, x0, y0, z1), proj(cam, x0, y1, z1)
        a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=ec, lw=lw, zorder=z, solid_capstyle="round")


def _stroke_m5_slice_edges(a, cam, vid, b, ec, lw, z, fc_top=None, alpha=1.0):
    """Masque la couture interne entre M5#n et M5#s sur la face haute puis trace les arêtes extérieures de M5 entaillée."""
    x0, x1, y0, y1, z0, z1 = b
    fy = CAM[cam]["fy"]
    j6x0 = M.PIECES["J6"].box[0]
    if fc_top is not None:
        ys = y1 if vid == "M5#n" else y0
        p0, p1 = proj(cam, x0, ys, z1), proj(cam, j6x0, ys, z1)
        a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=fc_top, lw=1.05, alpha=alpha, zorder=z - 2e-4, solid_capstyle="butt")
    if vid == "M5#n":
        # Arêtes hautes de la partie nord (hors joint y=y1 avec M5#s)
        segs = [((x0, y0, z1), (x1, y0, z1)), ((x0, y0, z1), (x0, y1, z1)), ((x1, y0, z1), (x1, y1, z1))]
        if fy < 0:  # face nord (-Y) visible en NE
            segs += [((x0, y0, z0), (x1, y0, z0)), ((x0, y0, z0), (x0, y0, z1)), ((x1, y0, z0), (x1, y0, z1))]
    else:
        segs = [((x0, y1, z1), (x1, y1, z1)), ((x0, y0, z1), (x0, y1, z1)), ((x1, y0, z1), (x1, y1, z1)),
                ((j6x0, y0, z1), (x1, y0, z1)),
                # face EST (+X) visible en SE et NE
                ((x1, y0, z0), (x1, y1, z0)), ((x1, y0, z0), (x1, y0, z1)), ((x1, y1, z0), (x1, y1, z1))]
        if fy > 0:  # face sud (+Y) visible en SE
            segs += [((x0, y1, z0), (x1, y1, z0)), ((x0, y1, z0), (x0, y1, z1))]
    for p, q in segs:
        p0, p1 = proj(cam, *p), proj(cam, *q)
        a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=ec, lw=lw, zorder=z, solid_capstyle="round")

def _stroke_cl2_slice_edges(a, cam, vid, b, ec, lw, z, fc_y=None, fc_x=None, alpha=1.0):
    """Masque les coutures internes de CL2 ajourée puis trace ses arêtes extérieures sans trait parasite."""
    x0, x1, y0, y1, z0, z1 = b
    fy = CAM[cam]["fy"]
    yc = y1 if fy > 0 else y0
    # Masquage exact des coutures entre CL2#b, #lw, #le, #mid, #top
    if fc_y is not None:
        seams_y = []
        if vid == "CL2#b": seams_y += [((0, yc, z1), (45, yc, z1)), ((405, yc, z1), (435, yc, z1))]
        elif vid == "CL2#lw": seams_y += [((x0, yc, z0), (x1, yc, z0)), ((x0, yc, z1), (x1, yc, z1)), ((x1, yc, 1314), (x1, yc, 1332))]
        elif vid == "CL2#le": seams_y += [((x0, yc, z0), (x1, yc, z0)), ((x0, yc, z1), (x1, yc, z1)), ((x0, yc, 1314), (x0, yc, 1332))]
        elif vid == "CL2#mid": seams_y += [((x0, yc, z0), (x0, yc, z1)), ((x1, yc, z0), (x1, yc, z1))]
        elif vid == "CL2#top": seams_y += [((0, yc, z0), (45, yc, z0)), ((405, yc, z0), (435, yc, z0))]
        for p, q in seams_y:
            p0, p1 = proj(cam, *p), proj(cam, *q)
            a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=fc_y, lw=1.05, alpha=alpha, zorder=z - 2e-4, solid_capstyle="butt")
    if fc_x is not None and vid in ("CL2#b", "CL2#le", "CL2#top"):
        seams_x = [((x1, y0, z1), (x1, y1, z1))] if vid == "CL2#b" else [((x1, y0, z0), (x1, y1, z0))] if vid == "CL2#top" else [((x1, y0, z0), (x1, y1, z0)), ((x1, y0, z1), (x1, y1, z1))]
        for p, q in seams_x:
            p0, p1 = proj(cam, *p), proj(cam, *q)
            a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=fc_x, lw=1.05, alpha=alpha, zorder=z - 2e-4, solid_capstyle="butt")
    segs = []
    if vid == "CL2#b":
        segs += [((x0, yc, z0), (x1, yc, z0)), ((45, yc, z1), (405, yc, z1)),
                 ((x0, yc, z0), (x0, yc, z1)), ((x1, yc, z0), (x1, yc, z1)),
                 ((45, y0, z1), (405, y0, z1)), ((45, y1, z1), (405, y1, z1)),
                 ((x1, y0, z0), (x1, y1, z0)), ((x1, y0, z0), (x1, y0, z1)), ((x1, y1, z0), (x1, y1, z1))]
    elif vid == "CL2#lw":
        segs += [((x0, yc, z0), (x0, yc, z1)), ((x1, yc, z0), (x1, yc, z1)), ((x1, y0, z0), (x1, y0, z1)), ((x1, y1, z0), (x1, y1, z1)),
                 ((x1, y0, 1314), (x1, y0, 1332)), ((x1, y1, 1314), (x1, y1, 1332))]
    elif vid == "CL2#le":
        segs += [((x0, yc, z0), (x0, yc, z1)), ((x1, yc, z0), (x1, yc, z1)),
                 ((x1, y0, z0), (x1, y0, z1)), ((x1, y1, z0), (x1, y1, z1))]
    elif vid == "CL2#mid":
        segs += [((x0, yc, z0), (x1, yc, z0)), ((x0, yc, z1), (x1, yc, z1)),
                 ((x0, y0 if fy < 0 else y1, z0), (x1, y0 if fy < 0 else y1, z0)),
                 ((x0, y0, z1), (x1, y0, z1)), ((x0, y1, z1), (x1, y1, z1))]
    elif vid == "CL2#top":
        segs += [((45, yc, z0), (405, yc, z0)), ((x0, yc, z1), (x1, yc, z1)),
                 ((x0, yc, z0), (x0, yc, z1)), ((x1, yc, z0), (x1, yc, z1)),
                 ((x1, y0, z0), (x1, y1, z0)), ((x1, y0, z0), (x1, y0, z1)), ((x1, y1, z0), (x1, y1, z1)),
                 ((x0, y0 if fy < 0 else y1, z1), (x1, y0 if fy < 0 else y1, z1))]
    for p, q in segs:
        p0, p1 = proj(cam, *p), proj(cam, *q)
        a.plot([p0[0], p1[0]], [p0[1], p1[1]], color=ec, lw=lw, zorder=z, solid_capstyle="round")

def _draw_tq1_angle_iso(a, cam, color, ec, lw, z):
    """Dessine la vraie cornière acier L 40×40×3 (TQ1) le long du nez oblique."""
    x0, x1 = M.PIECES["TQ1"].box[0], M.PIECES["TQ1"].box[1]
    z0, z1 = M.PIECES["TQ1"].box[4], M.PIECES["TQ1"].box[5]
    # Aile verticale (3 mm, Z 1739–1779, soudée contre PL1/PL2)
    leg_v = [(x0, M.pi(x0, 3)), (x1, M.pi(x1, 3)), (x1, M.pi(x1, 6)), (x0, M.pi(x0, 6))]
    # Aile horizontale (3 mm, Z 1776–1779, sous M8)
    leg_h = [(x0, M.pi(x0, 3)), (x1, M.pi(x1, 3)), (x1, M.pi(x1, 40)), (x0, M.pi(x0, 40))]
    if cam == "SE":
        solid(a, cam, leg_v, z0, z1, color, ec=ec, lw=lw, z=z)
        solid(a, cam, leg_h, z1 - 3, z1, color, ec=ec, lw=lw, z=z + 2e-4)
    else:
        solid(a, cam, leg_h, z1 - 3, z1, color, ec=ec, lw=lw, z=z)
        solid(a, cam, leg_v, z0, z1, color, ec=ec, lw=lw, z=z + 2e-4)

def _draw_evier_part(a, cam, vid, color_mode, zi):
    E = M.EVIER; R = E["robinet"]
    kx0, kx1, ky0, ky1 = E["contour"]; cx0, cx1, cy0, cy1 = E["decoupe"]
    bz0, bz1 = E["bac_z"]; bp = color_mode == "blueprint"
    rim_fc = "#ffffff" if bp else "#eef6f9"; rim_ec = "#222222" if bp else "#246680"
    bac_fc = "#e2e2e2" if bp else "#c8e4ef"
    if vid == "EVIER#bac":
        solid(a, cam, [(cx0, cy0), (cx1, cy0), (cx1, cy1), (cx0, cy1)], bz0, bz1, bac_fc, ec=rim_ec, lw=0.35, z=zi, alpha=0.58)
    elif vid == "EVIER#rim":
        solid(a, cam, [(kx0, ky0), (kx1, ky0), (kx1, ky1), (kx0, ky1)], 900, 912, rim_fc, ec=rim_ec, lw=0.45, z=zi, alpha=0.95)
        a.add_patch(Polygon([proj(cam, x, y, 912.4) for x, y in ((cx0, cy0), (cx1, cy0), (cx1, cy1), (cx0, cy1))],
                            fc=bac_fc, ec=rim_ec, lw=0.45, zorder=zi + 2e-4, alpha=0.95))
    elif vid == "EVIER#rob":
        rx, ry = R["x"], R["y"]; r_ = 11
        solid(a, cam, [(rx - r_, ry - r_), (rx + r_, ry - r_), (rx + r_, ry + r_), (rx - r_, ry + r_)],
              912, 900 + R["hauteur"], rim_fc, ec=rim_ec, lw=0.4, z=zi, alpha=0.96)

def draw_garde_corps_iso(a, cam, color_mode="gris"):
    """Trace en perspective le décroché du toit (Y 850), la corde continue tissée en V (M5 → toit) et la main courante volée 2."""
    if not hasattr(M, "GARDE_CORPS") or not hasattr(M, "DECROCHE_TOIT"):
        return
    GC = M.GARDE_CORPS; DT = M.DECROCHE_TOIT; dy = DT["y"]
    bp = color_mode == "blueprint"
    c_toit = "#444444" if bp else "#8a6d3b"
    c_corde = "#1a1a1a" if bp else "#2c5e7a"
    c_mc = "#111111" if bp else "#1d2d44"
    # Ligne du décroché du toit à Y = 850 (X 0 -> 759 -> 1400)
    pts_t = [(0, dy, M.toit_z(0)), (759, dy, M.toit_z(759)), (1400, dy, M.toit_z(1400))]
    p_t = [proj(cam, *p) for p in pts_t]
    a.plot([p[0] for p in p_t], [p[1] for p in p_t], color=c_toit, lw=0.85, ls=(0, (5, 2.5)), zorder=4.3)
    # Corde continue tissée de haut en bas en V — Option B M4 + M5 (décroché toit Y 850 <-> marches M5/M4 Y 842)
    pts_c = [proj(cam, *p) for p in M.garde_corps_path(True)]
    a.plot([p[0] for p in pts_c], [p[1] for p in pts_c], color=c_corde, lw=0.95, zorder=4.4,
           solid_capstyle="round", solid_joinstyle="round")
    a.plot([p[0] for p in pts_c], [p[1] for p in pts_c], marker="o", ms=1.8, ls="none",
           mfc=c_corde, mec="white", mew=0.25, zorder=4.45)
    # Main courante murale volée 2 (V1 -> R1)
    mc = GC["main_courante_volee2"]
    q0, q1 = proj(cam, mc["x"], mc["y"][0], mc["z"][0]), proj(cam, mc["x"], mc["y"][1], mc["z"][1])
    a.plot([q0[0], q1[0]], [q0[1], q1[1]], color=c_mc, lw=2.2, zorder=4.5, solid_capstyle="round")

def draw_butee_iso(a, cam, color_mode="gris"):
    """Dessine la baguette chêne 12×15 mm arrondie (P5) à l'arête M4–PTa (X 450–600, Y 288–300, Z 900–915)."""
    bm = M.SECURITE_ESCALIER["butee_m4_pt"]
    x0, x1 = bm["x"]; y1 = bm["y"]; z0 = bm["z"]; h = bm["hauteur_max"]
    col = "#b8864b" if color_mode != "blueprint" else "#666666"
    solid(a, cam, [(x0, y1 - 12), (x1, y1 - 12), (x1, y1), (x0, y1)], z0, z0 + h, col, ec="#3d270c" if color_mode != "blueprint" else "#000", lw=0.45, z=4.35)

def draw_iso(pg, a, cam, keys=None, color_mode="gris", ossature=False, fenetres=False, mezzanine=True,
             ylim=(-950, 1000), zmax=2200, ids=None, evier=False, alpha_keys=None, garde_corps=None):
    """color_mode : 'gris' (gris du groupe), 'bois' (couverture bois), 'blueprint' (couverture : traits noirs sur fond blanc, gris clairs, impression laser noir et blanc)"""
    keys = list(keys or M.PIECES.keys())
    if garde_corps is None:
        garde_corps = mezzanine and "M5" in keys
    alpha_keys = alpha_keys or {}
    pal = PAL.get(color_mode); bp = pal is not None
    EC, LW = (pal["ec"], pal["lw"]) if bp else ("#333", 0.25)
    merge_j = all(j in keys for j in ("J5", "J6", "J7", "J8", "J9"))
    merge_12s = all(j in keys for j in ("J12s", "J12s1", "J12s3"))
    merge_14n = all(j in keys for j in ("J14n", "J14n1", "J14n2", "J14n3"))
    # sol (plancher Z=0) : bande de repère
    floor = [(0, ylim[0]), (1400, ylim[0]), (1400, ylim[1]), (0, ylim[1])]
    a.add_patch(Polygon([proj(cam, x, y, 0) for x, y in floor], fc=pal["sol"] if bp else "#e8e8e8" if color_mode == "gris" else "#efe9dc", ec=pal["bord"] if bp else "#aaa", lw=0.3, zorder=0.5))
    # mur gauche : plan X = 0 (+ prismes d'ossature X -45 -> 0)
    wall = [(0, ylim[0], 0), (0, ylim[1], 0), (0, ylim[1], zmax), (0, ylim[0], zmax)]
    a.add_patch(Polygon([proj(cam, *p) for p in wall], fc=pal["mur"] if bp else "#f3f3f3" if color_mode == "gris" else "#ebe6da", ec=pal["bord"] if bp else "#bbb", lw=0.3, zorder=0.6))
    if ossature:
        for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
            yy0, yy1 = max(y0, ylim[0]), min(y1, ylim[1]); zz1 = min(z1, zmax)
            if yy0 < yy1 and z0 < zz1:
                solid(a, cam, [(-45, yy0), (0, yy0), (0, yy1), (-45, yy1)], z0, zz1, pal["oss"] if bp else M_OR, ec=pal["oss_ec"] if bp else "#a55a00", lw=0.25, z=0.8, alpha=pal["oss_a"] if bp else 0.45)
    if fenetres:
        for k, (y0, y1, z0, z1) in M.FENETRES.items():
            a.add_patch(Polygon([proj(cam, -1, y0, z0), proj(cam, -1, y1, z0), proj(cam, -1, y1, z1), proj(cam, -1, y0, z1)],
                                fc=pal["fen_fc"] if bp else "#9ed9ea", ec=pal["fen_ec"] if bp else "#3b8aa3", lw=0.6, alpha=pal["fen_a"] if bp else 0.65, zorder=0.9))
    vmap = _joue_virtual_boxes(keys, merge_j=merge_j)
    if evier:
        E = M.EVIER; R = E["robinet"]
        kx0, kx1, ky0, ky1 = E["contour"]; cx0, cx1, cy0, cy1 = E["decoupe"]
        bz0, bz1 = E["bac_z"]; rx, ry = R["x"], R["y"]; r_ = 11
        vmap["EVIER#bac"] = ("EVIER", (cx0, cx1, cy0, cy1, bz0, bz1))
        vmap["EVIER#rim"] = ("EVIER", (kx0, kx1, ky0, ky1, 900, 912))
        vmap["EVIER#rob"] = ("EVIER", (rx - r_, rx + r_, ry - r_, ry + r_, 912, 900 + R["hauteur"]))
    B = {vid: bx for vid, (_, bx) in vmap.items()}
    all_j_boxes = [bx for vid, (orig, bx) in vmap.items() if orig in ("J5", "J6", "J7", "J8", "J9")] if merge_j else []
    all_12s_boxes = [bx for vid, (orig, bx) in vmap.items() if orig in ("J12s", "J12s1", "J12s3")] if merge_12s else []
    all_14n_boxes = [bx for vid, (orig, bx) in vmap.items() if orig in ("J14n", "J14n1", "J14n2", "J14n3")] if merge_14n else []
    for i, vid in enumerate(_order_boxes(cam, B)):
        k, bx = vmap[vid]
        zi = 2 + i * 1e-3
        if k == "EVIER":
            _draw_evier_part(a, cam, vid, color_mode, zi)
            continue
        p = M.PIECES[k]
        if bp: col = pal.get(p.grp, pal["autre"])
        elif color_mode == "bois": col = WOOD["Sapin"] if p.mat.startswith("Sapin") else mat_color(p.mat)
        else: col = M.GROUPES[p.grp][0]
        if k == "FRIGO" and color_mode == "bois": col = "#fafafa"
        alp = alpha_keys.get(k, 1.0)
        if k == "TQ1":
            _draw_tq1_angle_iso(a, cam, col, EC, LW, zi)
        elif merge_j and k in ("J5", "J6", "J7", "J8", "J9"):
            jpoly = [(bx[0], bx[2]), (bx[1], bx[2]), (bx[1], bx[3]), (bx[0], bx[3])]
            solid(a, cam, jpoly, bx[4], bx[5], col, ec="none", lw=0, z=zi, alpha=alp)
            _stroke_joue_slice_edges(a, cam, bx, all_j_boxes, EC, LW, zi + 4e-4, fc_x=shade(col, CAM[cam]["shade"][1]), fc_top=shade(col, CAM[cam]["shade"][0]), alpha=alp)
        elif merge_12s and k in ("J12s", "J12s1", "J12s3"):
            jpoly = [(bx[0], bx[2]), (bx[1], bx[2]), (bx[1], bx[3]), (bx[0], bx[3])]
            solid(a, cam, jpoly, bx[4], bx[5], col, ec="none", lw=0, z=zi, alpha=alp)
            _stroke_xz_stepped_edges(a, cam, bx, all_12s_boxes, EC, LW, zi + 4e-4, fc_y=shade(col, CAM[cam]["shade"][2]), fc_x=shade(col, CAM[cam]["shade"][1]), alpha=alp)
        elif merge_14n and k in ("J14n", "J14n1", "J14n2", "J14n3"):
            jpoly = [(bx[0], bx[2]), (bx[1], bx[2]), (bx[1], bx[3]), (bx[0], bx[3])]
            solid(a, cam, jpoly, bx[4], bx[5], col, ec="none", lw=0, z=zi, alpha=alp)
            _stroke_xz_stepped_edges(a, cam, bx, all_14n_boxes, EC, LW, zi + 4e-4, fc_y=shade(col, CAM[cam]["shade"][2]), fc_x=shade(col, CAM[cam]["shade"][1]), alpha=alp)
        elif merge_j and k == "M5":
            mpoly = [(bx[0], bx[2]), (bx[1], bx[2]), (bx[1], bx[3]), (bx[0], bx[3])]
            solid(a, cam, mpoly, bx[4], bx[5], col, ec="none", lw=0, z=zi, alpha=alp)
            _stroke_m5_slice_edges(a, cam, vid, bx, EC, LW, zi + 4e-4, fc_top=shade(col, CAM[cam]["shade"][0]), alpha=alp)
        elif k == "CL2":
            cpoly = [(bx[0], bx[2]), (bx[1], bx[2]), (bx[1], bx[3]), (bx[0], bx[3])]
            solid(a, cam, cpoly, bx[4], bx[5], col, ec="none", lw=0, z=zi, alpha=alp)
            _stroke_cl2_slice_edges(a, cam, vid, bx, EC, LW, zi + 4e-4, fc_y=shade(col, CAM[cam]["shade"][2]), fc_x=shade(col, CAM[cam]["shade"][1]), alpha=alp)
        elif k in ("E3", "E4"):
            if vid.endswith("#n"):
                epoly = [(bx[0], M.pi(bx[0], 3)), (bx[1], M.pi(bx[1], 3)), (bx[1], bx[3]), (bx[0], bx[3])]
            else:
                epoly = [(bx[0], bx[2]), (bx[1], bx[2]), (bx[1], bx[3]), (bx[0], bx[3])]
            solid(a, cam, epoly, bx[4], bx[5], col, ec=EC, lw=LW, z=zi, alpha=alp)
        else:
            solid(a, cam, piece_poly(k), bx[4], bx[5], col, ec=EC, lw=LW, z=zi, alpha=alp)
    if mezzanine:                                        # au-dessus de tout : peinte en dernier, en transparence
        P = M.MEZZANINE; xm = 1400; yn = max(ylim[0], min(y for _, y in P["plancher_poly"])); g = color_mode == "gris"
        solid(a, cam, [(0, M.pi(0, 0) - P["S1_ep"]), (xm, M.pi(xm) - P["S1_ep"]), (xm, M.pi(xm)), (0, 0)], P["S1_z"][0], P["S1_z"][1], pal["s1"] if bp else "#b8b8b8" if g else "#cfa968", ec=EC, lw=LW, z=4.0, alpha=0.55)
        solid(a, cam, [(0, 0), (xm, M.pi(xm)), (xm, yn), (0, yn)], P["plancher_z"][0], P["plancher_z"][1], pal["mz"] if bp else "#c9c9c9" if g else "#d9c9a8", ec=pal["mz_ec"] if bp else "#777", z=4.1, alpha=pal["mz_a"] if bp else 0.45, hatch="////" if g or bp else None)
    if garde_corps:
        draw_garde_corps_iso(a, cam, color_mode=color_mode)
    if "M4" in keys and "PTa" in keys:
        draw_butee_iso(a, cam, color_mode=color_mode)
    a.iso_keys = keys
    # Recadrage A4 serré : ne pas dézoomer l'escalier pour inclure le haut des cordes (coupé proprement en bord de cadre)
    pts = [proj(cam, x, y, z) for x in (0, 1400) for y in ylim for z in (0, zmax)]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    a.set_xlim(min(xs) - 40, max(xs) + 40); a.set_ylim(min(ys) - 40, max(ys) + 40)
    return a

M_OR = "#f28c28"


def triad_iso(pg, a, cam, origin=None, L=None):
    """repère de la perspective : mêmes directions que le dessin, posé contre lui"""
    x0, y0 = proj(cam, 0, 0, 0); v = []
    for d, n in (((1, 0, 0), "X"), ((0, 1, 0), "Y"), ((0, 0, 1), "Z")):
        x, y = proj(cam, *d); v.append((x - x0, y - y0, n))
    m = max(math.hypot(dx, dy) for dx, dy, _ in v)
    pg.triad(a, None, [(dx / m, dy / m, n) for dx, dy, n in v], 0)

def visible_point(cam, k, keys, evier=True):
    """point écran d'une face tournée vers l'observateur que rien ne masque (hors mezzanine transparente), sinon None"""
    c = CAM[cam]; d = (c["d"][0], c["d"][1], math.tan(PHI)); x0, x1, y0, y1, z0, z1 = M.PIECES[k].box
    mid = lambda a, b: [a + (b - a) * t for t in (0.5, 0.3, 0.7, 0.12, 0.88)]
    pts = [(x, y, z1) for x in mid(x0, x1) for y in mid(y0, y1)]
    pts += [(x1, y, z) for y in mid(y0, y1) for z in mid(z0, z1)]
    pts += [(x, y1 if c["fy"] > 0 else y0, z) for x in mid(x0, x1) for z in mid(z0, z1)]
    occl = [(j, M.PIECES[j].box) for j in keys if j != k]
    if evier:
        E = M.EVIER; R = E["robinet"]; kx0, kx1, ky0, ky1 = E["contour"]; cx0, cx1, cy0, cy1 = E["decoupe"]
        occl += [("EVIER#rim", (kx0, kx1, ky0, ky1, 900, 912)),
                 ("EVIER#bac", (cx0, cx1, cy0, cy1, E["bac_z"][0], E["bac_z"][1])),
                 ("EVIER#rob", (R["x"] - 11, R["x"] + 11, R["y"] - 11, R["y"] + 11, 912, 900 + R["hauteur"]))]
    def masque(p):
        for _, b in occl:
            lo, hi = 0.5, 1e9
            for i in range(3):
                t0 = (b[2 * i] - p[i]) / d[i]; t1 = (b[2 * i + 1] - p[i]) / d[i]
                lo = max(lo, min(t0, t1)); hi = min(hi, max(t0, t1))
            if hi - lo > 1: return True
        return False
    for p in pts:
        if not masque(p): return proj(cam, *p)
    return None

def label_ids(pg, a, cam, ids, unit=None, fs=6.2, targets=None, offs=None, evier=True):
    """étiquettes courtes (flèche fine) posées uniquement sur une partie visible de la pièce ; retourne les ID posés"""
    posees = []
    targets = targets or {}
    offs = offs or {}
    for k in ids:
        p = proj(cam, *targets[k]) if k in targets else visible_point(cam, k, a.iso_keys, evier=evier)
        if p and lib.auto_label(pg, a, k, p, unit=unit, fs=fs, offs=offs.get(k)): posees.append(k)
    return posees

_NB_SAPIN = "#bdbdbd"
PAL = {
 "blueprint": dict(sol="#f5f5f5", mur="#fbfbfb", oss="#b5b5b5", autre="#ececec", PL="#8c8c8c", M="#d2d2d2", PT="#c6c6c6", ENV="#ffffff",
                      **{g: _NB_SAPIN for g in ("L", "LM", "Tv", "Tm", "Ta", "FM", "TQ", "LL")},
                      ec="#000000", lw=0.55, bord="#777777", oss_ec="#555555", oss_a=0.55, fen_fc="#ffffff", fen_ec="#000000", fen_a=0.9,
                      s1="#c8c8c8", mz="#dcdcdc", mz_ec="#444444", mz_a=0.45),
}
