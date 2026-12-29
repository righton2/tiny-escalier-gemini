# Décisions en attente de validation — Escalier Tiny v15.16

Source : `REPONSE_AUDIT_v15_16_2cfec538.csv` (réponse auditeur / superviseur).
Toutes les corrections indépendantes validées ont été appliquées. Les points ci-dessous sont **en suspens** jusqu'à décision explicite de Henri.

---

## A. 13 points attendant un choix de Henri (bloquants / structurants)

| Rang | Réf. | Sujet | Proposition auditeur | Précision vérifiée sur le modèle (`v15.16`) |
|---:|---|---|---|---|
| 2 | **0.6** | Fixation murale `FM1` | `FM1 Z 1015–1104` (H 89) recoupé dans du `27×95` ; vis `F2–F5` à `Z 1033`. | Validé géométriquement : `F1` est sur `V1` (montant vertical), `F2–F5` à `Z 1033` = milieu exact de `TR2` (`18 mm` haut/bas). |
| 3 | **0.4** | Tiroirs `CT1–CT3` (avant manquant) | 6 tasseaux `18×18` L 175 (1,05 m), façade vissée `3,5×25`. | **2 ajustements** : `T3` fait **145 mm** de haut (pas 175 → **0,99 m** total) ; façades `T1–T3` en **CP peuplier 15** → préférer **`3,5×30`** (12 mm de prise, marge 3 mm) au lieu de `3,5×25` (7 mm). |
| 4 | **0.5** | Coulisses 500 mm sur `J5/J6/J7` | Éclisse `J5/J6` côté penderie ; coulisses posées après `6.1` ; réécrire `2.2`. | Les coulisses (`Y 335–835`) couvrent **deux joints** (`J5/J6` à `Y 562,5` et `J6/J7` à `Y 375`). Proposition : **3 éclisses CP 10** de `500 × 60 mm` côté penderie (`Z 127,5 / 345,5 / 548,5`), toutes au-dessus de `PS` (`Z 37`). |
| 5 | **0.3** | Potelet garde-corps `GC-P` | Déplacer `GC-P` à `X 450–480` (`Y 805–835` inchangé). | **0 collision** vérifiée. **2 points d'attention** : pied à `Z 920` flotte à `20 mm` au-dessus de `M4` (`Z 900`), et vis haute `A-GC2` (`Z 1095`) n'est qu'à `9 mm` du haut de `J5/Tv3` (`Z 1104`). |
| 7 | **1.5** | Vis de sol `5×70` | Contrôler sous plancher ; proposé `5×50` + cordon MS (23 mm dans plancher 24 mm). | À confirmer après inspection sous le plancher. |
| 9 | **1.1** | Critères d'essai de charge | `120 kg`, flèche max `2 mm`, résiduelle max `0,5 mm`, aucun craquement. | La grille est ajoutée en `C:3.4` sans seuils chiffrés tant que non validés. |
| 14 | **2.1** | Plan de travail (fournisseur) | Garder `LM 65508716` (sauf choix Articonnex `13058` avec collage marine écrit). | Prix et disponibilité à revérifier avant achat. |
| 17 | **2.3** | Format `CP bouleau 21` | Préférer `1800×800` si dispo ; sinon `1600×800` après mesure (marge 5 mm juste). | Disponibilité et prix à vérifier. |
| 28 | **5-Allèg.** | Allègements optionnels | Ne pas passer `PP / J3 / T1–T3` en CP 10 ; bouleau 18 déconseillé. | Seule option ouverte : supprimer `FTk` (`−0,75 kg`). |
| 29 | **5a–5d** | Simplifications atelier | Garder `W1/W2` à 17° (déjà validé D04). | Choix ouvert sur `a` (`E3/E4`), `c` (`FM3 68`), `d` (soudure vs boulonné). |
| 30 | **6a** | 8 décisions ouvertes `D:1.1 / D:2.1` | Relevés et choix Henri (crédence KC6, languette évier, robinet, charnières Ø35, poubelle/siphon, finition V22, garde-corps V15, capots V5). | En attente des choix et mesures réelles. |
| 38 | **7.7** | Passages de câbles | Réservations seulement (électricité hors dossier). | En attente des emplacements choisis par Henri. |
| 43 | **8.6** | 4 contrôles manquants `check.py` | Seuil **échec < 15 mm** pour vis de 5 mm. | À coder dès validation des rangs `0.3–0.6` et `1.5`. |

---

## B. 5 points dépendants (à exécuter juste après les choix ci-dessus)

| Rang | Réf. | Dépend de | Action prévue après feu vert |
|---:|---|---|---|
| 6 | **0.1** | Rangs `3, 4, 5, 14` | Aligner `B:2.1` et `B:3.1` et calepiner `CP peuplier 15` (variante `PEv + J3` sur chute `1530×590`, après mesure réelle des panneaux). |
| 32 | **7.1** | Rangs `3–6, 14, 16, 17` | Recalepiner tous les panneaux sur formats achetés + chutes `CP marine 5` mesurées. |
| 34 | **7.3** | Rangs `3, 4` | Fiche tiroir complète (5 faces, coulisse, jeux, éclisses `J5/J6/J7`). |
| 35 | **7.4** | Rang `5` | Détail potelet `GC-P` (appuis, boulons `A-GC2`, contre-plaque). |
| 37 | **7.6** | Rang `30` (siphon) | Compléter la coupe évier / siphon / poubelle / `FTk` en `A:4.5`. |

---

## C. 2 points de relevé terrain (aucune modification)

- **Rang 8 (`1.4`)** : Relever le jeu latéral exigé par la notice du frigo contre `CL2` (`Y 250`) avant phase `4.1`.
- **Rang 16 (`2.2`)** : Mesurer les chutes réelles de `CP marine 5` (23 pièces = `2,58 m²`) avant de compter `0 €`.
