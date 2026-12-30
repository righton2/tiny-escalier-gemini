# Décisions en attente de validation — Escalier Tiny v15.16

Source : `REPONSE_AUDIT_v15_16_2cfec538.csv` (réponse auditeur / superviseur).
Toutes les corrections indépendantes validées ont été appliquées. Les points ci-dessous sont **en suspens** jusqu'à décision explicite de Henri.

---

## A. 13 points attendant un choix de Henri (bloquants / structurants)

| Rang | Réf. | Sujet | Proposition auditeur | Précision vérifiée sur le modèle (`v15.16`) |
|---:|---|---|---|---|
| 2 | **0.6** | Fixation murale `FM1` | **RÉGLÉ (29/12 — P8 Option A)** : `FM1 Z 1015–1104` (H 89) recoupé dans `27×95` ; vis `F1–F5` à `Z 1033`. | Cotes vis–bord ajoutées sur `C:1.2` et `C:1.3`. |
| 3 | **0.4** | Tiroirs `CT1–CT3` (avant manquant) | **RÉGLÉ (29/12 — P6 Option B)** : 3 avants pleins CP 12 (`340,1×170/140`), façades vissées `3,5×20` int. | Fiche tiroir complète éclatée ajoutée en `B:4.4 p.2`. |
| 4 | **0.5** | Coulisses 500 mm sur `J5+J6` | **RÉGLÉ (30/12 — J5+J6 unifiée)** : `Ecl1–Ecl3` **supprimées** ; coulisses vissées directement à plat sur la face continue de `J5+J6` (en atelier `2.2`). | Intégré dans `model.py`, `B:4.4 p.2` et `2.2`. |
| 5 | **0.3** | Garde-corps / potelet `GC-P` | **RÉGLÉ (29/12)** : `GC-P` supprimé · Option B `M4+M5` validée (14 brins, 15 pitons) · main courante `+50°`. | **DIFFÉRÉ après chantier** : `P3 a/b` (J6/M1–M3) et garde-corps mezzanine. |
| 7 | **1.5** | Vis de sol `5×70` | **RÉGLÉ (29/12 — P9)** : `5×70` **conservées** (+ cordon MS, `26` vis avec `L6`). | Laine de bois seule sous plancher ; meilleure tenue cisaillement/arrachement en mode route que `5×50`. |
| 9 | **1.1** | Critères d'essai de charge | **RÉGLÉ (29/12 — P12 Option A)** : `120 kg`, flèche `≤ 2,0 mm`, résiduelle `≤ 0,5 mm`, `0` craquement. | Gravés en `C:3.4` / `C:1.9` et `model.CRITERES_ESSAIS`. |
| 14 | **2.1** | Plan de travail (fournisseur) | Garder `LM 65508716` (sauf choix Articonnex `13058` avec collage marine écrit). | Prix et disponibilité à revérifier avant achat. |
| 17 | **2.3** | Format `CP bouleau 21` | Préférer `1800×800` si dispo ; sinon `1600×800` après mesure (marge 5 mm juste). | Disponibilité et prix à vérifier. |
| 28 | **5-Allèg.** | Allègements optionnels | Ne pas passer `PP / J3 / T1–T3` en CP 12 ; bouleau 18 déconseillé. | Seule option ouverte : supprimer `FTk` (`−0,75 kg`, phase 12). |
| 29 | **5a–5d** | Simplifications atelier | **RÉGLÉ (30/12 — P11)** : `5a` traversantes · `5b` biais `17°` + PU retenu (sans dominos) · `5c` préco `FM3 45 mm + EQ1–EQ4` · `5d` soudeur pro. | **P10 + N5** réglés : `L6` + **N5/FN5 supprimées**, `J5+J6` pleine (Choix A `M5` entaillée, `CM7` entière, `Ta23` `18×18`, `V7` RÉGLÉ). |
| 30 | **6a** | Décisions ouvertes `D:1.1 / D:2.1` | Actifs : finition plan `V22` (étape `1.4`), languette évier, robinet, charnières Ø35, poubelle/siphon. | **Différés après chantier :** `P4` (`V5`), `P14` (crédence `KC6` Option A), rebords `E3–E5`, détecteur fumée, push-locks/butée. |
| 38 | **7.7** | Passages de câbles | Réservations seulement (électricité hors dossier). | En attente des emplacements choisis par Henri (avant `4.1`). |
| 43 | **8.6** | Contrôles `check.py` | **RÉGLÉ (29/12 — P12)** : seuil **marge vis–bord ≥ 15 mm pour Ø5** codé dans `check.py`. | `F5` (`10 mm` bout `FM1`) et `F14–F15` (`11 mm` `Tm6`) suivis en `INFO`. |

---

## B. 5 points dépendants (à exécuter juste après les choix ci-dessus)

| Rang | Réf. | Dépend de | Action prévue après feu vert |
|---:|---|---|---|
| 6 | **0.1** | Rangs `3, 4, 5, 14` | **CP 15 calepiné (30/12)** : `J5+J6` (`1752×772`) + `T3` nichée dans l'encoche haute → mêmes 2 panneaux (`0 €` de hausse). Ajustement final après P23. |
| 32 | **7.1** | Rangs `3–6, 14, 17` | `CP peuplier 15`, `CP marine 5` (4/4 plaques, `FPb/FPh` intégrées) et `CP 12 (11,3)` (3/8 plaques) calepinés sur `B:3.1`. |
| 34 | **7.3** | Rangs `3, 4` | **RÉGLÉ (30/12)** : fiche tiroir éclatée `B:4.4 p.2` (5 faces, coulisses directes sur `J5+J6`, 0 éclisse). |
| 35 | **7.4** | Rang `5` | **RÉGLÉ (29/12)** : fiche `GC-P` sans objet (`GC-P` supprimé) ; **Option B `M4 + M5`** (14 brins, 15 pitons) intégrée en `C:1.7`, perspectives `0c`/`A:1.2–A:1.3` et vues `A:1.4–A:1.6`. |
| 37 | **7.6** | Rang `30` (siphon) | Compléter la coupe évier / siphon / poubelle / `FTk` en `A:4.5`. |

---

## C. Relevés terrain & stock réel mesuré

- **Rang 8 (`1.4`)** : Relever le jeu latéral exigé par la notice du frigo contre `CL2` (`Y 250`) avant phase `4.1`.
- **Rang 16 (`2.2`) — APPLIQUÉ EN v15.16 (décision Henri)** :
  - **Stock `CP marine 5` validé** (4 plaques = `3,675 m²`) : **4/4 plaques utilisées** pour **16 pièces** (incluant `FPb` dans `Chute 590×550` et `FPh` dans `Plaque 2504×458 A` ; `FN5` supprimée ; `2504×458 B` quasi libre `~2300×458 mm`). **Zéro contrecollage**.
  - **Stock `CP 12 (11,3 mm)` basique Casto/LM appliqué** (8 plaques = `14,50 m²`) : **29 pièces** (dont 12 caisses tiroirs, sans `Ecl1–Ecl3`), **3/8 plaques utilisées** (`1800×656`, `2200×562`, `1470×1100`), **−79,99 €** (`336,00 €` achats trio). **5 plaques intactes en réserve** (`10,46 m²`).
  - **Qualité intérieure non marine** : `PlEv` (`Z 55–66,3` sous évier) **à vernir / hydrofuger** impérativement sur toutes faces et chants avant pose (`1.4` / `12.3` / `V19`).
- **Joue de fond de penderie contre le pare-vapeur (`X = 0`) — RÉGLÉ (30/12)** : intégrée en **2 pièces `CP marine 5` (stock perso)** : **`FPb`** (`540×550×5`, `Z 38,3–588,3`, dans `Chute 590×550`) + **`FPh`** (`540×386,7×5`, `Z 588,3–975`, sous `FM2`, jeu ventilation `40 mm` sous `FM1`). Pose au cordon MS périphérique entre `CL2` et `FM3`, **0 vis dans le pare-vapeur `X = 0`**.
