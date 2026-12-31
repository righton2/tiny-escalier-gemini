# Escalier Tiny — Plan A850 (v15.26)

Dépôt unifié (`righton2/tiny-escalier-gemini`) regroupant le modèle paramétrique, le générateur des 4 PDF (`A` Plans et légendes, `B` Débit et achats, `C` Fabrication et pose, `D` Suivi), le workflow GitHub Actions et la visionneuse web.

## Structure
- `model/model.py` : **source unique des cotes** (129 boîtes / 127 sans PL1/PL2, ossature, fenêtres, fixations, évier/robinet, frigo Beldeko 121 L, lot mode route, mezzanine).
- `model/vigilances.json` : points de vigilance `V1–V26`.
- `gen/` : générateur PDF (80 pages : A 20, B 32, C 24, D 4 ; chapitrage unique `Fichier:Chapitre`, contrôle de chevauchements).
- `tools/check.py` : contrôles automatiques du modèle, de propagation et de synchronisation documentaire.
- `tools/export_index.py` : export de `public/search-index.json` pour la visionneuse web.
- `noyau/` : `NOYAU.md`, `DECISIONS.md` et `MAQUETTE.md`.
- `.github/workflows/pdf.yml` : workflow GitHub Actions pour contrôler le modèle et générer les 4 PDF en artefacts téléchargeables.
- `src/` & `public/` : application web React/Vite de consultation des plans.

## Commandes utiles
```bash
python3 tools/check.py                         # vérifie les 129 boîtes, propagation, appuis, sync docs
python3 gen/build.py --status                  # liste des 4 documents A–D et chapitres (80 pages)
python3 gen/build.py -d out-pdfs               # génère les 4 PDF v15.26
python3 tools/export_index.py                  # régénère public/search-index.json
```
