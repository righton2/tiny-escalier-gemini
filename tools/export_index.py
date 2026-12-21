#!/usr/bin/env python3
"""Exporte public/search-index.json à partir du modèle, des vigilances et de la pagination réelle des 4 PDF."""
import os, sys, json, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "gen"))
import lib
lib.plt.rcParams["figure.max_open_warning"] = 0
from lib import M, CTX
import chapters_a, chapters_b
import ens
from reg import CH, VOLS, LIMINAIRES
import build as B

def loc(g):
    v, p = lib.lieu(g)
    return {"docId": v, "page": p}

def main():
    out_path = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "public", "search-index.json"))
    CTX["noms"] = {v: nom for v, (nom, _) in VOLS.items()}
    plan = [(v, l.split(",")) for v, (_, l) in VOLS.items()]
    pages = B.run(plan)
    # 2e passe pour capturer exactement les renvois/astérisques/positions ch. 7
    debut = {(v, r): g for v, r, g, _ in reversed(pages)}
    for (v, r), g in debut.items():
        if not CH[r][2]:
            continue
        CTX["vol"] = v
        for (v2, r2), g2 in debut.items():
            if v2 == v:
                CTX["pages"][r2] = g2
        idx = [i for i, p in enumerate(pages) if p[:2] == (v, r)]
        new = CH[r][1](g)
        for i, p in zip(idx, new):
            lib.plt.close(pages[i][3].fig)
            pages[i] = (v, r, pages[i][2], p)

    # Index chapters (par docId, avec page début/fin)
    chap_ranges = {}
    for v, r, g, pg in pages:
        lv, lp = lib.lieu(g)
        key = (lv, r)
        if key not in chap_ranges:
            chap_ranges[key] = {"ref": r, "title": CH[r][0], "docId": lv, "docName": CTX["noms"][lv], "page": lp, "endPage": lp}
        else:
            chap_ranges[key]["endPage"] = max(chap_ranges[key]["endPage"], lp)
    chapters = []
    for v, (_, l) in VOLS.items():
        for r in l.split(","):
            if (v, r) in chap_ranges:
                c = chap_ranges[(v, r)]
                c["pageCount"] = c["endPage"] - c["page"] + 1
                chapters.append(c)

    # Scan pages for piece ID occurrences + vigilance asterisks + ch. 7 rows
    piece_ids = set(M.PIECES.keys())
    plan_refs = {k: set() for k in piece_ids}
    ast_pages = {}
    ch7_pages = {}
    for v, r, g, pg in pages:
        lv, lp = lib.lieu(g)
        if r not in LIMINAIRES and r not in ("B:1.1", "D:2.1"):
            texts = [t.get_text() for ax in pg.fig.axes for t in ax.texts] + [t.get_text() for t in pg.fig.texts]
            joined = " ".join(texts)
            for tok in set(re.findall(r"\b[A-Z][A-Za-z0-9]{0,5}\b", joined)):
                if tok in piece_ids:
                    plan_refs[tok].add((lv, lp, r))
        for t in pg.fig.texts:
            for m in re.findall(r"\*(V\d+)\b", t.get_text()):
                ast_pages[m] = {"docId": lv, "page": lp, "ref": r}
        if r == "D:2.1":
            for t in pg.fig.texts + [t for ax in pg.fig.axes for t in ax.texts]:
                txt = t.get_text().strip()
                if re.fullmatch(r"V\d{1,2}", txt):
                    ch7_pages[txt] = {"docId": lv, "page": lp}

    # Build pieces list
    pieces = []
    for k, p in M.PIECES.items():
        b = p.box
        d = ens.dims3(k)
        tab_g = CTX["elem"].get(k)
        tab_loc = loc(tab_g) if tab_g else None
        pl = sorted(plan_refs[k], key=lambda x: (x[0], x[1]))
        # Deduplicate per (docId, page), max 6 quick-jump pills
        seen = set()
        plan_locs = []
        for lv, lp, rr in pl:
            if (lv, lp) in seen:
                continue
            seen.add((lv, lp))
            plan_locs.append({"docId": lv, "page": lp, "ref": rr})
        pieces.append({
            "id": k,
            "grp": p.grp,
            "mat": p.mat,
            "desc": p.desc,
            "role": p.role,
            "dims": f"{d[0]:g} × {d[1]:g} × {d[2]:g} mm",
            "x": f"{b[0]:g}–{b[1]:g}",
            "y": f"{b[2]:.0f}–{b[3]:.0f}",
            "z": f"{b[4]:g}–{b[5]:g}",
            "tablePage": tab_loc,
            "planPages": plan_locs[:8],
        })

    # Add key accessories (EVIER, ROBINET, TRINGLE)
    E = M.EVIER; R = E["robinet"]; tr = M.TRINGLE
    pieces.append({
        "id": "EVIER", "grp": "ENV", "mat": "—", "desc": "Évier (bac + paillasse)",
        "role": "Bac côté cloison SDB, paillasse côté frigo ; jeu 40mm",
        "dims": f"{E['contour'][3] - E['contour'][2]:g} × {E['contour'][1] - E['contour'][0]:g} × {E['bac_profondeur']:g} mm",
        "x": f"{E['contour'][0]:g}–{E['contour'][1]:g}",
        "y": f"{E['contour'][2]:g}–{E['contour'][3]:g}",
        "z": f"{E['bac_z'][0]:g}–{E['bac_z'][1]:g}",
        "tablePage": loc(CTX["elem"]["EVIER"]) if "EVIER" in CTX["elem"] else None,
        "planPages": [{"docId": "A", "page": chap_ranges[("A", "A:4.3")]["page"], "ref": "A:4.3"}],
    })
    pieces.append({
        "id": "ROBINET", "grp": "ENV", "mat": "—", "desc": "Robinet col de cygne",
        "role": "Sous ouvrant Fen-C à 50° (h ≤ 302 + 0,84·x)",
        "dims": f"ø{R['percage']:g} × {R['hauteur']:g} mm",
        "x": f"{R['x']:g}", "y": f"{R['y']:g}", "z": f"900–{900 + R['hauteur']:g}",
        "tablePage": loc(CTX["elem"]["ROBINET"]) if "ROBINET" in CTX["elem"] else None,
        "planPages": [{"docId": "A", "page": chap_ranges[("A", "A:4.3")]["page"], "ref": "A:4.3"}],
    })
    pieces.append({
        "id": "TRINGLE", "grp": "ENV", "mat": "Tube Ø25", "desc": "Tringle de penderie",
        "role": "Z 1015mm, 58,5mm libres sous Ta12/Ta13 (M5 prolongée, 19:A)",
        "dims": f"Ø{tr['diam']} × L {tr['x'][1] - tr['x'][0]:g} mm",
        "x": f"{tr['x'][0]:g}–{tr['x'][1]:g}", "y": f"{tr['y']:g}", "z": f"{tr['z']:g}",
        "tablePage": None,
        "planPages": [{"docId": "A", "page": chap_ranges[("A", "A:3.1")]["page"], "ref": "A:3.1"}],
    })

    # Vigilances V1–V26
    V_raw = json.load(open(os.path.join(ROOT, "model", "vigilances.json"), encoding="utf-8"))
    vigilances = []
    for v in V_raw:
        c = v["code"]
        vigilances.append({
            "code": c,
            "titre": v.get("titre", ""),
            "statut": v.get("statut", ""),
            "texte": re.sub(r"\*\*([^*]+)\*\*", r"\1", v.get("texte", "")),
            "astRef": ast_pages.get(c),
            "ch7Page": ch7_pages.get(c),
        })

    for p in pages:
        lib.plt.close(p[3].fig)

    data = {
        "edition": str(lib.EDITION),
        "version": int(M.VERSION),
        "totalPages": len(pages),
        "boxesTotal": len(M.PIECES),
        "boxesNoPlatines": len(M.PIECES) - len([k for k in M.PLATINES if k in M.PIECES]),
        "chapters": chapters,
        "pieces": pieces,
        "vigilances": vigilances,
    }
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Exported {out_path}: {len(chapters)} chapters, {len(pieces)} pieces, {len(vigilances)} vigilances")

if __name__ == "__main__":
    main()
