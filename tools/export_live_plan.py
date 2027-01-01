"""Exporte les vues géométriques à jour (A:1.2–A:1.6, C:1.7) depuis model/model.py vers public/live-plan-data.json."""
import json
import math
import os
import sys
import types

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "model"))
sys.path.insert(0, os.path.join(ROOT, "gen"))


class _Path:
    MOVETO = 1
    LINETO = 2
    CLOSEPOLY = 79

    def __init__(self, vertices, codes=None):
        self.vertices = [list(map(float, v)) for v in vertices]
        self.codes = list(codes) if codes is not None else []


class _Polygon:
    def __init__(self, xy, fc="none", ec="none", lw=0.5, zorder=1, alpha=1.0, hatch=None, ls="-"):
        self.kind = "poly"
        self.pts = [[round(float(x), 2), round(float(y), 2)] for x, y in xy]
        self.fc = "none" if fc is None else fc
        self.ec = "none" if ec is None else ec
        self.lw = float(lw or 0)
        self.zorder = float(zorder or 0)
        self.alpha = 1.0 if alpha is None else float(alpha)
        self.hatch = hatch or ""
        self.ls = ls


class _Rectangle:
    def __init__(self, xy, width, height, fc="none", ec="none", lw=0.5, zorder=1, alpha=1.0, hatch=None, ls="-"):
        x, y = float(xy[0]), float(xy[1])
        w, h = float(width), float(height)
        self.kind = "poly"
        self.pts = [
            [round(x, 2), round(y, 2)],
            [round(x + w, 2), round(y, 2)],
            [round(x + w, 2), round(y + h, 2)],
            [round(x, 2), round(y + h, 2)],
        ]
        self.fc = "none" if fc is None else fc
        self.ec = "none" if ec is None else ec
        self.lw = float(lw or 0)
        self.zorder = float(zorder or 0)
        self.alpha = 1.0 if alpha is None else float(alpha)
        self.hatch = hatch or ""
        self.ls = ls


class _Circle:
    def __init__(self, center, radius, fc="none", ec="none", lw=0.5, zorder=1, alpha=1.0):
        self.kind = "circle"
        self.cx = round(float(center[0]), 2)
        self.cy = round(float(center[1]), 2)
        self.r = round(float(radius), 2)
        self.fc = "none" if fc is None else fc
        self.ec = "none" if ec is None else ec
        self.lw = float(lw or 0)
        self.zorder = float(zorder or 0)
        self.alpha = 1.0 if alpha is None else float(alpha)


class _PathPatch:
    def __init__(self, path, fc="none", ec="none", lw=0.5, zorder=1, alpha=1.0, hatch=None):
        self.kind = "path"
        self.vertices = [[round(x, 2), round(y, 2)] for x, y in path.vertices]
        self.codes = list(path.codes)
        self.fc = "none" if fc is None else fc
        self.ec = "none" if ec is None else ec
        self.lw = float(lw or 0)
        self.zorder = float(zorder or 0)
        self.alpha = 1.0 if alpha is None else float(alpha)
        self.hatch = hatch or ""


class _Dummy:
    def __init__(self, *a, **kw):
        pass

    def __call__(self, *a, **kw):
        return self

    def __getattr__(self, _):
        return self


def _install_mock_matplotlib():
    for mod in (
        "matplotlib",
        "matplotlib.patches",
        "matplotlib.path",
        "matplotlib.pyplot",
        "matplotlib.backends",
        "matplotlib.backends.backend_pdf",
        "matplotlib.transforms",
        "matplotlib.ticker",
    ):
        m = types.ModuleType(mod)
        m.use = lambda *a: None
        m.rcParams = {}
        m.Polygon = _Polygon
        m.Rectangle = _Rectangle
        m.Circle = _Circle
        m.PathPatch = _PathPatch
        m.Path = _Path
        m.FancyBboxPatch = _Dummy
        m.PdfPages = _Dummy
        m.Bbox = _Dummy
        m.TransformedBbox = _Dummy
        m.FuncFormatter = _Dummy
        m.figure = _Dummy
        sys.modules[mod] = m


class RecorderAxes:
    def __init__(self):
        self.items = []
        self.xlim = None
        self.ylim = None
        self.iso_keys = []

    def add_patch(self, p):
        if p.kind == "poly":
            self.items.append(
                {
                    "type": "poly",
                    "pts": p.pts,
                    "fc": p.fc,
                    "ec": p.ec,
                    "lw": p.lw,
                    "alpha": p.alpha,
                    "hatch": p.hatch,
                    "ls": p.ls if isinstance(p.ls, str) else "dashed",
                    "z": p.zorder,
                }
            )
        elif p.kind == "circle":
            self.items.append(
                {
                    "type": "circle",
                    "cx": p.cx,
                    "cy": p.cy,
                    "r": p.r,
                    "fc": p.fc,
                    "ec": p.ec,
                    "lw": p.lw,
                    "alpha": p.alpha,
                    "z": p.zorder,
                }
            )
        elif p.kind == "path":
            # Build SVG path string with fill-rule evenodd for holes (y flipped later in SVG or here)
            self.items.append(
                {
                    "type": "path",
                    "vertices": p.vertices,
                    "codes": p.codes,
                    "fc": p.fc,
                    "ec": p.ec,
                    "lw": p.lw,
                    "alpha": p.alpha,
                    "hatch": p.hatch,
                    "z": p.zorder,
                }
            )

    def plot(self, xs, ys, color="#222", lw=1.0, ls="-", zorder=1, marker=None, ms=3.0, mfc=None, mec=None, **_kw):
        pts = [[round(float(x), 2), round(float(y), 2)] for x, y in zip(xs, ys)]
        dashed = ls != "-" and ls != "none"
        if ls != "none" and len(pts) >= 2:
            self.items.append(
                {
                    "type": "line",
                    "pts": pts,
                    "ec": color,
                    "lw": float(lw or 1.0),
                    "dashed": dashed,
                    "z": float(zorder or 1),
                }
            )
        if marker and marker != "none":
            self.items.append(
                {
                    "type": "markers",
                    "pts": pts,
                    "fc": mfc or color,
                    "ec": mec or "#ffffff",
                    "r": float(ms or 3.0),
                    "z": float(zorder or 1) + 0.01,
                }
            )

    def set_xlim(self, x0, x1):
        self.xlim = [round(float(x0), 2), round(float(x1), 2)]

    def set_ylim(self, y0, y1):
        self.ylim = [round(float(y0), 2), round(float(y1), 2)]

    def export(self):
        ordered = sorted(self.items, key=lambda it: it["z"])
        for it in ordered:
            it.pop("z", None)
        return {"xlim": self.xlim, "ylim": self.ylim, "items": ordered}


def _seg_len_3d(pts):
    return sum(
        math.sqrt((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2 + (b[2] - a[2]) ** 2)
        for a, b in zip(pts, pts[1:])
    )


def main():
    _install_mock_matplotlib()
    import model as M
    import iso
    import lib

    pts_m45 = M.garde_corps_path(True)

    GC = M.GARDE_CORPS
    DT = M.DECROCHE_TOIT
    zm5 = M.PIECES["M5"].box[5]
    h_min = int(round(M.toit_z(GC["toit_m5_x"][0]) - zm5))
    h_max = int(round(M.toit_z(GC["toit_m5_x"][-1]) - zm5))
    h_max_m4 = int(round(M.toit_z(GC["toit_m4_option_x"][-1]) - M.PIECES["M4"].box[5]))

    def build_iso(cam):
        ax = RecorderAxes()
        iso.draw_iso(None, ax, cam, ossature=True, fenetres=True, evier=True)
        out = ax.export()
        # Clean labels directly projected from model coordinates
        lbl_pts = {
            "M1": (1150, 850, 112),
            "M4": (550, 850, 800),
            "M5": (230, 850, 1125),
            "M8": (220, 130, 1800),
            "PT": (520, -250, 900),
            "FRIGO": (595, -50, 420),
            "EVIER": (335, -660, 912),
            "Fen-S": (0, 1140, 1460),
            "Fen-C": (0, -560, 1480),
            "A-GC5": (313, 845, 1680),
            "A-GC3": (M.GARDE_CORPS["main_courante_volee2"]["x"], 568, 2128),
            "A-GC4": (M.GARDE_CORPS["main_courante_volee2"]["x"], 417, 2310),
        }
        if cam == "NE":
            lbl_pts.update({"CL2": (220, 250, 960), "J10": (5, 130, 1250), "PEv": (600, -640, 470)})
        labels = [
            {"text": k, "x": round(iso.proj(cam, *pt)[0], 2), "y": round(iso.proj(cam, *pt)[1], 2)}
            for k, pt in lbl_pts.items()
        ]
        out["labels"] = labels
        return out

    def build_ortho(vue):
        ax = RecorderAxes()
        lib.draw_vue(None, ax, vue, ossature=(vue == "EST"), evier=(vue in ("EST", "NORD")))
        out = ax.export()
        if vue == "SUD":
            out["labels"] = [
                {"text": "M5", "x": 225, "y": 1030},
                {"text": "M4", "x": 550, "y": 805},
                {"text": "M1", "x": 1150, "y": 120},
                {"text": "M8", "x": 225, "y": 1700},
                {"text": "Mezz.", "x": 1500, "y": 2080},
                {"text": "Décroché toit Y 850", "x": 1050, "y": 2595},
            ]
        elif vue == "EST":
            out["labels"] = [
                {"text": "Fen-S", "x": -1020, "y": 1500},
                {"text": "Fen-C", "x": 560, "y": 1500},
                {"text": "V3", "x": -855, "y": 1960},
                {"text": "V1", "x": -417, "y": 2660},
                {"text": "TR1", "x": -650, "y": 2070},
                {"text": "R1", "x": -120, "y": 2020},
                {"text": "M5", "x": -700, "y": 1030},
                {"text": "EVIER", "x": 500, "y": 950},
                {"text": "FRIGO", "x": 50, "y": 420},
            ]
        else:  # NORD
            out["labels"] = [
                {"text": "M5", "x": -225, "y": 1030},
                {"text": "M8", "x": -225, "y": 1700},
                {"text": "CL2", "x": -225, "y": 800},
                {"text": "FRIGO", "x": -300, "y": 420},
                {"text": "EVIER", "x": -335, "y": 960},
            ]
        return out

    # C:1.7 structured data (Vue 1 X-Z, Vue 2 Y-Z, anchors)
    v3_b = M.OSSATURE["V3"]
    c17 = {
        "hMin": h_min,
        "hMax": h_max,
        "hMaxM4": h_max_m4,
        "zTopRight": round(M.toit_z(GC["toit_m4_option_x"][-1]), 1),
        "zm5": zm5,
        "zm4": M.PIECES["M4"].box[5],
        "v3": {"x0": -35, "x1": 0, "z0": v3_b[3], "z1": 2130},
        "boxesXZ": [
            {"id": k, "x0": M.PIECES[k].box[0], "x1": M.PIECES[k].box[1], "z0": M.PIECES[k].box[4], "z1": M.PIECES[k].box[5]}
            for k in ("M4", "M5", "J5", "Tv3")
        ],
        "roofXZ": [[x, round(M.toit_z(x), 2)] for x in (0, DT["x_plat"][0], 820)],
        "ropeXZ": [[round(p[0], 2), round(p[2], 2)] for p in pts_m45],
        "ossatureYZ": [
            {
                "id": ok,
                "y0": M.OSSATURE[ok][1],
                "y1": M.OSSATURE[ok][2],
                "z0": M.OSSATURE[ok][3],
                "z1": min(M.OSSATURE[ok][4], M.PLAFOND_Z),
            }
            for ok in ("V1", "V3", "TR1", "TR2", "TR3", "R1")
        ],
        "fenetresYZ": [
            {"id": fk, "y0": v[0], "y1": v[1], "z0": v[2], "z1": v[3]}
            for fk, v in M.FENETRES.items()
        ],
        "stepsYZ": [
            {"id": mk, "y0": M.PIECES[mk].box[2], "y1": M.PIECES[mk].box[3], "z0": M.PIECES[mk].box[4], "z1": M.PIECES[mk].box[5]}
            for mk in ("M4", "M5", "M6", "M7", "M8")
        ],
        "ropeYZ": [[round(p[1], 2), round(p[2], 2)] for p in pts_m45],
        "decroche": DT,
        "handrail": GC["main_courante_volee2"],
        "anchors": [
            {
                "id": "A-GC5",
                "pos": f"M5 + M4 (Y {GC['cordes_y']}) ↔ toit (Y {DT['y']}, Z {int(round(M.toit_z(GC['toit_m5_x'][0])))}–{int(round(M.toit_z(GC['toit_m4_option_x'][-1])))})",
                "phase": "Phase 13.1",
                "note": GC["ancrages"]["A-GC5"]["note"],
            },
            {
                "id": "A-GC3",
                "pos": "TR1 (Y 568, Z 2128)",
                "phase": "Phase 3.2",
                "note": GC["ancrages"]["A-GC3"]["note"],
            },
            {
                "id": "A-GC4",
                "pos": "V1 (Y 417, Z 2310)",
                "phase": "Phase 3.2",
                "note": GC["ancrages"]["A-GC4"]["note"],
            },
        ],
    }

    payload = {
        "version": f"v{M.VERSION}.{M.REVISION}",
        "gardeCorps": {
            "type": GC["type"],
            "optionRetenue": GC.get("option_retenue", "M4+M5"),
            "ropeDiamMm": GC["corde_diam"],
            "stepY": GC["cordes_y"],
            "roofY": DT["y"],
            "brins": len(pts_m45) - 1,
            "pitons": len(pts_m45),
            "pitonsM5": len(GC["marches_m5_x"]),
            "pitonsM4": len(GC["marches_m4_option_x"]),
            "pitonsToit": len(GC["toit_m5_x"]) + len(GC["toit_m4_option_x"]),
            "lenNetM": round(_seg_len_3d(pts_m45) / 1000.0, 2),
            "hMin": h_min,
            "hMax": h_max,
            "hMaxM4": h_max_m4,
            "pasMaxMm": 100,
        },
        "iso": {
            "SE": build_iso("SE"),
            "NE": build_iso("NE"),
        },
        "ortho": {
            "SUD": build_ortho("SUD"),
            "EST": build_ortho("EST"),
            "NORD": build_ortho("NORD"),
        },
        "c17": c17,
    }

    out_path = os.path.join(ROOT, "public", "live-plan-data.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
    print("Exported:", out_path, "size:", os.path.getsize(out_path), "bytes")


if __name__ == "__main__":
    main()
