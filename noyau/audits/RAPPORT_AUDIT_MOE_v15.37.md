# Audit MOE indépendant — Escalier Tiny v15.37

**Dossier audité :** dépôt `righton2/tiny-escalier-gemini`, commit `538d98d56117080482cee743cde22f83c679cf38`, version **v15.37, 82 pages** (A 20 + B 33 + C 25 + D 4). Audit du 2 janvier 2027, en lecture seule : aucun code du dépôt exécuté ; les 82 pages ont été rendues en images en bac à sable et lues visuellement une à une, croisées avec `model/model.py`, `gen/`, `noyau/`, l'index et le manifest. Recalculs indépendants. Ce rapport ne certifie pas la structure.

## 1. Verdict du maître d'œuvre

**Le modèle géométrique est sain et les correctifs v15.34 → v15.37 sont réels, mais le dossier n'est pas encore un dossier d'exécution autonome.** Un exécutant qui ne connaîtrait pas le projet ne pourrait pas fabriquer et poser l'ouvrage à partir des seuls PDF sans revenir sans cesse au modèle ou à l'auteur. Trois raisons, par ordre de gravité :

1. **Le fléchage/légende est le point faible majeur.** Sur le doc A, 18 fiches sur 20 ont au moins un élément indispensable à la construction visible mais non nommé (14 avec déficit grave). Sur C, ~60–70 % des éléments dessinés portent un code, mais seulement ~25 % des fixations sont typées et localisées sur la page même ; les coupes C:1.5/C:1.6 ne montrent aucune fixation. Sur B, les calepinages étiquettent 100 % des pièces en code+dimensions mais 0 % en désignation, chutes et origines non marquées ; B:4.7 laisse plus de 50 occurrences de pièces dessinées sans étiquette. Plusieurs flèches pointent faux (MC1/MC2 dans le vide A:1.3, PT sur PP A:1.4, AP1 sur PEv A:1.5). Les tasseaux Ta/Tp — les pièces les plus nombreuses —, les équerres EQ1–EQ4/EQ-L7, les pitons de corde, les capots de platines et les points de fixation murale F1–F15 sont absents ou non fléchés sur la plupart des vues où ils devraient figurer.
2. **Le pas à pas contient des blocages d'exécution concrets** : relevés terrain exigés en phase 3.1 après tout le débit, jeux de pose nuls sans procédure de calage, enfilage de J5+J6 (6.1) et insertion de E4/CM7 (9.1) non démontrés physiquement, étai J6 retiré en 7.2 avant que M5 coiffe en 8.1, finitions appliquées avant collages sans masquage, critères d'essai plan/corde toujours « à fixer », barrière provisoire introduite seulement en 9.2 alors que le montage à blanc en hauteur commence en 7.1.
3. **Deux points d'arrêt anciens restent ouverts sans preuve** : garde-corps V15 (volée 1 et côté est sans protection, tension/support haut indéfinis) et charnières Ø35 à recouvrement 28 mm (achat/test non tracés). La phase 0.1, lue strictement, bloque donc tout le chantier : les points d'arrêt doivent être datés par phase, pas globalisés avant débit.

En revanche : aucune erreur de cote bloquante dans le modèle, tous les recalculs retombent juste (contremarches 8×225+230=2030, giron M8 123,8–184,5, Blondel 650/637,5, pentes 48,4°/50,2°, TQ1 393,5, corde 17,40 m/15 pitons, visserie 440 + 7 équerres, poids 69,3/101,3 kg, prix 716 € hors finition V22), pagination/manifest/index concordants, 54 renvois croisés valides. La nouvelle page B:4.1 2/2 (profils cotés J14n/J12s) est un ajout indispensable et réussi ; B:4.4 2/2 (tiroir éclaté) et A:2.4/A:4.3 montrent le niveau de fléchage à généraliser.

**Recommandation MOE : ne pas débiter les pièces irréversibles (J5+J6, CL2, PEv, plan PT) avant** (i) la refonte du fléchage selon la demande à l'exécutant jointe, au minimum sur les fiches P0, (ii) le relevé terrain pré-débit avec tolérances et jeux de pose cotés, (iii) la levée ou le phasage daté des points d'arrêt V15/charnières. Le reste du dossier peut avancer en parallèle.

## 2. Suivi des constats v15.34 (synthèse ; détail en annexe 1 §2)

- **Corrigés :** fiche A:1.1 (largeurs 550/450, giron M8, nez 0→310), caisses tiroirs 15 pièces, Y vis TQ1 = Π+21,5 partout et au modèle, graduation Z 2030 en C:1.8, hauteurs de corde C:1.7, capotage platines V5 validé et avancé en 10.1, finition V22 tranchée, vis platines 4×30 → 5×30 avant soudure, EQ-L7 localisée/dimensionnée en longueur, fiches Dxx largement réécrites, notes historiques supprimées.
- **Partiels :** EQ-L7 (plan de perçage incomplet/ambigu, « CL2 11,3 » faux), panneau Articonnex (fiches D05/D22 toujours sur l'ancienne référence LM, DoP absent), D25 feu vert alors que D23 relecture reste « À FAIRE », contrôles `check.py` renforcés sur les correctifs passés mais trous structurels inchangés.
- **Non corrigés :** V15 garde-corps et charnières Ø35 28 mm (points d'arrêt), « CM1–CM8 » alors que CM5 n'existe pas, pitons « Z 2138 » en phase 13.1 et au modèle (2147 en C:1.7), visionneuse C:1.7 pointée page 8 au lieu de 9, `--only` toujours cassé, échappée toujours non documentée (recalcul ≈1745 au-dessus de M5 → ≈1110 au-dessus de M8), A:4.4 toujours absente.
- **Effet de bord :** platines allongées L 250→260, dépassement sur M8 190→200 mm dans le passage rampant ; jeu du chapeau de capot sous plancher non vérifié.

## 3. Cohérence construction et pas à pas (synthèse ; détail en annexe 1 §3–4)

Le modèle n'a quasiment pas bougé géométriquement (126 boîtes inchangées hors platines) : la v15.37 est une version de tranchage documentaire, pas de reconception. Les blocages du pas à pas se concentrent sur quatre gestes non démontrés — enfilage J5+J6 prémontée (6.1), montage à blanc M5–M8 sur appuis provisoires indéfinis (7.1), insertion E4 après CM7 (9.1), vissages en hauteur/accès (10.1, 12.4, 13.1) — et sur l'absence de tolérances : pièces à jeu nul entre murs/ossature relevés, sans procédure de calage ni cote de rattrapage. S'ajoutent des ordres inversés (R10 avant bande de chant, finition du plan avant collage sans masquage), des étais non cotés retirés trop tôt, et une sécurité chantier traitée après coup. Aucun de ces points ne rend l'ouvrage infaisable ; tous doivent être écrits avant le geste concerné, pas découverts pendant.

## 4. Utilité des 82 pages (synthèse ; tableaux page par page en annexes 2–4)

Aucune page n'est totalement inutile, mais le dossier peut perdre ~6–8 pages sans rien perdre en exécutabilité, à réinvestir en fléchage et en fiches manquantes :
- **À fusionner/supprimer :** A:2.2 (recopie de A:2.1, page à moitié vide), C:1.1 (doublon pauvre de C:1.2+C:1.3+C:1.8), couvertures C et D identiques et non fléchées, B:2.5 (doublon A:4.3/B:4.3), B:2.2/B:2.4 demi-pages à fusionner, fiches de calepinage B:3.1 quasi vides (5/11, 10/11) à regrouper.
- **À refaire :** A:2.3 (coupe E, fantômes de projection occupant 2/3 de la planche), C:1.8 feuille de traçage (légende fausse, inexploitable seule), C:1.4 p.1 (mezzanine hachurée masquant 40 % de la vue, leaders faux), B:4.7 (synthèse caissons présentée comme atelier alors que >50 pièces n'y sont pas étiquetées : la déplacer en synthèse C ou la refaire en fiches cotées).
- **Indispensables et réussies :** A:1.4–1.7, A:2.1, A:2.4, A:3.1, A:3.3, A:4.1, A:4.3, A:4.5 ; B:1.1, B:2.1, B:2.3, B:3.1/B:3.2, B:4.1–B:4.6 ; C:1.2, C:1.3, C:1.4 p.2, C:1.9 p.2, C:2.1, C:2.2, C:3.1–C:3.4 ; D:1.1 p.2, D:2.1.

## 5. Préconisations de plans/schémas (priorisées ; cahiers des charges dans la demande à l'exécutant)

**P0 — avant débit/traçage/perçage :**
1. Refonte C:1.8 en 2 pages (mur / sol) cotées + tableaux de coordonnées de tous les perçages, légende corrigée.
2. Refonte C:1.4 p.1 et vues de dessus A:1.7/A:4.1 : mezzanine en contour seul, leaders courts, symboles lisibles en N&B.
3. C:1.7 complétée : tableau des 15 pitons (X/Y/Z), vue de dessus du garde-corps, coupe sur lisse/chevrons, tension et support haut définis — ou point d'arrêt V15 explicitement phasé.
4. Fiches atelier cotées EQ-L7 et capots de platines ; plan de perçage 5×30 platines/S1.
5. Fléchage exhaustif P0 sur A:2.1 (FM1/FM2/FM3/Tm6, F1–F15), A:3.3/A:3.4 (Ta/Tp, EQ), B:4.1 p.25 (Tp4b/Tp7a manquants), B:3.1 (fenêtres CL2, entaille FM2), B:4.3 (bac/robinet cotés depuis les chants, PS corrigée).

**P1 — avant montage :**
6. Éclatés cotés par caisson C1–C8 (format B:4.4 tiroir généralisé) avec accès vis par joint et ordre d'assemblage ; éclaté cuisine et nez acier TQ1/PL/capots.
7. Coupes cotées aux endroits de geste : enfilage J6, coiffage M5, insertion J10/E3/E4, étai CL2/J6 cotés avec phases de retrait.
8. Gabarits imprimables à l'échelle 1 (profil J5+J6, fenêtres CL2, entaille M5, nez oblique M8, cuvettes charnières) + gabarit 3 marches avec critère d'acceptation.
9. Tableau des temps de prise/cure et des serre-joints par phase ; barrière provisoire définie dès 7.1 ; seuils d'essai chiffrés plan/corde/marches.
10. Échelle graphique + orientation + légende couleurs/hachures sur chaque fiche ; cotes désignées (quoi × quoi) et jeux cotés sur le dessin, pas seulement en note INFO ; minimum 6 pt pour toute cote.

**P2 — confort/lecture :**
11. Perspective éclatée d'ensemble fléchée en couverture A (remplace la perspective non étiquetée), sommaire visuel des 82 pages, index des pièces → fiches où elles sont fabriquées/posées.
12. Doc D autonome : schéma des zones, date/responsable/phase butoir/case validation par vigilance, annexe imprimable des vigilances réglées.
13. Budget complet V22 incluse ; échappée chiffrée après relevé plafond ; suppression des pages redondantes listées au §4 pour financer ces ajouts à pagination constante.

## 6. Limites

Audit statique en lecture seule : code non exécuté, PDF non régénérés, `check.py` non lancé ; lisibilité jugée sur rendus écran 170–180 dpi, non sur impression A4 réelle (micro-étiquettes 3,8–5,4 pt signalées) ; relevés terrain et prix/disponibilités pris comme exacts ; structure jugée en cohérence et ordres de grandeur, non certifiée. Le détail exhaustif fiche par fiche suit en annexes et constitue la matière de la demande à l'exécutant jointe (`DEMANDE_EXECUTANT_v15.37.md`).

---


---

# Annexe 1 — Cohérence, pas à pas, suivi v15.34


**Périmètre.** Dépôt `righton2/tiny-escalier-gemini`, copie lecture seule `repo-v1537` (commit annoncé 538d98d), comparée à la copie v15.34 `repo` et au rapport précédent `RAPPORT_AUDIT.md` (lu en entier). Aucun code du dépôt exécuté : lecture texte (`grep/sed/diff`), extraction des 4 PDF par `pdftotext` en bac à sable (`txt1537/`), recalculs par scripts indépendants n'important rien du dépôt. Les dessins n'ont pas été contrôlés visuellement ; les cotes graphiques non reprises en texte extrait ne sont pas certifiées.

**Verdict de cette partie.** La v15.37 corrige la quasi-totalité des erreurs documentaires relevées en v15.34 et tranche trois points d'arrêt (capotage V5, finition V22, vis platines). Le modèle géométrique, lui, n'a quasiment pas bougé : aucune cote de pièce n'a changé hors l'allongement des platines. Restent ouverts : le garde-corps V15 et les charnières Ø35 (V26), plus une série de blocages d'exécution du pas à pas qui ne sont pas des erreurs de cote mais des questions d'accès, d'ordre, de séchage et de tolérances. Le dossier est cohérent en chiffres ; il n'est pas encore, en l'état, une séquence de chantier exécutable sans improvisation aux phases 0.1, 4.1, 6.1–7.2, 9.1 et 10.1.

---

## 1. Ce qui a réellement changé dans le modèle (diff texte v15.34 → v15.37)

Diff de `model/model.py` (490 → 494 lignes) : **aucune boîte de pièce modifiée sauf PL1/PL2**, aucun ajout/suppression de pièce (toujours 126 entrées), ossature, fenêtres, évier, garde-corps et fixations inchangés hors les points ci-dessous.

| Changement | Preuve | Effet |
|---|---|---|
| `REVISION` 34 → 37 | `model.py:11` | version v15.37 |
| PL1/PL2 : Z 1740–1990 → **1740–2000** (L 250 → **260**) | `model.py:133-134` ; `gen/ens.py:18` | dépassement au-dessus de M8 : 190 → **200 mm** ; haut à 16 mm sous le plancher mezzanine (2016) |
| Vis platines→S1 : 4×30 Z 1955/1980 → **5×30 Z 1965/1990** | `model.py:356`, `PL_VIS_Z` `model.py:458` | voir §2.5 |
| Capotage V5 : « à décider après chantier » → **2 capots U CP 12 validés** (65×200×15,3, fente 42, joues L 25/15,3, chapeau, R 3, barre arrière 65×30 Z 1840 + 2× 3,5×20/capot) | `model.py:262-268`, assemblage `V5-capot` `model.py:411` | V5 RÉGLÉ ; +4 vis 3,5×20 |
| EQ-L7 : 6× 4×30 indifférenciées → **4× 4×25 (aile horiz.) + 2× 4×30 (aile vert.)**, équerre 40×40×3 L 42 en chute de TQ1 | `model.py:406-407` | voir §2.2 (partiellement défini) |
| `TQ1_VIS_Y_OFF = Π+21,5` ajouté au modèle | `model.py:457` | Y des vis TQ1 enfin source unique |
| V22 finition plan : produit choisi (Resoltech 1010+1014 + Blanchon Révélation-2K, ~104–114 €) | `noyau/DECISIONS.md` D06, B:2.3 p.8, D:1.1 p.2 | V22 RÉGLÉ (hors modèle) |

Hors modèle : B passe de 32 à **33 pages** (fiches par caisson B:4.7 sur 2 pages, p.32–33 — ajout documentaire majeur, voir §5) ; `gen/build.py` fait désormais échouer le build sur étiquettes écartées (`DROPPED_LABELS`, build.py:51,73-75) ; `tools/check.py` ajoute un contrôle textuel des correctifs v15.36–37 (check.py:548-556) et les assertions 5×30/EQ-L7/V5 (check.py:483-489) ; `model/notes.json`, `noyau/DECISIONS_EN_ATTENTE_v15.16.md` et les anciens rapports d'audit texte ont été **supprimés** du dépôt ; fiches Dxx largement réécrites (voir §2.8). Vigilances : 9 RÉGLÉ / 13 À VÉRIFIER / 4 OUVERT → **11 RÉGLÉ / 13 À VÉRIFIER / 2 OUVERT** (V15, V26), concordant entre `vigilances.json`, NOYAU §5 et D:2.1 p.4.

## 2. Suivi constat par constat (rapport v15.34 → v15.37)

### 2.1 Corrigés

- **Fiche A:1.1 fausse** (§3.2 du rapport) : **corrigée**. A p.2 affiche désormais « Largeurs volée 1 / volée 2 : 550 / 450 mm (emprise Y 850) », « Giron M6 et M7 : 187,5 », « Giron utile de M8 (oblique) : 123,8 à 184,5 mm », « Profondeur mezz. (SDB→nez) : 920 (G) / 1230 (D) », « Nez oblique : Y 0→310 (M8 : 0→60,7) · 82,32° », le tout calculé depuis le modèle (`gen/chapters_a.py:190-205`). Subsistent deux scories mineures : « Marches : 8 de 225 mm » (toujours ambigu, la ligne suivante donne la dernière contremarche 230) et la somme des poids par ensemble arrondis au kg (26+6+1+7+7+6+17 = 70 pour un sous-total affiché 69, sans mention « arrondis »).
- **Caisses tiroirs 12 vs 15** (§4.3) : **corrigé**, B:1.1 p.2 « 15 pièces (3×5) » (`gen/chapters_b.py:466`), contrôle ajouté dans check.py. Reste la hauteur « 500×362,7×175 » qui ne vaut que pour CT1/CT2 (CT3 : 145, `model.py:131`) — non corrigée sur cette ligne.
- **Y vis TQ1 contradictoire Π+16,5 vs Π+21,5** (§4.7) : **corrigé et mis au modèle** (`TQ1_VIS_Y_OFF`, model.py:457) ; B:4.2 p.26 « 4× 4×20 (Y=Π+21,5) », B:4.5 p.30 « +21,5 », C:1.4 aligné (`gen/chapters_a.py:948`, `gen/chapters_b.py:1844-1847,2174,2223`) ; check.py vérifie l'absence de « 16.5 ». Recalcul : bande TQ1 de Π+3 à Π+40, axe 21,5, marge 18,5 mm de chaque bord — position mécaniquement saine, 18,5 mm du bord nord de M8.
- **Graduation Z 2025 C:1.8** (§4.8) : **corrigée**, valeur lue dans `MEZZANINE["plancher_z"]` (`gen/fiches.py`, ticks 2030) ; C p.10 « 2030 », plus aucune occurrence « 2025 » dans les 82 pages.
- **Hauteur corde 1022–1351 C:1.7** (§4.4) : **corrigée**, C p.9 « M5 : 1022–1243 » et « M4 : 1522–1576 (≥ 900) », calculées séparément (`gen/chapters_b.py:126-128,168,172`). Recalcul indépendant : pitons toit Z 2147–2476, hauteurs au-dessus de M5 1022–1243, au-dessus de M4 1522–1576 — exact.
- **Capotage platines V5 différé** (§4.1/3.3) : **tranché et avancé** dans la mise en service (phase 10.1, après essai, avant main courante ; C p.23). Capots dimensionnés, visserie comptée, accès aux vis S1 préservé. Réserve d'exécution §4.6.
- **Finition plan V22** (§4.1) : **tranchée** (option A époxy + PU 2K, produits et prix en B:2.3 p.8, D06, D:1.1). Réserve d'exécution §4.2 (masquage des zones de collage, temps de cure).
- **Vis platines 4×30 cisaillement** (§8) : **tranché avant soudure** par passage à 5×30 (voir §2.5).
- **Index web A-GC5 « M4 (Y 821) »** (§4.5) : corrigé, C:1.7 p.9 « M5 (Y 821) + M4 (Y 825) », `live-plan-data.json` v15.37 cohérent (14 brins, 15 pitons, 17,4 m, hMin 1022, hMax 1243, hMaxM4 1576).
- **B:4.6 « F8/F9 derrière CL2 »** (§4.9) : **non corrigé** — `gen/chapters_b.py:2281,2286` dit toujours « F8/F9 derrière CL2 » alors que F9 est à Y 360 (CL2 : Y 250–265). Mineur, mais c'est exactement le type d'anticipation d'accès fausse signalé.
- **Mentions v15.33** (§4.5) : toujours 2 occurrences en A:3.2 p.14, mais désormais datées comme historique (« Fusion joues + Option 1 (v15.33) », « V1, V2 et V4 RÉGLÉS (v15.33) ») — acceptable.
- **Couvertures « *Vn détaillés en D:2.1 »** : toujours vrai seulement pour les ouvertes (D:2.1 p.4 ne liste que 13 À VÉRIFIER + 2 OUVERT, les 11 réglées sont « masquées ») — formulation inchangée, mineur.

### 2.2 Partiellement corrigés

- **EQ-L7 localisation/dimensionnement** (§4.2) : localisation **corrigée** (A:3.3 légende devenue « EQ-L7 (Ta26, L7/Tv6→CL2) », `gen/chapters_b.py:434` ; plus de « L7/AP4 ») et pièce **dimensionnée en longueur** (40×40×3, L 42, X 2–44, chute TQ1 ≥ 106 mm, B:2.2 p.5). Mais le **plan de perçage reste incomplet et géométriquement ambigu** : 4 vis horizontales 4×25 annoncées au seul « Y 197 » (C:2.1 p.15, B:2.2 p.5) sans positions X ni second rang ; or Y 197 est sous L7 (qui finit à Y 205), alors qu'une aile horizontale de 40 mm plaquée contre CL2 (Y 250) s'étendrait de Y 210 à 250, sous Tv6 — les deux lectures sont incompatibles et aucune page ne dessine l'équerre en place avec ses trous (B:4.4/B:4.5 ne la montrent pas, contrairement à ce que la phase 1.3 laisse entendre en renvoyant à B:4.4/B:4.5). Les 2 vis verticales sont données « Z 815–855 » (toute la hauteur d'aile) alors qu'elles doivent traverser Ta26 (Z 837–855, model.py:103) : un seul rang possible vers Z 846, non coté. Enfin « 9 mm prise CL2 11,3 » (C:2.1) est faux en épaisseur : CL2 est en CP peuplier **15** (model.py, pièce CL2) ; 4×30 − 18 (Ta26) − 3 (acier) = 9 mm de prise dans 15 mm, réserve 6 mm — le chiffre de prise est juste, l'épaisseur citée non. **Conclusion : pièce définie en achat, pas encore en perçage.** À coter avant l'atelier 1.3 (perçage Ø4,5 de l'équerre).
- **Panneau plan Articonnex vs LM** (§8) : les PDF et le modèle sont alignés sur l'Articonnex 13058 WBP (B:2.1 p.4, B:2.3 p.7-8, V23), mais les fiches **D05 et D22 décrivent toujours le LM 65508716** (2500×1220, DoP Malvaux, flèches calculées dessus, `noyau/DECISIONS.md:55,89`) sans mention « remplacé par ». Aucune trace écrite du DoP/collage de l'Articonnex ; V23 reste À VÉRIFIER (épaisseur/densité à réception, phase 0.1). Les flèches D05 ne doivent toujours pas être réutilisées pour l'Articonnex.
- **Fiches Dxx périmées** (§6) : **largement réécrites** (D01, D06, D10, D13 linteau→joue pleine, D14, D15 rainure U supprimée, D29 résumé) et suppression de `notes.json` / `DECISIONS_EN_ATTENTE` — progrès réel. Restent périmées : D05/D22 (LM, ci-dessus), D07 (AP2 X 555–600, Tv4 X 573–600, « 85 boîtes »), D03 fiche (vis L2 X 1225 au lieu de 1180), D08 (« étai jusqu'en phase 4d » au lieu d'après 10.1), D11 (Tm6 « non validées », cohérent avec V10 À VÉRIFIER), D21/D23/D25 fiches (ancienne pagination, relecture « à faire » alors que le tableau dit D23 À FAIRE mais D25 FAIT — contradiction interne : le feu vert D25 est donné alors que son prérequis D23 est toujours À FAIRE, `DECISIONS.md:35,37`). NOYAU §3 cite désormais les ouverts (V15, charnières, robinet/poubelle) mais omet D23 et les À VÉRIFIER de phase.
- **Bugs check.py / contrôles** (§7) : partiellement. Ajouts réels : étiquettes écartées = échec build ; contrôle textuel des correctifs 15.36-37 ; assertions PL/EQ-L7/V5. Non traités (lecture statique) : boîtes obliques non englobantes (docstring model.py:5-6 toujours « boîte englobante »), paires admises exemptées sans borne, clé matériau PT/PTa hors contrôle d'épaisseur, chapitre stub sauté sans échec, contrôles conditionnels à l'existence de fichiers, aucun contrôle de `search-index.json`/`live-plan-data.json`/pages réelles des PDF, `REVISION == 37` en dur. Le nouveau contrôle textuel est lui-même fragile (sous-chaînes « 15 pièces (3×5) », « 16.5 » absent) : il verrouille les correctifs passés, pas les chiffres futurs codés en dur.
- **Index web** (§4.5) : édition 15.37, totalPages 82, chapitres et pages exacts (vérifiés un à un contre les PDF, B:4.7 p.32–33 inclus), vigilances 11/13/2. Restent : 129 pièces pour 126 boîtes (EVIER/ROBINET/TRINGLE, non documenté dans le JSON), coordonnées des joues uniques limitées à une zone de gradin.
- **A:4.4 absente** : toujours absente, cohérente partout (sommaire A p.1, index, renvois) ; ressemble toujours à un chapitre manquant. Mineur.

### 2.3 Non corrigés

- **Garde-corps V15** : toujours OUVERT, point d'arrêt avant perçage (C:1.7 p.9, C:3.4 phase 13.1, D:2.1 p.4). Géométrie de corde juste (recalcul §3), mais relevé chevrons, coupe/section lisse haute, référence/charge pitons, tension/arrêt corde, **et protection volée 1 / côté est** restent à trancher. C'est le seul point d'arrêt structurel restant avec les charnières.
- **Charnières Ø35 recouvrement 28** (V26) : toujours POINT D'ARRÊT, « vérif. stock en cours (sinon Salice Série 200 / Blum 71B3550+175H3100) » (B:2.3 p.7, D:1.1 p.2, phase 0.1/2.1). Aucune preuve d'achat/test dans le dossier. Les cotes d'implantation restent cohérentes (embases X 548 dans AP1, jeu 3–4 mm, A:4.5 p.20).
- **CM5 / « CM1–CM8 »** (§4.9) : toujours « CM1–CM8 » partout (A p.3, C:2.2 p.16, phase 2.1 `gen/chapters_b.py:2366`, `gen/lib.py:724`) alors que CM5 n'existe pas (CM1–CM4, CM6–CM8 = 7 pièces ; la phase 1.1 écrit correctement « CM1–CM4, CM6–CM8 »). Risque faible mais réel en atelier 2.1 (chercher une pièce inexistante, ou taquets Ta16/Ta24 attribués à « CM1–CM8 »).
- **Pitons Z 2138** (§4.9) : corrigé en C:1.7 (2147) et D26, mais **subsiste en phase 13.1** (C p.24, `gen/chapters_b.py:2459`) et dans le commentaire modèle (`model.py:177`). Recalcul : premier piton toit X 32 → Z 2147. La page que l'opérateur suit au perçage donne donc encore la mauvaise borne.
- **Visionneuse C:1.7 page** (§4.9) : **non corrigée** — `src/App.tsx:115` mappe toujours `'C:8'` sur C:1.7 et le bouton « Détail C:1.7 » fait `jumpTo('C', 8)` (App.tsx:694), soit la page 8 (coupes C/D), alors que C:1.7 est page 9 (sommaire C p.1, index). App.tsx est inchangé depuis v15.34 (990 lignes, diff vide).
- **--only cassé** (§6) : **non corrigé** — `gen/build.py:4,37` et NOYAU:161 documentent `--only 1.4,4.5`, mais les clés du registre sont `A:1.4`, `A:4.5` (`gen/reg.py:14-17`) ; `run()` chercherait `CH['1.4']`. Le mode test documenté reste inutilisable tel quel.
- **Échappée non documentée** (§3.3) : toujours aucun chiffre d'échappée dans les PDF. Recalcul indicatif inchangé (plafond mur 2870, faîtage 3090 à X 1150, interpolation linéaire faute de profil coté au-dessus de la volée 2) : ≈1745 mm au-dessus de M5 côté mur, ≈1560 au-dessus de M6, ≈1340 au-dessus de M7, ≈1110 au-dessus de M8 à mi-largeur, 840/1060 sur la mezzanine. Le profil exact du plafond au-dessus de M6–M8 n'est toujours pas dans le modèle.
- **Ergonomie escalier raide** (§3.3) : inchangée par construction (montée 225/230, girons 200/187,5/123,8–184,5, pentes 48,4°/50,2°, Blondel 650/637,5, dernier pas 644,5 au mur / 583,8 côté J6). Le gabarit 3 marches est toujours exigé en 0.1 sans dimensions ni critère d'acceptation écrits (voir §4.1).

### 2.4 Régressions / effets de bord des correctifs

- **Platines allongées** : dépassement 200 mm au lieu de 190 au-dessus de M8, dans le passage rampant vers la mezzanine. Le capotage validé compense, mais entre la pose 10.1 et la pose des capots (même phase, après essai) et à chaque démontage, la lame exposée est plus haute. Le haut de platine (2000) n'est qu'à 16 mm du dessous de plancher (2016) : le chapeau de capot (CP 11,3) doit tenir dans ce jeu ou être compté dans les 200 mm — la fiche capot ne dit pas si 65×200×15,3 est hors-tout chapeau compris (voir §4.6).
- **D25 « feu vert »** donné alors que D23 (relecture croisée) reste À FAIRE et que V15/V26 sont ouverts : le tableau de suivi présente le dossier comme final de fabrication, ce que le contenu ne soutient pas encore pour les phases 2.1 (charnières), 12.3 et 13.1.
- Aucune régression de cote détectée : toutes les valeurs recalculées §3 retombent sur les valeurs imprimées.

### 2.5 Vis platines 5×30 : ce que le correctif vaut

Recalcul : vis 5×30 à travers platine 3 mm → 27 mm dans S1 (ép. 35 en Y), réserve 8 mm avant débouchage côté mezzanine — inchangée. Z 1965 = 31 mm du bord bas de S1 (1934), soit 6,2·d ; Z 1990 = 26 mm du haut de S1 (2016) et 10 mm du haut de platine (2000) ; entraxe 25 mm = 5·d. Le passage Ø4→Ø5 augmente la section cisaillée de 56 % et la capacité d'appui dans le bois d'environ 25 % à prise égale : le sens du correctif est bon et il est fait **avant soudure/perçage** (phase 1.3, trous Ø5,5 cotés B:4.5 p.30), comme demandé. Réserves : (1) la mention « EC5 ~345–430 kg » (model.py:356, C:2.1, D:2.1) n'est étayée par aucun calcul dans le dossier — ni densité de S1, ni classe de vis, ni si c'est par vis, par platine ou pour les 4 ; l'ordre de grandeur est plausible pour 4 vis Ø5 en cisaillement simple avec 27 mm de prise, mais ce n'est pas une validation traçable ; (2) le bord haut de platine à 10 mm de l'axe pour un trou Ø5,5 laisse 7,25 mm de matière — acceptable en acier, à confirmer par le soudeur ; (3) avant-trou S1 Ø3,2 « obligatoire » sans profondeur cotée (butée à préciser, risque de traverser les 35 mm vers la mezzanine) ; (4) tête large plate TX25 : le capot de profondeur 15,3 doit loger tête + embout pour le resserrage, non vérifié en coupe cotée.

## 3. Cohérence construction — recalculs indépendants

Tous les chiffres ci-dessous sont recalculés depuis les cotes du modèle relues comme texte ; « imprimé » = valeur lue dans les PDF v15.37 extraits.

| Grandeur | Recalculé | Imprimé | État |
|---|---|---|---|
| Contremarches | 8×225 + 230 = 2030 = dessus mezzanine | A:1.1, A:2.4 | ✓ |
| Giron M8 oblique | 184,5 (X 0) → 154,2 (X 225) → 123,8 (X 450) | A:1.1 « 123,8 à 184,5 », A:2.4 formule | ✓ |
| Blondel / pentes | 650 / 637,5 ; 48,4° / 50,2° ; dernier pas 644,5→583,8 | non imprimés | choix assumé, non documenté en ces termes |
| Largeurs libres | volée 1 : 550, ≈527 entre joues ; volée 2 : 450, ≈430 entre J10 (0–5) et J6 (435–450) | A:1.1 550/450 | ✓ |
| Platines PL1/PL2 | L 260, Z 1740–2000, +200 sur M8, 134 ouverts sous S1 | A:1.1, B:2.2, B:4.5 | ✓ |
| TQ1 | 390 en X, 393,5 réel le long de l'oblique ; vis X 100/190/280/350 à Π+21,5, prise 17, marge 4 | B:4.2, B:4.5 | ✓ |
| Corde GC | 14 brins, 15 pitons, **17,40 m nets**, entraxes bas 85 (M5) / 100 (M4), toit 74–100 | C:1.7, achat 19–20 m | ✓ |
| Main courante | droite ≈595 mm à 50,2° ; achat L 800 | C:1.7 « Ø40 L 800 » sans mention « longueur d'achat » | ⚠ mineur inchangé |
| Vis de sol 5×70 | 23 (5+5+3+3+3+4) | C:1.4, C:2.1 | ✓ |
| Visserie totale | **440 vis + 7 équerres** (5×80:13, 4×40:44, 4×20:16, 5×30:4, 4×50:11, 5×70:23, 4×30:104, 3,5×25:117, 3,5×20:57, 3,5×10:36, 4×25:4, 3,5×16:4) | C:2.1 p.15 total, B:2.3 p.6 (+10 % arrondis corrects) | ✓ (436 en v15.34, +4 capots) |
| Poids | panneaux utiles 59,1 kg (somme B:2.1 : 17,6+17,6+6,5+12,8+4,6) ; ouvrage 69,3 ; +frigo 101,3 | A:1.1, B:2.1, C:3.4 13.2 | ✓ aux arrondis près ; capots (~0,3–0,4 kg) et EQ-L7 hors modèle, non comptés ; Twin « 6,5 kg utile » = avant découpe évier (≈4,9 après) |
| Prix chiffrés | panneaux 336 (91+120+125) + frigo 380 = **716 €** ; V22 +104–114 € hors base | B:2.1, B:2.3 conseil p.8 | ✓ mais base incomplète (sapin, acier, vis, charnières, robinet, poubelle, corde, main courante non chiffrés) |
| Calepinage | 11 fiches B:3.1 (bouleau 1, CP12 4, peuplier 2, marine 3, Twin 1), tasseaux B:3.2 2 p. ; sapin 27×45 : 19 pcs/11,93 m, 18×18 : 46 pcs/11,46 m | B:2.1/B:2.2/B:3.1/B:3.2 | ✓ comptes ; stocks CP12 « 28 pcs / 4/8 plaques », marine « 11 pcs / 3/4 » toujours à mesurer en 0.1 |
| Pages / versions | PDF réels 20+33+25+4 = **82** = manifest = index (82) = README = NOYAU ; v15.37 sur les 82 pages | couvertures, sommaires | ✓ |
| Renvois croisés | 54 références `Doc:Chapitre` extraites des PDF, toutes vers un chapitre existant, aucun chapitre orphelin | — | ✓ |
| Titres sommaires vs index | concordants (B:4.7 p.32, C:1.7 p.9, D:2.1 p.4…) | sommaires p.1 de chaque doc | ✓ |

Incohérences nouvelles ou subsistantes relevées au passage : EQ-L7 « CL2 11,3 » (voir §2.2) ; phase 12.4 « 32mm kg » dans le PDF C p.24 (coquille de génération, le texte source dit « 32 kg », chapters_b.py:2456) ; B:4.7 C8 « Z 1300–2030 » sans rapport avec E5 (1554) ni M8 (1779) ; B:4.7 C5 « 3× 4×40 M5→FM1/Tv3 » ambigu (6 au total, C:3.3 phase 8.1) ; B:4.7 C6 « E3 traverse CL2 (Y 363) » (E3 finit à Y 363, CL2 est à Y 250–265, encoches) ; ordre E4/CM7 contradictoire entre B:4.7 C7 (« Ta3/Ta4/Ta16+E4+CM7 ») et phase 9.1 (« poser CM6 et CM7… glisser E4 ») — voir §4.5. Aucune ne fausse une cote de débit, toutes peuvent faire hésiter au montage.

## 4. Pas à pas (doc C phases 0.1–13.2 + fiches B:4.7) — exécutabilité

Méthode : chaque phase relue dans l'ordre écrit (C:3.1–C:3.4, p.17–25 ; source `gen/chapters_b.py:2351-2462`), accès physique aux vissages/collages vérifié contre les boîtes du modèle. **Blocages concrets**, par phase :

### 4.1 Points d'arrêt et relevés terrain placés trop tard ou mal bornés
- **0.1 « jalon pré-débit bloquant »** exige de « lever les points d'arrêt D:1.1 », relever les chevrons et avoir charnières/robinet/frigo/coulisses « EN MAIN » avant 1.1 (chapters_b.py:2351). Or V15 et V26 sont toujours ouverts et le robinet « à acheter » (D:1.1 p.2) : lu strictement, le chantier ne peut pas commencer ; lu souplement, l'opérateur apprend à ignorer les points d'arrêt. Il faut scinder : bloquant avant débit (stocks mesurés, gabarit, panneau plan, format bouleau), bloquant avant 2.1 (charnières testées), bloquant avant 1.4 (robinet choisi, perçage Ø35), bloquant avant 13.1 (V15). Aujourd'hui seul le dernier est correctement placé (13.1, avant perçage).
- **Relevés terrain après débit** : l'origine, le niveau du sol, l'aplomb du mur et les trous tests d'ossature sont en **3.1, après tout le débit atelier 1.1–1.4**. Le dossier suppose sol de niveau et mur d'aplomb « écart nul » (D02), mais aucune phase pré-débit ne revérifie : nez de mezzanine (Y=0, pente Π), hauteur 2030 aux X des platines, aplomb X=0 sur Y −920→850, niveau Z=0 sous les lisses, position réelle MC1/V1/V3. Si un écart de quelques mm existe, les pièces à jeu nul (ci-dessous) ne rentrent pas et il n'y a aucune procédure de calage/ajustage écrite.
- **Jeux de pose nuls** : M6/M7/M8 X 0–450 (mur→face est J6), M5 X 0–450, E3/E4/E5/CM8 X 5–435 (exact entre J10 et J6), CM6/CM7 X 0–435, Ta1/Ta3/Ta15 X 5–435. Aucun jeu d'insertion n'est coté ; l'épaisseur du cordon MS derrière J10, un défaut d'aplomb de J6 ou du mur de 1–2 mm rendent l'enfilage impossible sans rabotage non prévu. Le seul jeu documenté est celui des tiroirs (13,0/côté) et de PP (3 mm).
- **Gabarit 3 marches** exigé en 0.1 sans plan, dimensions, ni critère (descente, nuit, chargé) : le point ergonomique majeur du projet (§3.3 du rapport précédent) n'a toujours pas de protocole.

### 4.2 Atelier (1.1–2.5) : finitions avant collage, ordre inversé
- **1.4 finition PT avant pose** : découpe évier, perçage robinet, imprégnation époxy et PU 2K en atelier, puis collage D3 du dessous sur L7/Tv4–Tv6 en 5.1. Ni masquage des zones de collage du dessous, ni temps de cure époxy/PU avant manipulation/collage, ni délai de recouvrement ne sont écrits. Si le PU couvre le dessous, l'adhérence D3 en 5.1 est compromise ; si le plan est posé trop tôt, la finition marque. Même question pour PlEv hydrofugé en 1.4 puis collé D4/PU en 12.1.
- **2.3 avant 2.4** : vitrificateur R10 sur M1–M8 (2.3) puis bande de chant thermocollante « AVANT vernis » (2.4) — pour les marches, l'ordre écrit est l'inverse de la consigne, avec fer à chants sur R10 frais. Les lamages/bouchons des phases 7.2/8.1/9.2 traversent ensuite le R10 (retouche prévue, OK).
- **2.1 prémontages** : taquets sur J6/J10/CM à plat, coulisses sur J6/CM3 à plat (2.2), Tp prémontés sur J14n/J12s. Ces saillies (taquets 18 mm, demi-coulisses) sont ensuite à glisser avec J5+J6 en 6.1 (voir 4.4) sans que le chemin d'insertion soit vérifié. « CM1–CM8 » (CM5 inexistant) et Ta16/Ta24 listés en 2.1 alors que 9.1 les pose : prémontage ou pose, les deux pages ne disent pas la même chose pour Ta16 (2.1 sur CM, 9.1 « poser Ta3, Ta4, Ta16 »).
- **1.3 acier** : perçage EQ-L7 Ø4,5 demandé sans plan de perçage (§2.2) ; capots V5 fabriqués sans fiche de débit cotée (seules les cotes d'enveloppe existent, model.py:267) ; soudure TQ1/PL avec trous Ø5,5 déjà percés — ordre perçage/soudure et contrôle d'équerrage PL/TQ1 non écrits (B:4.5 donne le cordon et l'antirouille).

### 4.3 Mur, sol, CL2, cuisine, plan (3.1–5.1)
- **3.3 FPb/FPh au MS avec cales de maintien** : ni durée de prise du MS avant retrait des cales, ni phase de retrait des cales (elles sont dans la penderie, à retirer avant J6 6.1 / PP 11.1, non écrit).
- **3.2 ancrages main courante pré-posés** (A-GC3/A-GC4, tirefonds 6×90) avant lambris, barre posée en 10.1 : aucune phase ne pose ensuite crédence KC6 ni lambris 16 dans le pas à pas (renvoyés au mémo D:1.1 p.3 « après fabrication »), alors que leur ordre par rapport à la main courante, aux équerres EQ1–EQ4 (décaissé 2 mm) et au ressaut KC6/lambris conditionne les découpes. Séquence manquante.
- **4.1 CL2** : « coller D3 et emboîter CL2 sur FM2… ÉTAYER CL2 au sol jusqu'après 10.1 ». Position de l'étai non cotée (dans la penderie ? côté salon ? il doit traverser les phases 6.1 enfilage J6, 8.1 M5, 11.1 PP sans gêner — non démontré) ; chemin d'insertion de CL2 (435×1527, entaille FM2, fenêtres) autour de FM1/FM2/Tm6 déjà vissés non décrit ; temps de prise D3 avant pose Tv6/L7/EQ-L7 sur CL2 non écrit (même phase). Tv6 « D3 + vis » : les vis Tv6→CL2 ne figurent pas dans C:2.1 (seul PT-cad Tv6→PT y est) ; Ta26 n'a pas de fixation propre hors les 2 vis EQ-L7-v.
- **4.1/4.2 ordre L7/AP4** : L7 est vissée en 4.1 « + appui AP4 » alors qu'AP4 n'est posée qu'en 4.2, sous une lisse déjà fixée, dans l'angle SDB (X 0–27, Y −920→−875), vis 4×40 par dessous : faisable avant PT, mais l'ordre écrit est inversé et la hauteur exacte (855) sans calage rend l'insertion à frottement.
- **5.1 plan collé avant volée 1** : « contrôler flèche sous charge simulée C7–C8 » puis coller dans la même phase, sans charge, critère (V17 : « charge d'usage à fixer ») ni remède si la flèche est excessive — le contrôle ne peut pas arrêter l'opération irréversible qu'il précède de quelques lignes. PTa reste sans colle contre M4 absent jusqu'en 7.2 : W1/W2 en biais 17° depuis le dessus de PTa (ellipse de tête ≈27 mm à boucher, D04) après pose de M4, accès et gabarit d'angle seulement « essai sur chute » en 5.1.

### 4.4 J5+J6, montage à blanc, volée 1 (6.1–7.2) — le point le plus fragile
- **6.1 enfilage J5+J6** (1752×772, taquets et demi-coulisses prémontés en 2.1–2.2) « debout depuis le SALON » alors que PT est collé (5.1), CL2 étayée (4.1), PS/FPb/FPh posés (3.3) : les saillies ouest (Ta7/Ta8/Ta12, coulisses) doivent passer CL2 (Y 250–265) et le bord de PT sans accrochage ; le bas de J8 (Z 900) glisse sur le dessus de PT (Z 900) à frottement nul. Aucun schéma d'enfilage, aucun jeu coté. À 2 personnes, pièce de ~6 kg mais encombrante en tiny house : cheminement depuis l'extérieur non traité.
- **Retrait de l'étai J5+J6 en 7.2** « au serrage » de C1–C4, alors que J6 n'est alors tenue que par ses pieds Tp5 et le contact volée 1 ; M5 qui la coiffe n'arrive qu'en 8.1, CM6/CM7 en 9.1. Entre 7.2 et 8.1, la joue pleine de 1,75 m n'a pas de contreventement en X documenté. L'étai devrait rester jusqu'après 8.1 (ou un contreventement provisoire être coté).
- **7.1 montage à blanc complet** M5–M8 « sur appuis provisoires » non définis (quels appuis, quelle hauteur, M8+TQ1/PL présentée contre S1 à Z 1800–2000, travail en hauteur sans barrière — la barrière provisoire n'apparaît qu'en 9.2, la main courante en 10.1, la corde en 13.1 ; D:1.1 exige pourtant « protection provisoire dès montée »). J10/J10h, E3–E5, CM6–CM8 ne sont pas dans la liste du montage à blanc : leur essai est repoussé en 9.1, après collage de M5 (8.1).
- **7.2 collage volée 1 en une phase** : C1–C4 + Tp1–Tp7 + M1–M4 + W1/W2 + baguette, sans temps ouvert de colle, nombre de serre-joints (B:2.4 : ≥4 de 600–1200, insuffisant pour 4 caissons + marches simultanés), ni ordre interne (M3 vissée par dessous depuis la cavité tiroirs, M4 par dessous depuis N4 : faisable avant tiroirs/façades, mais à séquencer avant fermeture par M3/M4 elles-mêmes). Tp1–Tp3/Tp7 « depuis le haut ouvert avant M1/M2 » : correct et bien anticipé (C:1.4 p.6), accès renvoi d'angle testé en 7.1 — bon point du dossier.

### 4.5 M5, volée 2, étagères (8.1–9.2)
- **8.1 enfilage M5** depuis le salon, entaille 15×199,5 autour de J6 : géométriquement cohérent (l'entaille s'ouvre au bord nord, J5 coiffée à Z 1104), mais jeu nul en X (0–450) et vissages Ta12/Ta13 par dessous dans la penderie (hauteur libre sous M5 ≈1104, accès par l'ouverture PP) au renvoi d'angle — à tester en 7.1, ce qui n'est pas dans la liste des tests 7.1 (seuls Ta25 et Tp y sont).
- **9.1 essai J10 « bloquant » trop tard** : J10b/J10/J10h (CP 5 jusqu'à 1,78 m, taquets prémontés à l'arrière) testées après M5 collée ; si flambage ou jeu, aucun remède écrit (renfort, remplacement) et la pièce doit s'insérer entre mur, FM2, CL2 et M5/M8 avec cordon MS — chemin non décrit. Cet essai devrait être en 7.1 (montage à blanc) ou en atelier 2.1.
- **E3/E4 insertion** : E4 « glissée à travers CL2 » après pose de CM7 (phase 9.1) est physiquement bloquée côté sud par CM7 (Y 363–375, Z 1125–1554) ; l'insertion réelle ne peut se faire que par le haut, avant M7 (9.2), entre J10 et J6 à jeu nul — B:4.7 C7 donne d'ailleurs l'ordre inverse (E4 avant CM7). E3 de même par le haut avant M6. Le geste réel n'est écrit nulle part.
- **9.2 barrière provisoire** : ni type, ni ancrage, ni hauteur ; posée après M6/M7, elle ne protège ni les phases 7.1–9.1 ni la volée 1/est, qui restent ouvertes jusqu'à nouvel ordre (V15). Travail en hauteur sur M6/M7 (Z 1350/1575) pour visser Ta11/Ta23/Ta24 par dessous et Tm6 par dessus : position de l'opérateur (échelle ? sur M5 ?) non traitée ; B:2.4 ne liste ni échelle ni escabeau.

### 4.6 Nez acier, aménagements, réception (10.1–13.2)
- **10.1 M8/S1** : ensemble M8+TQ1+PL (~2,6 kg) à présenter à Z 1779–2000, avant-trous Ø3,2 dans S1 à Z 1965/1990 et serrage TX25, opérateur nécessairement sur M7 ou une échelle, sans protection cotée. Profondeur d'avant-trou non cotée (§2.5). Séchage 24 h → retrait étai CL2 → essai → capots → main courante : l'ordre est bon, mais les capots (fabriqués en 1.3 sans fiche cotée) doivent s'enfiler sur des platines de 200 mm avec barre arrière à Z 1840 vissée 3,5×20 dans des joues de 11,3 — geste et jeu non décrits, chapeau vs jeu de 16 mm sous plancher non vérifié (§2.4).
- **11.1 tiroirs/penderie** : façades vissées depuis l'intérieur des caisses (faisable), réglage des coulisses dont les demi-parties mur ont été posées à plat en 2.2 sur J6/CM3 avant montage — tolérance cumulée J6/CM3/caisses non traitée, aucun réglage vertical coté. Tringle : phase 11.1 « vis 3,5×16 côté J6 », modèle « supports suspendus sous M5 ou brides » (model.py TRINGLE) : fixation côté mur/FM1 non tranchée.
- **12.1–12.3 cuisine** : ordre global sain (JEv avant frigo, BTv/FAP2 avant frigo 12.4, FTk fermé après test plomberie 12.2). Points faibles : Ta27/Ta28 + PlEv vissages sous plancher Z 55 au renvoi d'angle non anticipé ; poubelle coulissante jamais posée explicitement (rails en 12.1, PEv en 12.3) ; charnières PEv en 12.3 alors que le point d'arrêt est « avant 2.1 » — si la vérification stock échoue, le tasseau-support de repli n'est pas dessiné et PEv/JEv/AP1 sont déjà débités.
- **12.4 frigo** : glissement dans une niche de 600 pour 595 (jeu 5 côté AP1, **0 côté CL2**, A:1.1) avec BTv/FAP2 déjà posés : faisable en ligne droite depuis l'est, mais BFr1/BFr2 à visser ensuite dans le retrait socle (80–100 mm de profondeur, vis verticales 4×40 au sol) : accès de la visseuse sous la porte (bas de porte 164–244) non démontré, positions de vis non cotées.
- **13.1 corde** : point d'arrêt correctement placé avant perçage, mais pitons toit à Z 2147–2476 (phase écrite 2138–2476) à poser en hauteur au-dessus du décroché, écrous des pitons traversants M4 à serrer par dessous dans la cavité N4/tiroirs déjà aménagée (11.1) — accès possible mais non décrit ; essai traction sans charge ni déplacement admis (CRITERES_ESSAIS : « à fixer »).
- **Essais** : marches 120 kg en 10.1, puis étape « Essais » répétée après 13.2 (C p.24) avec fiche imprimable p.25 : ordre ambigu pour plan et corde, critères plan/corde toujours « à fixer ». La fiche d'essai est en revanche un vrai progrès documentaire.
- **Outillage/consommables** (B:2.4 p.9, B:2.3) : renvoi d'angle, Forstner Ø35 distincte de la cloche, détecteur, comparateur, charge 120 kg, EPI — bien listés. Manquent : échelle/escabeau et barrière provisoire (type), étai CL2 coté (B:2.3 prévoit 2 barres 1,6–1,8 m, B:2.4 ne cite que l'étai J6), serre-joints en nombre suffisant pour 7.2, butée de profondeur pour avant-trous S1 et Ta-J, gabarit d'angle W1/W2 et de nez oblique, cales de niveau sol/mur, second jeu de cales FP. Consommables : quantités de colle D3 (500 ml) plausibles mais sans calcul ; temps de prise MS/D3/PU/époxy absents partout sauf « 24 h » en 10.1 et « séchage complet » en 2.5.

### 4.7 Sécurité chantier (synthèse)
Protection provisoire exigée « dès montée » (D:1.1) mais introduite en 9.2 sans définition ; volée 1 et côté est ouverts en permanence (V15) ; main courante seulement en 10.1, corde en 13.1 ; travail en hauteur (7.1, 9.2, 10.1, 13.1) sans moyen d'accès listé ; platines saillantes 200 mm entre 10.1 et pose des capots ; essai 120 kg au nez de marches à 50° avec 2e personne « conseillée ». Le dossier signale ces points honnêtement ; il ne les résout pas en procédure.

## 5. Préconisations documentaires (construction / pas à pas), priorisées

**P1 — avant débit (une révision)**
1. Scinder le jalon 0.1 en points d'arrêt datés par phase (débit / 2.1 charnières / 1.4 robinet / 13.1 V15) et ajouter le relevé terrain pré-débit (nez Π, 2030, aplomb, niveau, MC1/V1/V3) avec tolérances d'acceptation et procédure de calage si écart.
2. Coter les jeux de pose (ou le rabotage d'ajustage) pour toutes les pièces à jeu nul X 0–450 / 5–435, et le gabarit 3 marches (plan + critère descente/nuit/chargé).
3. Fiche atelier EQ-L7 (plan de perçage coté X/Y/Z, orientation des ailes, correction « CL2 15 ») et fiche capots V5 (débit coté, chapeau compris, geste de pose/démontage) ; profondeur d'avant-trou S1 Ø3,2 avec butée ; note de calcul ou validation soudeur pour les 5×30 (densité S1, par vis/platine/total).
4. Corrections rapides : pitons 2138→2147 en 13.1 et model.py:177, « CM1–CM4, CM6–CM8 » partout, F8/F9 B:4.6, hauteur CT3 en B:1.1, « 32mm kg », visionneuse C:1.7 page 9, `--only A:1.4,A:4.5` dans la doc (ou normalisation dans build.py), D05/D22/D07 marquées « remplacé par », D23/D25 cohérence.

**P2 — avant montage (séquence)**
5. Réécrire les phases critiques en gestes : chemins d'enfilage J5+J6 (6.1), M5 (8.1), J10 (déplacer l'essai en 7.1), E3/E4 par le haut (trancher l'ordre B:4.7 vs 9.1), position cotée des étais CL2 et J6 (maintenir l'étai J6 jusqu'après 8.1), retrait des cales FP, séquence crédence/lambris vs main courante.
6. Tableau des temps de prise (D3, MS, PU, époxy, PU 2K, R10, vernis) avec délais avant manipulation, collage suivant et mise en charge ; masquage des zones de collage PT/PlEv ; inverser 2.3/2.4 pour les marches.
7. Barrière provisoire définie (type, ancrage, dès 7.1, volée 1/est incluses ou décision écrite contraire), moyen d'accès en hauteur listé en B:2.4, serre-joints quantifiés pour 7.2.

**P3 — qualité documentaire**
8. Étendre les fiches B:4.7 (excellent ajout) : coupe cotée par caisson avec jeux, ordre interne de collage et accès vis par joint ; ajouter éclatés cuisine (12.1–12.4) et nez acier (10.1) au même format.
9. Gabarits à fournir en annexe imprimable : nez oblique Π, perçage TQ1/PL/EQ-L7, angle W1/W2 17°, positions F1–F15 et vis de sol (C:1.8 existe, à compléter par les tolérances).
10. Tableau de contrôle par phase (cotes à vérifier avant fermeture : aplomb J6/CL2, niveau M4=PTa, diagonales caisses, jeu tiroirs, flèche Tv4 avec charge et critère chiffrés) reprenant la fiche d'essai C:3.4 p.25 en amont ; critères plan/corde fixés avant 5.1/13.1.
11. Chiffrer le reste à acheter (V22 inclus dans le total, charnières, robinet, poubelle, corde/pitons, main courante, sapin/vis) pour un budget complet, et documenter l'échappée réelle après relevé du profil plafond volée 2.

## 6. Limites
Lecture seule, aucun code du dépôt exécuté : check.py et build non lancés, PDF non régénérés, dessins non vus (seul le texte extrait est contrôlé). Les accès physiques sont déduits des boîtes du modèle, pas d'un montage réel. Aucune certification structurelle : les ordres de grandeur du rapport v15.34 restent valables, le modèle géométrique n'ayant pas changé.


---

# Annexe 2 — Document A : utilité et fléchage fiche par fiche


**Périmètre.** « Escalier Tiny - A Plans et légendes v15.37.pdf », 20 pages, copie lecture seule `repo-v1537` (commit annoncé 538d98d). Aucun code du dépôt exécuté, aucun git dans le dépôt, PNG de `public/pdf-pages` non lus. Les 20 pages ont été rendues à 180 dpi par `pdftoppm` via `/opt/hatch/bin/run-sandboxed` dans `~/workspace/tiny-escalier-audit/rendus1537/A/` (page-01 à page-20) et **toutes lues visuellement** ; texte extrait par `pdftotext -layout` en sandbox dans le même dossier. Croisement avec `model/model.py` (dict `PIECES`, boîtes X/Y/Z, `OSSATURE`, `GARDE_CORPS`, `EVIER`, fixations) et lecture texte de `gen/chapters_a.py` (A:1.1–A:2.4 ; A:3.x/A:4.x sont définis dans `gen/chapters_b.py`, vérifié par recherche textuelle). Contexte : `RAPPORT_AUDIT.md` v15.34.

**Convention.** (a) = indispensable construction : pièce à fabriquer/poser, fixation, cote, jeu, point d'arrêt, élément dont l'absence/ambiguïté peut faire couper, percer ou poser faux. (b) = utile compréhension. « Non nommé » = visible mais sans flèche/code sur la fiche, ou seulement dans une légende générique (M1–M8, CM1–CM8, E*, Ta*…) sans identification individuelle, ou nommé dans le texte INFO mais pas pointé sur le dessin. « Absent » = devrait apparaître d'après ses coordonnées modèle dans cette projection, mais n'est ni dessiné ni signalé comme caché.

## 0. Constats transversaux (valent pour presque toutes les fiches)

1. **Aucune échelle graphique, aucun nord** sur aucune page. Le trièdre X/Y/Z est présent (bien), mais sans échelle on ne peut pas mesurer sur impression A4/A3 ni vérifier un agrandissement. (a) pour les fiches de traçage (A:1.7, A:2.1, A:2.3, A:2.4, A:3.3, A:4.3) : ajouter barre d'échelle 0–500 mm et mention du format d'impression visé.
2. **Légendes génériques trompeuses** : « CM1–CM8 » partout alors que **CM5 n'existe pas** (modèle : CM1–CM4, CM6–CM8) ; « M1–M8 », « T1–T3 », « E* : étagères et planchers », « Ta* : taquets de maintien » masquent l'identité individuelle. Un fabricant ne peut pas savoir quelle contremarche/taquet il regarde. (a)
3. **Zones de contrôle présentées comme des pièces** : J5, J7, J8, J9 sont des zones de la joue unique J5+J6, mais fléchées et légendées au même niveau que J6/J14n/J12s, avec la mention discrète « repère contrôlé ». Risque réel de débiter J5/J7/J8/J9 en plus de J6. (a) — les dessiner en pointillé de zone, jamais en trait de pièce, et écrire « zone, ne pas débiter ».
4. **Couleurs/hachures sans légende systématique** : orange = ossature, bleu = fenêtres, bleu pâle = évier/robinet, violet = BFr1/BFr2, hachures diagonales = mezzanine, croisillons = sapin Tv, pointillés sable = lambris, points cyan = crédence KC6, brun = taquets E3–E5 (A:3.2), rouge = nez (A:2.4). L'explication, quand elle existe, est en italique minuscule en bas de légende, incomplète (ex. A:3.2 brun non expliqué ; A:1.4 hachure du bas L5/LM non expliquée ; A:3.1 même hachure diagonale pour CT1–CT3 **et** FRIGO). (a/b)
5. **Flèches à point terminal ambiguës** : le point tombe souvent dans une face voisine ou dans le vide (voir A:1.3 MC1/MC2, A:1.4 PT sur PP, A:1.5 AP1 sur PEv, A:4.1/A:4.2 éventails AP1–AP4). En projection orthogonale, toutes les pièces superposées en profondeur sont dessinées pleines sans hiérarchie visible/caché : on ne sait pas ce qui est devant, derrière, ou coupé. (a)
6. **Fixations presque jamais fléchées dans le doc A** : vis F1–F15, vis de sol 5×70, EQ1–EQ4, EQ-L7, vis TQ1/PL, W1/W2, paumelles PP, coulisses tiroirs, pitons de corde, ancrages main courante. Le doc A est « plans et légendes » : si les fixations sont renvoyées aux docs B/C, il faut l'écrire sur chaque fiche (« fixations : C:… ») plutôt que laisser croire que le dessin est complet. (a)
7. **Texte de légende petit** : lisible à 180 dpi à l'écran, limite en impression A4 (légendes ~6 pt, notes italiques plus petites). Plusieurs cotes verticales tournées et étiquettes d'axe se chevauchent (A:4.1 bas de la vue de dessus : « 45mm / 435mm / 600mm / 150mm » sur les graduations X).
8. **Numérotation** : A:4.4 absent du sommaire (saut A:4.3 → A:4.5) : ressemble à une fiche manquante. Le sommaire ne le signale pas. (b)

## 1. Tableau d'utilité page par page

| p. | Fiche | Vues/schémas | Utilité | Doublons / justification |
|---|---|---|---|---|
| 1 | Couverture | Perspective SE non annotée + sommaire + repères | Utile compréhension | Doublon quasi intégral de A:1.2 sans ses étiquettes ; sommaire et repères indispensables, image décorative |
| 2 | A:1.1 Fiche de l'ouvrage | Aucun dessin ; 4 tableaux | Utile compréhension | Synthèse chiffrée unique ; ne sert pas à fabriquer ; chiffres corrigés depuis v15.34 mais voir §2 |
| 3 | A:1.2 Perspective SE | Perspective salon annotée | Utile compréhension | Vue d'ensemble la plus lisible ; doublon partiel couverture + A:1.4 |
| 4 | A:1.3 Perspective NE | Perspective cuisine annotée | Utile compréhension | Seule vue montrant E3–E5/J10/CL2 en 3D ; doublon partiel A:1.6 |
| 5 | A:1.4 Vue SUD | Façade salon X-Z cotée | **Indispensable fabrication** | Façade PP/T1–T3/N4/J12s ; mais superposition de profondeur trompeuse |
| 6 | A:1.5 Vue EST | Profil Y-Z + ossature + fenêtres | **Indispensable fabrication** | Seul profil complet volées+cuisine+fenêtres ; très dense, superposition X |
| 7 | A:1.6 Vue NORD | Façade cuisine −X-Z | **Indispensable fabrication** | Seule façade J14n + meuble évier + E3–E5 de face |
| 8 | A:1.7 Vue de DESSUS | Plan X-Y, Z des marches | **Indispensable fabrication** | Emprise et girons ; mezzanine hachurée écrase la moitié nord |
| 9 | A:2.1 Élévation ossature | Élévation Y-Z mur gauche + parements | **Indispensable fabrication** | Support de toutes les fixations murales ; mais F1–F15 absents |
| 10 | A:2.2 Tableau ossature | Tableau seul, page à moitié vide | **Redondant** | Recopie la légende A:2.1 + cotes d'axes A:2.1 ; utile comme référence chiffrée seulement |
| 11 | A:2.3 Coupe E Z 1500 | Plan horizontal | **Confus-trompeur** en l'état | Intention utile (montants/fenêtres en plan) mais dessin illisible : fantômes non nommés |
| 12 | A:2.4 Nez oblique | Plan zoom + tableau giron M8 | **Indispensable fabrication** | Fiche de traçage du nez ; la meilleure du document |
| 13 | A:3.1 Penderie et tiroirs | 2 coupes verticales X 100 / X 580 | **Indispensable fabrication** | Seules coupes penderie/tringle/CT ; densité extrême |
| 14 | A:3.2 Niche N4 et E3–E5 | Vue SUD partielle + coupe E3–E5 + tableau N4 | Utile compréhension | Moitié gauche = extrait de A:1.4 ; coupe E3–E5 utile mais taquets non identifiés |
| 15 | A:3.3 Renforts sapin dessus | Plan X-Y sapin seul | **Indispensable fabrication** | Seul plan d'ensemble L/FM/Tv/AP ; superposition Z non hiérarchisée |
| 16 | A:3.4 Renforts perspective SE | Perspective sapin + platines | Utile compréhension, partiellement redondant | Aide à situer en 3D ce que A:3.3 donne en plan ; nombreux taquets flottants non nommés |
| 17 | A:4.1 Plan de travail et appuis | Dessus + vue EST cuisine | **Indispensable fabrication** | Appuis PT et jeux frigo ; doublon partiel A:4.2 (EST) et A:4.3 (dessus évier) |
| 18 | A:4.2 Cadre et meuble évier | Vue EST + perspective NE | Utile, partiellement redondant | EST ≈ A:4.1 EST ; perspective apporte JEv/FTk/PlEv en 3D |
| 19 | A:4.3 Évier et robinet | Dessus + coupe Y −661,5 | **Indispensable fabrication** | Fiche de découpe PT ; claire |
| 20 | A:4.5 Porte PEv, charnières, poubelle | Coupe horiz. + coupe vert. + zoom charnière + perspective | **Indispensable fabrication** | Détail quincaillerie unique ; 4 vues denses mais ciblées |

**Pages redondantes/inutiles au sens strict : aucune page totalement inutile**, mais A:2.2 est redondante (fusionnable dans A:2.1), la perspective de couverture est un doublon non annoté de A:1.2, A:3.4 et A:4.2 sont des doublons partiels de compréhension (à conserver seulement si leurs fléchages sont complétés), et A:2.3 est à refaire ou à supprimer.

## 2. Fléchage / légende fiche par fiche

### p.1 — Couverture
- (a) **Aucun élément de la perspective n'est nommé** : corde tissée A-GC5 et ses pitons, **main courante M-Cr dessinée comme un gros trait noir diagonal** qui sort du cadre sans explication (on dirait une rature), mezzanine hachurée, S1, PL1/PL2/TQ1 (cachés), M1–M8, PP, T1–T3, J12s, PT/évier/robinet, FRIGO/PEv, Fen-S/Fen-C, ossature orange. Si l'image reste, légende minimale ou renvoi « vue annotée A:1.2 ».
- (a) Cartouche « L 850 × P 1250 × H 2030 » et cotes 850/1250/2030 : 850 est l'emprise Y (face sud), pas une largeur d'escalier (550/450) ; L/P inversés par rapport à X 1250 / Y 850. Trompeur dès la couverture.
- (b) A:4.4 manquant non signalé ; « *Vn détaillés en D:2.1 » alors que D:2.1 ne détaille que les vigilances ouvertes (déjà noté v15.34).
- Lisibilité : bonne. À ajouter : échelle, « perspective sans cotes — voir A:1.2 ».

### p.2 — A:1.1 Fiche de l'ouvrage
- (a) **Aucun schéma** : les caissons C1–C8, volées, plate-forme M5 ne sont localisés nulle part sur la fiche de synthèse. Ajouter un mini-plan X-Y + profil avec C1–C8, M1–M8, PP, T1–T3, N4, frigo/PT.
- (a) « Marches : 8 de 225 mm » ambigu (8 marches, 9 contremarches dont dernière 230 — la ligne suivante le dit, mais la première se lit comme 8×225). Écrire « 8 marches ; montée 225, dernière 230 ».
- (a) « Nez oblique … 82,32° » sans dire que c'est le complément de 7,68° par rapport à Y ; à côté de « Y = 0,1348·X » on attend 7,68°. Source de confusion de traçage.
- (b) Poids par ensemble arrondis au kg : 26+6+1+7+7+6+17 = 70 ≠ sous-total 69 affiché (arrondis non signalés, déjà noté v15.34, toujours présent). « Niches (niche N4 et cloison CM6) » : CM6 n'est pas une niche. « 126 boîtes » sans rappeler que ce ne sont pas 126 pièces physiques (zones J, enveloppes FRIGO/CT).
- (b) Colonnes h/l/p des caissons : l'orientation l/p s'inverse entre volée 1 (l 550 = Y, p 200 = X) et volée 2 (l 187,5 = Y, p 450 = X) sans le dire.
- Progrès v15.37 à saluer : largeurs 550/450, giron M8 123,8–184,5, nez Y 0→310, jeu frigo 5/0 sont désormais corrects (erreurs v15.34 corrigées).

### p.3 — A:1.2 Perspective sud-est
Bien fléché dans l'ensemble (M2–M8, CM1–CM4/CM6–CM8, T1–T3, PP, N4, J5/J6, J12s, PT/PTa/BTv/FAP2/PEv/Plth/FRIGO/EVIER/ROBINET, TQ1/PL1/PL2, S1/R1, V1/V3/TR1, Fen-S/Fen-C, A-GC3/A-GC4/A-GC5, M-Cr, Butée, FM3).
- (a) **M1 non étiquetée** (seule CM1 l'est, en bas à droite) alors que M2–M8 le sont.
- (a) Pitons de corde : ni les 7 pitons marches M4/M5 ni les 8 pitons toit ne sont pointés ; la lisse d'ancrage au décroché du toit n'est pas dessinée/nommée ; le toit lui-même est absent (les brins partent dans le vide vers TR1/V1). Point d'arrêt V15 non signalé sur la fiche.
- (a) Capots U des platines PL1/PL2 absents du dessin et de la légende (V5 annoncé réglé en A:1.1).
- (a) Éléments présents mais cachés non signalés comme tels : J14n, CL2, E3–E5, FM1/FM2/Tm6, L1–L5/LM/L7, Tv1–Tv6, AP1–AP4, Ta/Tp, PS/FPb/FPh, tringle. La légende ne dit pas « pièces cachées non montrées ».
- (b) Ossature incomplète : MC1/MC2, TR2–TR8, LB visibles en orange mais non nommés ; pare-vapeur, lambris, crédence KC6 absents sans mention.
- (b) « CM1–CM8 » en légende (CM5 inexistant) ; Butée = minuscule baguette brune, flèche quasi invisible entre PTa et M4 ; J5 (zone) fléchée comme une pièce.
- Lisibilité : bonne ; grappe M4/J5/Butée/PTa/FAP2 serrée mais déchiffrable.

### p.4 — A:1.3 Perspective nord-est
- (a) **MC1 et MC2 : les flèches aboutissent dans le vide**, à droite des montants orange, points flottants sur fond blanc. Erreur de fléchage franche.
- (a) E3/E4/E5 étiquetées sur le dessin mais légende « E* » générique ; taquets Ta1–Ta6/Ta17/Ta18 sous E3–E5 non dessinés/nommés ; fenêtres de CL2 (2×360) non visibles comme ouvertures (CL2 pleine en perspective).
- (a) AP1/AP2 cachés derrière FRIGO/PEv non signalés ; Tv4/Tv5/Tv6, EQ-L7/Ta26, équerres AP absents ; L7 fléchée sur le coin du plan, ambigu avec PT.
- (a) Corde : pitons toit/marches non pointés ; **ligne pointillée brune en haut à gauche** (décroché du toit ?) non légendée ; capots PL absents.
- (b) CM6/CM7 non étiquetées (CM8 seule) ; FM1/FM3/Tm6, L/Ta/Tp, PP/T1–T3 (hors champ/cachés) non signalés ; J9 zone présentée comme pièce ; pare-vapeur/lambris/crédence absents.
- Lisibilité : mezzanine hachurée translucide recouvre M8/E5/TQ1/PL : la zone la plus critique (platines) est la moins lisible.

### p.5 — A:1.4 Vue SUD
- (a) **PT fléché par un point au milieu de PP** : en vue SUD, PT (Y −920→250) est derrière PP (Y 835–850) ; le dessin le fait lire comme un élément de la porte de penderie. Même problème : CM6/CM7/CM8 étiquetées sur la face de J6 alors qu'elles sont derrière elle (Y 551/364/176) ; M5–M8 réduites à des traits sans dire qu'on voit J6 de face.
- (a) Paumelles de PP : 3 petits rectangles noirs sur FM3, non fléchés sur le dessin (seulement INFO) ; jeu 3 mm PP/FM3 non coté ; tringle, PS/PSb, FPb/FPh, Tv3 derrière PP absents non signalés.
- (a) Corde coupée en haut du cadre : pitons toit, lisse, décroché absents ; **main courante volée 2 (X 60) absente** alors qu'elle devrait se projeter devant CM6–CM8 ; pitons M4/M5 non pointés individuellement.
- (a) Cotes 418 mm et 384,7 mm en bas sans désignation (largeur PP ? façades T ?) ; 1071 mm = hauteur PP non nommée sur la cote.
- (b) CM1–CM3, E2, Tv1/Tv2, Ta/Tp, L1–L4, FRIGO/PEv/évier (derrière) absents ; Fen-S/ossature réduits à « mur vu par la tranche » en INFO, FM3 bande noire non distinguée de LM/L5 hachurés au sol ; J5 zone.
- Lisibilité : grappe M4/J5/Butée/PTa/CM4 au centre, flèches courtes ambiguës ; grande zone vide à droite (X > 1250) gaspillée alors que la grappe est serrée.

### p.6 — A:1.5 Vue EST
Fiche la plus dense ; superposition de toutes les profondeurs X.
- (a) **AP1 fléché sur la face de PEv** (AP1 est derrière, X 540–585) ; MC1/MC2 étiquettes sans flèche ; grappe V1/M-Cr/TR1 en haut à gauche : 3 flèches quasi horizontales qui se croisent, M-Cr = trait noir tronqué.
- (a) PL1 absente (PL2 seule, logique en projection mais non dit : « PL1 cachée derrière PL2 ») ; TQ1 réduit à un petit motif quadrillé sous M8 non expliqué ; capots absents.
- (a) Corde réduite à **un trait vertical bleu** le long de V3 : le tissage en V, les pitons M4/M5 et toit, la lisse ne sont ni dessinés ni cotés ; hauteur de corde non cotée.
- (a) Tout l'intérieur est caché sans être signalé : CL2 et ses fenêtres, E3–E5, CM6–CM8, J10/J10b/J10h, FM1/FM2/FM3/Tm6, Ta/Tp, L, Tv1–Tv3/Tv5/Tv6, PP/T1–T3/CT (les traits M1–M3 à gauche pointent en fait sur les façades/caisses), PS/FP, tringle.
- (a) Jeux frigo (64 sous PT, 19 sous Tv4, 5/0 latéraux) non cotés sur cette fiche pourtant profil de la cuisine ; échappée au-dessus de M6–M8 non cotée ; décroché du toit absent (cadre coupé à Z ~2200).
- (b) J5/J6 : J5 zone étiquetée en plein dans la joue ; Butée/PTa/FAP2 grappe ; BFr1/BFr2 violets au sol sans cote Y sur le dessin ; Fen-S cote 555×473 et Fen-C 720×514 sans dire ouverture vs menuiserie.
- Lisibilité : étiquettes M1–M8 à gauche reliées par de longs traits horizontaux traversant tout le dessin ; confusion M4 (point sur J5) / M5.

### p.7 — A:1.6 Vue NORD
- (a) **Éventail PEv/AP4/JEv/AP3** : 4 flèches aboutissent sur les mêmes bandes verticales hachurées à droite ; impossible de distinguer AP3 (X 540–585) de JEv (Y −382→−377) et FTk en projection.
- (a) Fenêtres CL2 : étiquette « CL2 2×360 » posée dans un rectangle plein ; les 2 ouvertures 360 ne sont pas dessinées comme vides, leurs cotes Z (1110–1314, 1332–1524) absentes.
- (a) Ta1–Ta6/Ta17/Ta18 cités en INFO mais non dessinés/fléchés ; FM2 caché derrière J10b non signalé ; E3/E4/E5 traits fins, leurs taquets et encoches CL2 absents.
- (a) M5/M6/M7 non étiquetées (cachées derrière CM8/CL2/E) sans mention ; CM6 absente, CM7 fléchée dans le vide relatif sous E3 ; corde coupée en haut, pitons absents ; capots PL absents ; TQ1 motif quadrillé non expliqué.
- (a) Mur à droite mais **aucune ossature ni fenêtre dessinée** (Fen-C devrait se projeter derrière E3–E5/PT) ; pare-vapeur/crédence/lambris absents ; FRIGO caché derrière PEv/FTk non signalé.
- (b) PT/L7/Tv4/J10b grappe de 4 flèches sur 45 mm de hauteur ; ROBINET point sur le trait vertical sans bec ; PlEv/Plth traits au sol peu distingués.
- Lisibilité : moitié gauche (J14n/M1–M4) claire ; moitié droite saturée.

### p.8 — A:1.7 Vue de DESSUS
- (a) **La mezzanine hachurée recouvre PT, évier, frigo** : les flèches FRIGO/PT/PL1/TQ1/PL2/S1 traversent les hachures et aboutissent sur des points indiscernables ; PL1/PL2/TQ1 en tirets sous M8 quasi invisibles. C'est la fiche d'emprise : elle doit montrer le sol, pas être masquée par le plafond.
- (a) **Pitons de corde M4/M5 absents** (ils sont sur les marches, en plan ils ont des X/Y précis du modèle) ; main courante absente ; capots PL absents.
- (a) Entaille M5 pour J6 (15×199,5) : bande blanche le long de M5/M4 non nommée ; J6/J14n/J12s/CL2/CM/PP/T1–T3/E2–E5/FM/L/Ta/Tp sous les marches absents sans mention « cachés sous marches ».
- (a) Cote 150 mm en haut (X 450→600 ?) et 50 mm (PTa) sans désignation ; giron utile M8 coté 184,5 à gauche seulement, 123,8 seulement dans le sous-titre, pas de cote à X 450.
- (b) L7 étiquette sans flèche claire (ligne horizontale en haut) ; mur gauche, Fen-C/Fen-S, ossature, pare-vapeur absents ; AP1–AP4/Tv4/Tv6 sous PT absents ; Butée bande brune fléchée mais W1/W2 absentes.
- Lisibilité : axes Y inversés bien signalés (−Y en haut) ; mais hachures diagonales sur fond gris = contraste faible pour l'évier bleu pâle.

### p.9 — A:2.1 Élévation de l'ossature
- (a) **Points de fixation F1–F15 absents** : ni FM1/FM2/FM3/Tm6, ni les vis dans V1/TR2/TR3/V3 ne sont dessinés, alors que c'est la raison d'être de l'élévation. Idem vis L7 dans MC1, ancrages main courante A-GC3/A-GC4, pitons toit de la corde.
- (a) « Gabarit escalier M4–M8 & PT » en pointillés : 4 petits rectangles pointillés quasi invisibles au centre, non étiquetés individuellement (quel rectangle = quelle marche ?) ; PT fléché par un long trait pointillé aboutissant dans le vide sous KC6.
- (a) Flèches du haut ambiguës : V1 (long trait vers le montant central), V2, MC1/MC2 à droite sur le même montant ; on ne sait pas quel montant est MC1 vs MC2 sans A:2.2.
- (b) Pare-vapeur absent (pourtant FPb/FPh et « 0 vis X 0 » en dépendent) ; lambris sable à points recouvre presque tout le mur et noie l'ossature orange ; crédence KC6 cyan à points + « ressaut 11 mm » rouge minuscule ; décroché du toit/plafond : simple ligne Z 2870, faîtage 3090 absent ; ouvrants Fen-C/Fen-S, sens d'ouverture absents ; S1 petit rectangle hachuré, Mezz./R1 flèches confondues.
- Lisibilité : cotes Z à gauche serrées (2180/2145/2110/2060/1980, 1771/1730/1695) ; graduations Y en bas chevauchées (873/838, 435/400, −160/−195, −915/−950).

### p.10 — A:2.2 Tableau de l'ossature
- (a) Aucun schéma : impossible de situer LB/V/TR/MC sans A:2.1 ; rôles vides pour V2, TR1, TR4–TR8, Fen-C/Fen-S ; section en X absente pour la plupart des traverses (35 en Z seulement) alors que la prise des vis 5×80 en dépend.
- (a) S1 « Y suit nez oblique (0 → 169 mm) » : 169 correspond à X 1250, non dit ; le nez va à 310 à X 2300 (A:1.1/A:1.5). Incohérence apparente non expliquée.
- (b) MC2 « vis de L7 » alors que le modèle dit L7 vissée dans MC1, 0 vis MC2 (option a) : **contradiction modèle/tableau** à corriger. Fenêtres « dans le plan du mur (X<0) » sans épaisseur menuiserie (Fen-C 40 mm connue du modèle).
- Page à moitié vide : fusionner avec A:2.1 ou y ajouter le schéma F1–F15.

### p.11 — A:2.3 Coupe E horizontale Z 1500
**Fiche la plus confuse du document.**
- (a) **Grands rectangles blancs non nommés** occupant les 2/3 de la planche : en haut le meuble cuisine/évier vu en transparence, en bas penderie/tiroirs/marches en projection. À Z 1500, la coupe ne devrait montrer que J10, J6 (zones J8/J9), CL2/CM7, montants et fenêtres ; tout le reste est un fantôme de projection non légendé. On ne distingue pas coupé / vu / caché.
- (a) Ta17/Ta18/Ta6 cités en INFO, non dessinés/fléchés ; E4 (Z 1332) et E5 (Z 1554) qui encadrent la coupe absentes ; CM8, M7 (dessus 1575, juste au-dessus), main courante, corde absentes.
- (a) Cote 244 mm sans désignation ; entraxes montants seulement en INFO, pas cotés sur le plan ; épaisseur Fen-C/Fen-S, pare-vapeur, lambris/KC6 (pourtant à Z 1500 côté cuisine) absents.
- (b) J7/J8/J9 zones fléchées comme pièces ; CL2/CM7 hachures diagonales identiques ; « Mezz. » pointillés sans S1 ni nez oblique coté (la diagonale pointillée du nez n'est pas nommée sur le dessin).
- Lisibilité : traits gris très pâles, étiquettes J8/J9/CL2/J7/CM7 empilées à droite avec flèches quasi horizontales confondues.
- Préconisation : refaire en vraie coupe (seuls éléments coupés en trait fort, le reste supprimé ou en gris très léger légendé), ou supprimer la fiche (A:2.1 + A:1.7 donnent déjà montants et plan).

### p.12 — A:2.4 Nez oblique
Meilleure fiche ; défauts résiduels :
- (a) **6 flèches quasi parallèles** (PL1, S1, nez+3, TQ1, PL2, nez oblique) aboutissent sur la même ligne rouge/bande orange : PL1 et PL2, qui sont des rectangles 40 mm en X, ne sont pas dessinés comme tels en plan (juste des points sur le nez) ; TQ1 (bande Π+3→Π+40) non distinguée de S1 (35 mm orange).
- (a) J10h (X 0–5) et J6 (X 435–450) qui bordent M8 absents ; CM8/Ta25 au bord sud de M8 absents ; vis PL→S1 et TQ1→M8, capots U absents.
- (b) « 82,32° » en haut à droite vs pente 7,68° du nez : les deux angles coexistent sans schéma ; hachures mezzanine sur gris M8, contraste moyen ; échelle absente alors que c'est une fiche de traçage.
- Tableau X/Y/giron et note de traçage : exemplaires, à généraliser.

### p.13 — A:3.1 Penderie et tiroirs (coupes X 100 et X 580)
- (a) **Grappe d'étiquettes à gauche de la coupe X 100** : Ta24/CM7/M6/Ta16/Ta23/Ta11/CM6/M5/Ta15/Tv3/Tringle, flèches croisées sur 200 mm de hauteur ; Ta16 fléché vers E4 alors qu'il est l'appui arrière sur CM7 ; on ne peut pas identifier chaque taquet sans le modèle.
- (a) FPb/FPh (fonds pare-vapeur X 0–5) cités en ATTENTION mais **non fléchés** sur la coupe (la coupe à X 100 ne les coupe pas : le dire) ; PSb fléché vers PS, distinction PS/PSb invisible ; Tp6a seul étiqueté, Tp5a/b/Tp6b absents ; L3/L4 au sol confondus avec PS.
- (a) Tringle : point noir sans supports (supports suspendus sous M5 / brides J6 du modèle absents) ; paumelles PP absentes ; fenêtres CL2 non dessinées comme ouvertures dans la coupe (CL2 pleine hachurée frigo) ; FM1/FM2/FM3/Tm6 hors coupe non signalés.
- (a) Coupe X 580 : **même hachure diagonale pour CT1–CT3 et FRIGO** ; coulisses et jeu 13,0/côté non dessinés/cotés ; Tv2 (X 629–674) absent de la coupe mais présent en légende A:3.3 seulement ; J14n/AP2/FRIGO flèches sur la même bande ; rectangles blancs au-dessus de M4/PT non nommés (J6/M5/N4 en projection) ; N4 non étiquetée dans cette coupe alors que le titre l'annonce.
- (b) Cotes 487 / 346,5 / 347,2 mm en bas sans désignation ; 213,7 / 429 / 204 mm à gauche peu lisibles ; E2/Tv1 grappe ; Ta14/Tv4/PT/PTa grappe en haut à droite.
- Lisibilité : la plus faible du doc avec A:2.3 ; deux coupes + légende de 28 lignes sur une page.

### p.14 — A:3.2 Niche N4 et étagères E3–E5
- (a) Coupe E3–E5 : **taquets bruns non identifiés individuellement** (Ta1–Ta6, Ta15, Ta17, Ta18 en « Ta* ») alors que leurs positions diffèrent (CL2, J10, J6, appui M5/CM7) ; barres brunes pleine largeur pour E3/E4 suggèrent un taquet continu, faux côté J10/J6.
- (a) Étiquette « M5 » posée **dans** la barre E3 (Z 1110) : confusion marche/étagère ; CM8, CL2 et ses fenêtres, J10h absents de la coupe ; cotes bleues « ↕ 211 » sans désignation (hauteur libre entre étagères, à écrire).
- (a) Vue N4 : Ta7 (sous E2), Ta8/Ta14/Ta22 (sous M4), Tv1/Tv2 absents ; L1/L2 hachurés au sol non nommés ; contour violet de N4 quasi invisible ; profondeur 538,7 seulement dans le sous-titre/texte, pas cotée sur la vue SUD (logique, mais alors renvoyer à A:3.1/A:1.7).
- (b) Mentions historiques « (v15.33) » ×2 dans un document v15.37 ; texte bas de page dense reprenant A:1.4 ; J6 bande grise à gauche non cotée.
- Doublon : moitié gauche = extrait A:1.4 sans PP/corde.

### p.15 — A:3.3 Renforts en sapin (dessus)
- (a) **Taquets 18×18 Ta/Tp presque tous absents ou non nommés** : petits rectangles visibles dans les cadres L1/L2/L5 (Tp1–Tp7, Ta29/Ta30…) sans étiquette, alors que le titre promet « sections et longueurs des tasseaux de renfort » et que la légende ne donne que les 27×45. C'est le déficit (a) le plus net du doc A : les pièces les plus nombreuses et les plus faciles à oublier ne sont pas fléchées.
- (a) **EQ1–EQ4 et EQ-L7 absentes** du dessin et de la légende (EQ-L7 seulement en note de A:3.4) ; vis de sol 5×70 et F1–F15 absentes ; superposition Z non hiérarchisée : FM1 (Z 1015–1104) et LM (sol) occupent la même bande X 0–45, FM3/Tv3/L3 grappe en bas à gauche, L7/AP4 même bande à gauche.
- (b) Panneaux « transparents » : contours J6/CL2/CM/T/PP/PEv/FRIGO visibles en gris pâle mais non nommés ; PT/PTa pointillés quasi invisibles ; BFr1/BFr2 violets bien fléchés ; évier/robinet présents alors que hors sujet sapin.
- Lisibilité : légende excellente (section + longueur par pièce) ; dessin gris foncé saturé au centre (Tv6/L4/Tv5/AP2/L1).

### p.16 — A:3.4 Renforts perspective SE
- (a) **Nombreux taquets flottants non nommés** : barres grises sous M8, au-dessus de Tv6, cadres tiroirs/penderie au sol et à mi-hauteur, sans étiquette (seuls Ta14/Ta15/Ta16 sont nommés) ; Tp1–Tp7 absents/non identifiables ; Tv1/Tv2 non étiquetés sur le dessin (cadres blancs).
- (a) EQ1–EQ4 et EQ-L7 seulement en note italique de légende, non dessinées/fléchées ; vis absentes ; L1 fléché vers la zone BFr2 violette au sol, ambigu.
- (b) Ossature orange non nommée (V1/V3/MC/TR) ; S1 = longue diagonale pointillée brune traversant la page, non expliquée ; M8 transparente sans M1–M7 (repères de niveau absents) ; corde/main courante absentes.
- Utilité réelle : comprendre l'empilement 3D des renforts ; à conserver seulement avec fléchage exhaustif des Ta/Tp, sinon doublon confus de A:3.3.

### p.17 — A:4.1 Plan de travail et appuis
- (a) Vue de dessus : hachures mezzanine sur PT/évier/frigo comme A:1.7 ; **ROBINET/PlEv/FTk trois flèches vers le même point** à gauche de l'évier ; grappe Tv6/PTa/AP2/Ta14/J6 en bas, cotes 45/435/600/150 chevauchant les graduations X (600 lu sous l'axe).
- (a) **EQ-L7 et Ta26 absents** alors que c'est la fiche des appuis du plan (reprise du porte-à-faux L7 sur CL2) ; équerres AP1–AP3→Tv4, pions Ø8/MS au sol, W1/W2 (PTa→M4) absents ; jeux frigo 64/19 seulement en ATTENTION, non cotés sur la vue EST ; jeu latéral 5/0 absent.
- (a) Vue EST : éventails PT/Tv6/Tv5/L7/Tv4/CL2 (6 flèches sur 45 mm) et AP4/AP3/AP2/AP1 (4 flèches sur un point) illisibles ; FAP2/BTv étiquettes minuscules dans le dessin ; J6/CL2 grand rectangle gris en haut à gauche non nommé.
- (b) Cotes 1170/1155/595/1220 sans désignation sur la vue EST ; Butée absente de la vue EST ; crédence KC6/lambris absents.
- Doublons : dessus ≈ A:1.7 nord + A:4.3 ; EST ≈ A:4.2 EST.

### p.18 — A:4.2 Cadre et meuble évier
- (a) **PT absent du dessin** (seul l'évier flotte au-dessus du cadre) alors que Tv4/L7 portent PT ; Ta27/Ta28 sous PlEv absents ; charnières PEv absentes (renvoi A:4.5 non écrit sur le dessin) ; équerres AP→Tv4, pions/MS, vis BTv/FAP2 absents.
- (a) Vue EST : grappe Tv6/Tv5/BTv à gauche, L7/Tv4 à droite, éventail AP4/AP3/AP1, PlEv/Plth/BFr flèches sur les mêmes traits au sol ; cote « 19 » verticale minuscule (jeu frigo sous Tv4) quasi illisible, « 45 » à droite sans désignation.
- (b) Perspective NE : ossature orange non nommée ; Tv5 petit bloc fléché, FRIGO fléché vers le cadre Tv4 (frigo absent de la perspective, non dit) ; PEv translucide mais FTk/PlEv/JEv bien montrés (point fort) ; BFr violets au sol sans cote.
- Doublon EST avec A:4.1 : fusionner ou ne garder que la perspective + un plan coté du cadre.

### p.19 — A:4.3 Évier et robinet
Fiche claire ; résidus :
- (a) **4 languettes de serrage non dessinées en plan** (positions sur la tranche PT) alors que le titre promet « fixation tranche PT » ; appui rebord 12 mm non coté ; perçage robinet Ø35 et socle max 60 / dessous max 56 (modèle) absents, seul X 75 coté.
- (a) Bonde/siphon déporté : axe en pointillé bleu dans la coupe, sans cote ni renvoi FTk/poubelle ; AP1–AP3 sous Tv4 absents de la coupe ; crédence KC6 et jeu 40 mm devant socle robinet absents.
- (b) Bec du robinet non dessiné (dit en étiquette, bien) ; Fen-C ouvrant 50° et limite h ≤ 302+0,84·x : formule sans exemple chiffré pour le robinet 300 retenu ; frigo en tirets sous paillasse, flèche FRIGO aboutissant dans le plan gris.
- Cotes découpe 426×413, bac/paillasse 437/320, jeux 40/40 : exemplaires.

### p.20 — A:4.5 Porte PEv, charnières et poubelle
- (a) **Ta27/Ta28 et cales sol** seulement dans le tableau « Pose », non fléchés sur les coupes ; rails poubelle dessinés en perspective sans référence/cote de fixation sur PlEv au-delà du tableau (4 vis M5/M6) ; coulisses non cotées en plan.
- (a) Jeux ambigus : « jeu 4 mm côté frigo » (PEv) vs « jeu 5 mm » en rouge dans le zoom charnière (frigo 595/niche 600) : deux jeux différents, même mot, à distinguer sur le dessin.
- (b) Mur/ossature = bande orange à gauche des coupes non nommée ; PT absent en perspective (pointillés en haut) ; Tv4 petit rectangle en coupe verticale ; siphon « zone 15 cm » sans tracé des tuyaux ; AP3 translucide en perspective mais AP1/JEv/FTk bien fléchés (point fort).
- Lisibilité : 4 vues + légende + tableau sur une page, mais chaque vue est ciblée ; zoom charnière lisible et coté (37, 28, K=5, vis 4×25) — modèle à suivre.

## 3. Synthèse chiffrée

- **Fiches avec déficit de fléchage (a) : 18/20** (toutes sauf A:2.4 et A:4.3, qui n'ont que des résidus (a) mineurs). Déficit grave (pièce/fixation indispensable absente ou flèche fausse) : **14 fiches** — couverture, A:1.3, A:1.4, A:1.5, A:1.6, A:1.7, A:2.1, A:2.3, A:3.1, A:3.2, A:3.3, A:3.4, A:4.1, A:4.2.
- **Exemples les plus graves (a)** :
  1. A:3.3/A:3.4 : taquets Ta/Tp 18×18 (les plus nombreux) non fléchés ; EQ1–EQ4 et EQ-L7 absentes des dessins.
  2. A:2.1 : fixations murales F1–F15 et FM1/FM2/FM3/Tm6 absentes de l'élévation de l'ossature.
  3. A:1.3 : flèches MC1/MC2 dans le vide ; A:1.4 PT fléché sur PP ; A:1.5 AP1 fléché sur PEv ; A:4.1/A:4.2 éventails AP1–AP4 sur un point.
  4. A:2.3 : fantômes de projection non nommés, coupe illisible.
  5. A:1.7/A:4.1 : mezzanine hachurée masquant plan/évier/frigo et flèches PL/TQ1/FRIGO indiscernables ; pitons de corde absents de tous les plans.
  6. Partout : « CM1–CM8 » (CM5 inexistant), zones J5/J7/J8/J9 présentées comme pièces, capots PL1/PL2 jamais dessinés, aucune échelle.
- **Redondantes** : A:2.2 (à fusionner), perspective de couverture (= A:1.2 non annotée), A:3.4 et A:4.2 partiellement (à compléter ou alléger), moitié gauche A:3.2 (= extrait A:1.4). **Confuse à refaire** : A:2.3. Aucune page totalement inutile.

## 4. Préconisations (par priorité)

1. **Fléchage exhaustif ou mention explicite « caché/non montré »** sur chaque fiche : toute pièce du modèle dont la boîte intersecte la projection est soit fléchée (code individuel, pas de générique E*/Ta*/CM1–CM8), soit listée en pied de légende « cachées : … ». Supprimer « CM1–CM8 », écrire CM1–CM4 + CM6–CM8.
2. **Zones J5/J7/J8/J9 en pointillé de zone** avec mention « zone de J6 — ne pas débiter » ; même traitement pour les enveloppes FRIGO/CT1–CT3.
3. **Ajouter les fixations au doc A ou le renvoi explicite** : F1–F15 + FM/Tm6 sur A:2.1, vis de sol sur A:1.7/A:3.3, EQ1–EQ4/EQ-L7/Ta26 sur A:3.3/A:4.1, pitons corde + lisse toit sur A:1.2/A:1.4/A:1.7, capots PL sur A:1.2/A:2.4, W1/W2 sur A:4.1, languettes évier sur A:4.3, Ta27/Ta28 sur A:4.5.
4. **Refaire A:2.3** en vraie coupe Z 1500 (trait fort = coupé, suppression des fantômes) ou la supprimer ; **fusionner A:2.2 dans A:2.1** (tableau en bas de page + schéma F1–F15) ; corriger MC2 « vis de L7 » → MC1.
5. **Hiérarchie visible/caché** dans les vues orthogonales : trait plein = devant, tirets = derrière, et ne pas flécher une pièce cachée sur la face qui la masque (PT/PP, AP1/PEv, CM/J6). Alléger A:1.5/A:3.1/A:4.1 EST en scindant ou en supprimant les éventails de flèches.
6. **Mezzanine en contour seul** (sans hachures pleines) sur A:1.7 et A:4.1 dessus, pour laisser lire PT/évier/frigo/PL/TQ1.
7. **Échelle graphique + format** sur chaque fiche cotée ; cotes toujours désignées (418, 384,7, 244, 150, 211, 487… : écrire ce qu'elles mesurent) ; jeux cotés sur le dessin, pas seulement en INFO/ATTENTION (frigo 64/19/5/0, PP 3, tiroirs 13,0, PEv 4).
8. **Couverture** : annoter la perspective ou la remplacer par le renvoi A:1.2 ; corriger « L 850 × P 1250 » en « emprise X 1250 × Y 850, largeurs 550/450 » ; signaler A:4.4 supprimé au sommaire.
9. **Légende couleurs/hachures complète** en bas de chaque légende, en corps lisible ; une hachure = un matériau (CT ≠ FRIGO).
10. Généraliser ce qui marche : tableau de traçage A:2.4, cotes de découpe A:4.3, zoom coté A:4.5, légende section+longueur A:3.3.

*Limites : audit visuel des rendus 180 dpi et croisement modèle/texte ; aucune régénération des PDF, aucune vérification des docs B/C/D au-delà des renvois cités. Les cotes elles-mêmes n'ont pas été recalculées ici (voir audit v15.34 pour le modèle, inchangé sur ces points sauf corrections A:1.1 notées).*


---

# Annexe 3 — Document B : utilité et fléchage fiche par fiche


*Périmètre : audit visuel plan par plan du PDF B v15.37 (commit annoncé 538d98d), croisé en lecture texte avec `model/model.py` (PIECES : codes, matériaux, désignations, boîtes), `gen/chapters_b.py`, `gen/fiches.py` (B:4.7) et le rapport v15.34. Aucun code du dépôt exécuté, aucun git dans le dépôt, PNG du dépôt non lus. Les 33 pages ont été rendues à 180 dpi et le texte extrait, uniquement via `/opt/hatch/bin/run-sandboxed`, dans `rendus1537/B/` et `rendus1537/txt/`. Chaque page rendue a été lue visuellement. Les micro-étiquettes (≈4–5 pt : « FM2 » en B:3.1 fiche 6/11, « L1 derrière » en B:4.1 p.2, pieds « Non étiqu. » en B:4.7, « CL2 (250–265) » vertical en B:4.6) sont lisibles à l'écran en zoom mais seront illisibles ou limites en impression A4 d'atelier ; je les signale comme telles sans prétendre les avoir vérifiées à taille réelle d'impression.*

## 0. La page supplémentaire v15.34 → v15.37

**C'est B:4.1 qui passe de 1 à 2 pages.** En v15.34, B:4.1 « Atelier : joue unique J5+J6 et axo J6/M5 » tenait p.24 et B:4.2 commençait p.25 ; en v15.37, B:4.1 « Atelier : joues J5+J6, J14n et J12s » occupe p.24–25 et tout le reste du chapitre 4 est décalé d'une page (B:4.2 p.26 … B:4.7 p.32–33). Aucun autre chapitre ne change de pagination (B:1.1 = 2 p., B:2.3 = 3 p., B:3.1 = 11 fiches, B:3.2 = 2 p., B:4.4 = 2 p., B:4.7 = 2 p., comme en v15.34).

**Utilité : réelle et bienvenue.** La nouvelle page (p.25, B:4.1 2/2) donne enfin les profils X–Z cotés des deux joues uniques en gradins CP 12 (11,3) J14n (nord, 4 gradins, 800×879) et J12s (sud, 3 gradins, 411,3×654), qui n'existaient avant que comme enveloppes dans la nomenclature et formes non cotées dans le calepinage. C'est exactement le type de pièce qu'on ne peut pas débiter depuis une boîte englobante. Réserves détaillées en §2 (Tp4b et Tp7a absents du dessin J14n, gradins non rattachés à M1–M4, sens du fil et face vue non indiqués).

Au passage, deux corrections du rapport v15.34 sont visibles dans B v15.37 : caisses de tiroirs « 15 pièces (3×5) » en B:1.1 (mais toujours « ×175 » alors que CT3 fait 145 mm de haut) et EQ-L7 définie (42 mm dans la chute TQ1, B:2.2/B:2.3) ; les vis TQ1 sont à Π+21,5 en B:4.2 comme en B:4.5 (l'écart de 5 mm avec B:4.2 v15.34 semble résorbé dans B ; à confirmer côté C, hors périmètre). En revanche « F8/F9 derrière CL2 » (B:4.6) subsiste alors que seul F8 (Y 260) est derrière CL2 (Y 250–265), F9 étant à Y 360.

## 1. Tableau d'utilité page par page

Légende : **I** = indispensable fabrication/achat, **U** = utile compréhension, **R** = redondant, **C** = confus/trompeur (en l'état, au moins par endroits).

| p. | Fiche | Contenu | Utilité | Justification courte / doublons |
|---|---|---|---|---|
| 1 | Couverture + sommaire | Perspective sud-est, sommaire paginé, repères X/Y/Z, cartouche | U + C | Sommaire exact et utile. Perspective **entièrement non fléchée** (voir §2) ; « L 850 × P 1250 » et cote 850 entretiennent l'ambiguïté déjà relevée en v15.34 (850 = cote Y de la face sud, pas une largeur ; largeurs réelles 550/450). |
| 2 | B:1.1 (1/2) Nomenclature | Marches, penderie, niches, tiroirs, C7–C8 : code, désignation, matériau, dim. | I + C | Référence de contrôle du débit. Mais dim. = boîte triée L×l×ép. (orientation perdue), formes complexes réduites à l'enveloppe (J6 1752×772, CL2 1527×435), caisses « 500×362,7×175 » faux pour CT3 (145). |
| 3 | B:1.1 (2/2) Nomenclature | Renforts/fixations (L, Tm6, Ta, Tp, FM, TQ1, PL), plan de travail | I + C | Idem. Ta14 relégué en dernière ligne après Plth (rupture d'ordre, risque d'oubli au pointage). **EQ-L7, capots V5, baguette chêne, tringle, corde, main courante absents** ; PT coté 1170×600 et PTa 150×50 en lignes séparées alors que le calepinage débite PT+PTa en L 1220×600 (risque de double coupe si on suit la nomenclature seule). Désignation « Taquet » générique pour Ta1–Ta30 : le rôle (porte quoi) du modèle n'est pas repris. |
| 4 | B:2.1 Débit et achats panneaux | Tableau débit par panneau (format, pièces, surface, chute) + liste d'achat Orléans (références, prix, poids) | I | La page d'achat panneaux. Doublon partiel avec B:2.3 p.7 (panneaux + frigo répétés). Formats en cm sans unité (« 244×122 ») à côté de mm (« 2500×1220 ») ; « Total panneaux seuls … 59,1 / 69,3 kg » mélange toujours panneaux seuls et ouvrage complet ; surfaces/chutes de stock (CP 12, CP marine 5) présentées comme des achats alors qu'elles dépendent de l'inventaire réel. |
| 5 | B:2.2 Tasseaux et acier | 4 sections sapin (pièces, longueur utile, barres, chute) + platines/cornière/EQ-L7 | U (I pour l'acier) | Résumé d'achat sapin/acier, mais **page aux deux tiers vide**, sans prix ni fournisseur pour le sapin et l'acier, sans orientation plat/chant des sections. Redondant avec B:3.2 (qui montre les mêmes barres) sauf pour PL/TQ1/EQ-L7. FM1 (27×95→89) et FM2 (27×70) : 1 barre de 2400 pour 400 mm utiles, chute 2,00 m chacun, sans alternative en longueur courte. |
| 6 | B:2.3 (1/3) Fournitures | Visserie par longueur (qté nette, +10 %), équerres, soudure, paumelles, pions, étais | I + C | Indispensable pour acheter les vis, mais **aucun conditionnement** (boîtes de 100/200…), aucun type de tête/empreinte/matériau (fraisée ? TX ? inox ?), aucun prix. « À acheter » = pièces exactes majorées, pas une liste de magasin. |
| 7 | B:2.3 (2/3) | Consommables, colles, coulisses, tringle, charnières PEv (point d'arrêt), poubelle, panneaux, frigo, évier | I + U | Utile ; panneaux/frigo/évier répètent B:2.1. Coulisses sans marque/référence (seules ép. 12,7 / H 45 / 500 / 45 kg). Charnières : références alternatives données, point d'arrêt bien signalé. |
| 8 | B:2.3 (3/3) | Siphon, crédence/lambris, bande de chant, garde-corps V15, main courante, kits route/sécurité, époxy/PU V22, vis « hors lot C:2.1 » | U + C | Mélange achats définis et lots non définis (garde-corps « 1 lot (C:1.7) », détecteur/éclairage/VMC). **Vis 4×25 en double ligne** (p.6 : 4→5 pour EQ-L7 ; p.8 : 18→20 pour embases) et 3,5×16 (p.6) vs « Vis ≤16 mm » (p.8) : le total à acheter par référence n'est sommé nulle part. Main courante « L 800 » sans dire que c'est une longueur d'achat (droite réelle ≈595). |
| 9 | B:2.4 Outillage | 14 lignes outil → usage, avec renvois | U | Bon aide-mémoire (scie cloche Ø35 ≠ Forstner Ø35 bien distingués). Générique : ne dit ni possédé, ni à louer/acheter, ni où. EPI répétés depuis B:2.3. Pourrait tenir en demi-page fusionnée avec B:2.2 ou B:2.5. |
| 10 | B:2.5 Découpes plan de travail | Tableau 4 lignes : contour évier, découpe bac, paillasse/languettes, perçage robinet (positions modèle X/Y) | R + U | **Aucun schéma** : positions en repère modèle (Y négatifs) à convertir depuis les bords de la pièce. Doublon de A:4.3 (schéma évier) et de B:4.3 (dessin PT+PTa) sans apporter le tracé coté depuis les chants qui manque justement en B:4.3. Page aux trois quarts vide. |
| 11 | B:3.1 fiche 1/11 CP bouleau 21 | M1–M8 sur 2500×1220, pos./coupe/fil, cases à cocher | I | Calepinage clair, toutes pièces étiquetées. Chute (≈70 %) non étiquetée ni cotée ; entaille M5 quasi invisible (voir §2). |
| 12 | B:3.1 fiche 2/11 CP 12 stock 1800×656 | CM3, PS, PlEv, E4, T1-arrière, T3-avant, PSb | I | Idem ; E4 en vraie forme mais sans cotes internes. |
| 13 | B:3.1 fiche 3/11 CP 12 stock 2200×562 | J12s (gradins), CM4, E2, CM2, CM1, flancs tiroirs | I | J12s en vraie forme, gradins non cotés ici (renvoi implicite à la nouvelle B:4.1 p.25, non cité sur la fiche). |
| 14 | B:3.1 fiche 4/11 CP 12 stock 1470×1100 | J14n (gradins), CM7, E3, E5, CM8, CM6, flancs | I | Idem ; encoches E3 dessinées en miniature sans cotes. |
| 15 | B:3.1 fiche 5/11 CP 12 stock 2200×1040 | 4 pièces de caisses seulement (T2-arrière, T1/T2-avant, T3-arrière) | U | Nécessaire si le stock est bien celui-là, mais page presque vide : 4 rectangles dans un coin d'un grand panneau, le reste non étiqueté « chute/réserve ». Illustre le coût en pages du calepinage « un panneau de stock = une page ». |
| 16 | B:3.1 fiche 6/11 CP peuplier 15 Articonnex 6020 | J5+J6 pleine, T3 dans l'encoche, PEv, CL2 + fenêtres | I + C | La fiche la plus critique (pièce maîtresse J6 + CL2 ajourée) et la moins cotée en interne : fenêtres CL2 et entaille FM2 sans positions (voir §2). |
| 17 | B:3.1 fiche 7/11 CP peuplier 15 Articonnex 10991 | PP, T1, T2, FAP2, BTv | I | Simple et lisible. |
| 18 | B:3.1 fiche 8/11 CP marine 5 plaque 1823×580 | JEv, FTk, Plth, J10 | I | Étiquette Plth verticale minuscule. |
| 19 | B:3.1 fiche 9/11 CP marine 5 plaque 2504×458 A | FPh, fonds T1–T3, J10b, J10h | I | Lisible ; la plaque « B » de réserve n'a pas de fiche (normal, mais à dire sur la fiche). |
| 20 | B:3.1 fiche 10/11 CP marine 5 chute 590×550 | FPb seul (540×550) | R/U | Une pièce, une page : pourrait être un encadré sur la fiche 9/11 ou 8/11. Reste utile comme fiche de coupe à cocher si les chutes sont physiquement séparées. |
| 21 | B:3.1 fiche 11/11 CP Twin Okoumé 18 | PT+PTa en L, bac, Ø35 robinet, 2 réserves | I + C | Bac et robinet dessinés mais **sans cotes de position** sur la fiche (renvoi B:2.5/A:4.3 non écrit). « Plan rés.1/2 » : réserves non désignées (à conserver pour quoi ? capots ? essais ?). |
| 22 | B:3.2 Calepinage tasseaux (1/2) | Barres 27×45 (6) + 18×18 (barres 1–3), chaque tronçon codé + longueur, chute par barre | I | Très bon outil de coupe. Barres de marge (+1 par section) non dessinées : on compte 6 barres 27×45 dessinées pour 7 achetées. |
| 23 | B:3.2 Calepinage tasseaux (2/2) | 18×18 barres 4–5, FM1, FM2 | I | Tronçons de 40 mm étiquetés en vertical minuscule (Tp1b…Tp7b, Ta26). FM1/FM2 : chute 1996 mm chacun, refente FM1 95→89 non dessinée. |
| 24 | B:4.1 (1/2) J5+J6 + axo M5 | Axonométrie J6/M5 entaillée + profil Y–Z coté + repères de tracé | I | Profil indispensable. Axo surtout illustrative, étiquettes regroupées et partiellement masquées. |
| 25 | B:4.1 (2/2) J14n/J12s — **nouvelle page** | Profils X–Z cotés des joues en gradins, Tp de pied, L1/L2 derrière, repères | I | L'ajout v15.37 ; indispensable pour débiter J14n/J12s. Tp4b/Tp7a manquants au dessin (voir §2). |
| 26 | B:4.2 Pièces obliques | M8, E3, E4, E5, TQ1 vus de dessus, vrais polygones cotés | I | Bonne fiche ; positions des encoches E3 et des vis TQ1 non cotées sur le dessin. E4 doublée en B:4.3. |
| 27 | B:4.3 Pièces entaillées | PT+PTa (bac, robinet), CL2 ajourée, PS, E4 | I + C | CL2 enfin cotée (mais trou 18 mm entre fenêtres et marge haute 30 mm non cotés). PT sans cotes de position du bac/robinet ; PS ambigu (voir §2). |
| 28 | B:4.4 (1/2) PTa/M4, baguette, soudure TQ1 | Coupe W1/W2 17°, platine PL + TQ1, encadré « Décisions validées » | U + C + R | Deux zooms utiles mais schématiques et incomplets ; l'encadré décisions (P5/P11/P4/P6-P7) répète B:2.3 et le doc C, codes P non expliqués dans B. Soudure doublée en B:4.5. |
| 29 | B:4.4 (2/2) Tiroir éclaté CT1–CT3 | Éclaté axo 5 faces + façade + coulisses, face J6→CM3, coupe Y–Z, dimensions/montage | I | La meilleure fiche d'assemblage de B ; presque tout est fléché. Manquent cotes de position des coulisses/vis et jeux de façade. |
| 30 | B:4.5 TQ1 + PL1/PL2 + M8 | Vue nord cuisine cotée + coupe de profil EST + cotes clés | I | Indispensable soudeur/pose ; doublon partiel avec B:4.4 p.28 (platine) et B:4.2 (TQ1 de dessus). Capots V5 absents du dessin. |
| 31 | B:4.6 Joue murale J10b, J10+J10h | Profil Y–Z coté, chute 62,5×225, Ta17/Ta18/Ta6, FM2/TR3, repères | I + C | Très bonne fiche de débit/pose ; « F8/F9 derrière CL2 » faux pour F9. |
| 32 | B:4.7 Caissons C1–C4 | 4 cartes : mini-coupe + pièces/recouvrements/vis/ordre | U + R + C | Synthèse de compréhension utile, mais **redondante avec le doc C (phases 7.x, 11.1) et B:4.1/B:4.4** ; mini-coupes sans cotes ni axes, nombreuses pièces non étiquetées (listées en micro-pied de carte, tronqué). |
| 33 | B:4.7 Caissons C5–C8 | Idem C5–C8 | U + R + C | Idem ; C6/C7 fragmentés et peu lisibles, C8 minuscule. |

**Bilan d'utilité** : le cœur indispensable est B:1.1 + B:2.1 + B:2.3 + B:3.1/B:3.2 + B:4.1 à B:4.6 (hors encadrés décisions). Les pages franchement redondantes ou quasi vides sont B:2.5 (tableau sans schéma), B:3.1 fiches 5/11 et 10/11 (4 pièces et 1 pièce), B:2.2/B:2.4 (demi-pages), et B:4.7 (2 pages de synthèse qui répètent C). On pourrait récupérer 3 à 5 pages sans perdre d'information de fabrication — ou, mieux, les réinvestir dans les cotes manquantes listées ci-dessous.

## 2. Fléchage / légende, fiche par fiche

Convention : **(a)** = indispensable construction/débit (pièce, cote de découpe, sens du fil, chute, fixation, jeu) ; **(b)** = utile compréhension. « Non nommé » inclut nommé seulement dans un texte voisin sans flèche ni rattachement visuel clair.

### Couverture (p.1)
- (b) Perspective sud-est : **aucun élément n'est fléché** — marches M1–M8, plate-forme M5, joues, tiroirs T1–T3, porte PP, plan PT, évier, frigo/PEv, mezzanine hachurée, ossature, corde garde-corps A-GC5, main courante (le gros trait noir diagonal en haut, qui ressemble à un artefact), platines PL1/PL2. Pour une couverture c'est acceptable, mais alors la légende « gris = pièces bois/acier, hachures = mezzanine, orange = ossature, bleu = fenêtres » est fausse sur cette image (tout est gris, pas d'orange ni de bleu visibles).
- (a) Cotes 1250 / 850 / 2030 sans lignes de rappel vers les faces concernées ; 850 ambigu (voir §1).

### B:1.1 (p.2–3) — pas de schéma, mais nomenclature = légende du débit
- (a) Orientation des dimensions non dite : « Dim. (L×l×ép.) » trie les cotes, donc on ne sait pas quelle cote est verticale/en place (ex. CM3 627×527,4 ; J14n 879×800 alors que B:4.1 dit 800×879 ; CL2 1527×435 vs B:4.3 435×1527). Pour débiter c'est indifférent, pour contrôler une pièce en place c'est trompeur.
- (a) Pièces à forme non rectangulaire sans mention de forme : J6/J14n/J12s (gradins), CL2 (2 fenêtres + entaille FM2), M5 (entaille 15×199,5), M8/E3/E4/E5 (oblique, seulement « brut » + « min »), PS/PSb (échancrure FM3), PT+PTa (L + découpe évier). Aucun renvoi par ligne vers la fiche atelier (B:4.x) : il faut deviner.
- (a) Absents de la nomenclature : EQ-L7 (acier 40×40×3 L 42), capots U V5 (CP 12), baguette chêne 12×15, BFr1/BFr2 (seulement en note p.3), tringle Ø25, corde/pitons, main courante. Un pointage « tout est débité » depuis B:1.1 les oublie.
- (a) Caisses : « 500×362,7×175 » pour les trois, alors que CT3 = 145 de haut (flancs 500×145, avant 340,1×140 en B:4.4). Le « 15 pièces (3×5) » est corrigé, pas la hauteur.
- (b) Rôles des taquets non repris du modèle (« Taquet » ×30) : impossible de vérifier Ta9 vs Ta19 etc. sans le modèle ou B:4.7/C.

### B:2.1 (p.4)
- (a) Aucun schéma ; références fournisseur présentes pour les 3 panneaux achetés, absentes pour les stocks (formats de stock CP 12 : 1800×656, 2200×562, 1470×1100, 2200×1040 ; CP marine 5 : 1823×580, 2504×458 A/B, chute 590×550 — seulement découvrables en B:3.1). Conditionnements : « 244×122 + 153×59 » sans dire 2440×1220 + 1530×590 mm ni lequel est 6020/10991 (découvrable en B:3.1 fiches 6–7/11).
- (a) « Marge 9 mm CL2 (J14n CP 12) » : incompréhensible sans le modèle.
- (b) Poids utiles par panneau sans densité pour peuplier/okoumé ; chute en m² et % sans dire si les réserves (Plan rés.1/2, plaque B) sont comptées en chute ou en utile.

### B:2.2 (p.5)
- (a) Sections sans orientation de pose (27×45 plat ou sur chant selon Tv1/Tv2/Tv4/Tv5/Tv6/L7/AP ; 45×27 plat pour L7) : la section d'achat est juste, l'usage ne l'est pas déductible ici.
- (a) Acier : pas de fournisseur, pas de nuance (S235 ?), pas de longueur commerciale conseillée au-delà de « 600 mini » / « >400 (ex. 500) ». EQ-L7 « X 2–44 mm » : cote modèle, pas une cote de coupe sur la chute.
- (b) Chutes sapin en mètres cumulés (4,87 m en 27×45) sans dire qu'elles incluent la barre de marge quasi entière (barre 6 : chute 2033 mm en B:3.2).

### B:2.3 (p.6–8)
- (a) Visserie : ni tête (fraisée/rondelle), ni empreinte (TX/PZ), ni matériau/finition, ni conditionnement, ni prix. Pour les 5×30 platines, la spécification critique (tête large plate/TX25 charpente ou inox A2, modèle) n'est pas dans la liste d'achat. Idem 4×20 métal/bois TQ1 (perçage acier Ø4,5 en C:2.2, absent de B).
- (a) Doubles lignes même référence (4×25 p.6 + p.8 ; 3,5×16 p.6 + « ≤16 » p.8 ; 4×16 PP p.8 alors que les paumelles p.6 citent déjà leurs vis) : risque d'achat en double ou en moins.
- (a) Lots non définis présentés comme des lignes d'achat : garde-corps V15 (corde ~17,4 m nets / 19–20 m à acheter, 15 pitons, lisse haute : rien de tout cela dans la ligne), crédence/lambris (« 5/16 mm », aucune surface/longueur), détecteur/éclairage/VMC. À marquer « hors achat / à définir » plutôt que « 1 lot ».
- (b) Prix seulement pour panneaux/frigo/époxy/PU/charnières ; le « 716 € chiffrés » est honnête mais la liste ne permet pas de budgéter le reste (sapin, acier, vis, coulisses, colles).

### B:2.4 (p.9) / B:2.5 (p.10)
- B:2.4 (b) : aucun fléchage (tableau) ; forets listés sans dire lesquels pour métal vs bois ; pas de scie à métaux/disque pour TQ1/PL (meuleuse seule), pas de serre-joints d'angle pour les caisses.
- B:2.5 (a) : pas de schéma, positions en X/Y modèle seulement ; positions des 4 languettes évier le long de la tranche absentes ; distance robinet → chants (75 depuis le mur, 258,5 depuis le chant SDB du bac…) à calculer. C'est la fiche qui devrait porter le tracé coté depuis les bords, en doublon utile de B:4.3 ; en l'état elle est redondante sans être suffisante.

### B:3.1 Calepinage panneaux (p.11–21) — constats communs
Points forts : **chaque pièce dessinée est étiquetée** (code + dimensions), tableau Pos (X,Y) / Coupe L×l / Fil (// long ou ⊥ pivot 90°), sens du fil fléché en tête de fiche, trait de scie 4 mm annoncé, cases à cocher, formes réelles pour J5+J6, J14n, J12s, E3, E4, E5, M8, CL2, PT+PTa.
- (a) **Désignation et matériau par pièce absents** (matériau seulement dans le titre de fiche) : « T1-arrière », « CM3 », « PlEv » supposent B:1.1 ouvert à côté. Acceptable si les fiches sont imprimées avec B:1.1, à dire explicitement.
- (a) **Dimensions dessinées arrondies** (M6/M7 450×188 pour 187,5 ; M8 450×184 pour 184,5 ; T1/T2/T3 385 pour 384,7 ; CM1/CM2 527, CM4/E2 539, fonds 363 pour 362,7, FPh 387 pour 386,7, J10h 182 pour 181,5) alors que le tableau donne la cote exacte : qui trace depuis le dessin coupe faux de 0,3–0,5 mm. Soit afficher la cote exacte sur la pièce, soit écrire « cotes du tableau seules valables ».
- (a) **Chutes/réserves jamais étiquetées ni cotées** : grandes zones blanches (bouleau p.11, CP 12 p.15, okoumé p.21) sans « chute », dimensions, ni consigne de conservation (capots V5 dans les chutes CP 12 : lesquelles ?). Seuls « Plan rés.1/2 » sont nommés, sans usage.
- (a) **Origine et sens des Pos (X,Y) non dessinés** : pas de coin origine marqué, pas de flèches X/Y sur le panneau, pas de face de référence (dessus/dessous, face vue) — critique pour les pièces asymétriques (gradins, obliques, CL2) où retourner le panneau inverse la pièce. « Dresser la rive de référence » est écrit, mais quelle rive n'est pas marquée.
- (a) Trait de scie : annoncé 4 mm, visible en fins interstices, mais **aucune cote d'intervalle** entre pièces ; les Pos l'impliquent (ex. 491 = 487+4) sans le dire. Si la lame fait 3,2 mm, tout le calepinage serré (fiches 2, 3, 8, 9/11) est à recalculer sans aide.
- (a) Hachures diagonales des pièces de caisses tiroirs : **aucune légende** (on devine « pièces de caisse »). De même le pointillé = enveloppe brute des pièces en gradins/obliques n'est pas légendé.
- (b) Échelle graphique absente ; défauts/nœuds du stock et sens de la face parement non prévus (cases à annoter).

Par fiche :
- **1/11 bouleau (p.11)** (a) Entaille M5 : simple trait rouge en bas à gauche de M5 + micro-texte « ent. 15×199,5 », sans cote de position le long du chant ni sens (quel coin, quelle face) ; M8 oblique sans angle ni côté mur/nord ; chute 70 % non cotée (pourtant réutilisable : gabarit, bouchons Ø10, essais).
- **2/11 CP 12 1800×656 (p.12)** (a) E4 : languette et découpes 40/30×113,7 dessinées sans aucune cote ; PS/PlEv/PSb sans échancrures ni orientation ; PSb étiquette minuscule dans la bande de 30 mm.
- **3/11 CP 12 2200×562 (p.13)** (a) J12s : gradins sans cotes (hauteurs 204/429/654 et retour 11,3 de large non cotés ; renvoi B:4.1 p.25 absent). (b) Zone blanche en L sous J12s non nommée.
- **4/11 CP 12 1470×1100 (p.14)** (a) J14n gradins non cotés ; E3 encoches 40×15/30×15 dessinées en encoches latérales minuscules sans cote ni position ; E5 oblique sans angle/côté ; étiquettes flancs T2/T3 serrées contre le bord.
- **5/11 CP 12 2200×1040 (p.15)** (a) Rien à redire sur les 4 pièces ; (b) le reste du panneau (l'essentiel) non étiqueté réserve/chute.
- **6/11 peuplier 6020 (p.16)** (a) **La plus déficitaire** : J5+J6 en vraie forme mais aucun gradin coté (renvoi B:4.1 absent) ; T3 logée dans l'encoche haute sans cote de l'encoche ni jeu ; CL2 : les 2 fenêtres sont dessinées en rouge cotées seulement « 360×204 » et « 360×192 » **sans nom (fenêtres E3/E4), sans position** (45/30 en X, 1083/18/30 en Z : tout est en B:4.3, non cité) ; entaille FM2 = micro-étiquette « FM2 » sur le chant supérieur de CL2, illisible, sans cote ; PEv sans sens (charnières Ø35 côté frigo, jeu 4 mm : non indiqué, risque de retournement). (b) Zone blanche au-dessus de J6 et à droite de PEv non nommées.
- **7/11 peuplier 10991 (p.17)** (a) PP sans sens d'ouverture/paumelles ni jeu 3 mm ; FAP2/BTv étiquettes minuscules dans les bandes de 50/45 mm.
- **8/11 marine 1823×580 (p.18)** (a) JEv/FTk (lot finitions cuisine) sans orientation ; Plth étiquette verticale minuscule ; J10 sans repère haut/bas (Ta17/Ta18/Ta6 en B:4.6, non cité).
- **9/11 marine 2504×458 A (p.19)** (a) J10b/J10h sans repère d'orientation ; (b) plaque B de réserve non mentionnée sur la fiche.
- **10/11 chute 590×550 (p.20)** (b) FPb seul, bande de chute de 50 mm non étiquetée.
- **11/11 okoumé 18 (p.21)** (a) Bac 426×413 et Ø35 robinet dessinés **sans cotes de position** (distances aux chants) ; contour évier/paillasse non dessinés ; PTa 150×50 nommé dans le cartouche de la pièce mais le décroché du L n'est pas coté sur le dessin ; sens fil // long alors que la pièce est dessinée 600 (X) × 1220 (Y) dans le panneau 2440×1220 : le « // long » du tableau et le dessin se contredisent visuellement (fil le long des 1220 ou des 2440 ?). À clarifier, c'est le plan porteur.

### B:3.2 Calepinage tasseaux (p.22–23)
Points forts : chaque tronçon codé + longueur exacte, chute par barre chiffrée et dessinée en blanc, sections en tête de barre.
- (a) Désignation/rôle absents (code seul) ; orientation de pose (plat/chant) absente pour les 27×45 (Tv4 sur chant, L7 45×27 plat, Tv1/Tv2/Tv5/Tv6 plats, AP/FM/L verticaux…) : on coupe juste, on peut poser faux.
- (a) Trait de scie 4 mm : seulement en note p.23, double trait entre tronçons non légendé ; pas de cote de bout de barre à dresser (les barres 18×18 finissent avec 2,4 / 3,2 / 11,5 mm de chute : **aucune marge de dressage d'extrémité**, un bout abîmé ou une barre à 2395 mm casse le calepinage ; la barre de marge couvre le risque mais n'est pas dessinée ni rattachée).
- (a) Barres de marge +1 (27×45 et 18×18) non dessinées : écart apparent achat B:2.2 (7 et 6 barres) vs dessin (6 et 5). BFr1/BFr2 seulement en note.
- (a) FM1 refente 95→89 mm non dessinée (section avant/après, quel chant enlevé) ; FM2 27×70 sans repère.
- (b) Décimales en point (788.7, 72.1) contre virgule partout ailleurs ; étiquettes verticales minuscules pour les tronçons de 40–100 mm (Tp5a…Tp7b, Ta26 45) ; chutes blanches <150 mm non étiquetées sur le dessin (seulement dans le titre de barre).

### B:4.1 (1/2) J5+J6 (p.24)
- (a) Profil Y–Z : gradins supérieurs non cotés en largeur (segments Y 562,5→375→250→63 : seules les cotes 272,5 / 312,5 / 187 à Z 900 et les ticks Z 1104/1329/1554/1779 permettent de reconstruire) ; zones J8 (M8), J7/J9 (M7), J6 (M6) nommées en petit, zone J5 en bleu, mais **face vue (est/ouest) et sens du fil absents** ; encoche basse Y 63–250 × Z 27–900 (appui PT) : le blanc sous J8/J9 n'est pas nommé (PT ? frigo ? vide), seul « appui PT Z 900 » en micro-texte ; trait bleu pointillé en tête de J5 (dessous M5 Z 1104) non légendé ; positions des coulisses CT1–CT3 sur la face est, de Ta7/Ta8/Ta12, de Tp5a/Tp5b : absentes du profil.
- (a) Axonométrie : M5, J6, entaille 15×199,5 (pointillés bleus) nommés, mais FM1 et Tv3 étiquettes superposées sous M5, Ta12/Ta13 absents, dimensions/matériau de M5 absents, mur X=0 fléché sur un plan beige non nommé (pare-vapeur ?), sol non nommé, gradins de J6 non rattachés à M6/M7/M8, sens d'engagement fléché en rouge (bien) mais jeu de l'entaille non dit.
- (b) « Ta23 (sous M6) 18×18 standard (chant plat) » dans les repères : pièce non dessinée sur la page.

### B:4.1 (2/2) J14n/J12s — nouvelle page (p.25)
- (a) **Tp4b (X 710–790) et Tp7a (X 998,7–1038,7) absents du dessin J14n** (seuls Tp4a, Tp3a, Tp2a, Tp1a sont dessinés/nommés) alors que le modèle les place sur L1 contre J14n et que le texte « Fix. bas : Tp1a–Tp4b & Tp7b » les suppose ; Tp7a n'est même pas dans le texte. Risque d'oubli de 2 tasseaux de pied sur 6 côté nord. Côté J12s, Tp3b/Tp7b/Tp2b/Tp1b sont complets.
- (a) Gradins cotés en X (4×200 ; 211,3+200) et Z (204/429/654/879 ; 204/429/654) — bien — mais **chaque gradin n'est pas rattaché à sa marche** (M1 sur 204, M2 sur 429, M3 sur 654, M4 sur 879 : seulement dans la note) ni aux CM1–CM4 ; retour étroit de J12s (X 838,7–850, Z 429–654, zone retour CM3) non nommé ni coté en largeur (11,3) ; fond N4 pointillé violet nommé, mais Ta14, E2, Ta8/Ta22, Ta29a/b, Ta30a/b, Ta9/Ta10, Ta19/Ta20 (taquets hauts/nez) absents du dessin.
- (a) L1/L2 derrière : pointillés bleus + micro-étiquettes (« L1 derrière (Y 311,3–356,3) » partiellement masquée par la cote 654) ; vis 5×70 des lisses et vis horizontales 3,5×25 des Tp non dessinées ; sens du fil (⊥ pivot 90° au calepinage) et face vue (nord depuis cuisine / sud depuis salon ?) non indiqués — pour J14n/J12s en miroir, c'est le risque classique de pièce inversée.
- (b) Échelles différentes entre les deux profils sans mention.

### B:4.2 Pièces obliques (p.26)
- (a) E3 : encoches 40×15 (g.) / 30×15 (d.) cotées en taille, **position le long du bord non cotée** (Y 250–265, soit 98 mm depuis le bord sud Y 363 : à déduire du modèle/B:4.3). C'est la cote manquante la plus nette de la fiche.
- (a) TQ1 : 4 vis bleues **sans étiquette ni cotes X** sur le dessin (X 100/190/280/350 seulement en note B:4.5) ; emplacements PL1/PL2 (X 35–75 et 375–415) non dessinés sur la cornière ; angles de coupe d'extrémité (7,68°/82,32°) en texte, pas d'arc ni de cote de décalage ; aile verticale/horizontale de la cornière non distinguées en vue de dessus (37 mm coté = aile de 40 moins épaisseur ? non expliqué).
- (a) M8/E5/E3/E4 : bord sud (droit) non nommé, face dessus/dessous et sens du fil absents, chanfrein nez M8 (R 2 mm) absent. E4 : « L 430 / 360 mm arr. » ambigu sur le dessin (la flèche va de bord à bord).
- (b) Échelles différentes par pièce sans mention ; « canal +3 mm » du sous-titre non dessiné (Π vs Π+3).

### B:4.3 Pièces entaillées (p.27)
- (a) PT+PTa : bac et robinet **sans cotes de position** depuis les chants (52 mm chant avant, 40 mm cloison SDB, X 75 robinet : en B:2.5 seulement, non cité sur la fiche) ; contour évier et limite bac/paillasse non dessinés (paillasse = texte bleu flottant) ; bords mur X=0 / chant avant X=600 / côté M4 non nommés (seule « cloison SDB (Y −920) » en micro-texte) ; cote « 50 » du décroché PTa rotée et quasi illisible ; sens du fil absent.
- (a) CL2 : fenêtres nommées « 360×204 (E3 en bas) » / « 360×192 (E4 en bas) » — bien — mais **marge haute 30 mm et traverse entre fenêtres 18 mm non cotées** (1083+204+192 = 1479 sur 1527 : il faut calculer) ; « 45 | 360 | 30 » en tête sans lignes de cote ; Ø10 aux angles en texte, non dessinés ; entaille FM2 dessinée en petit rectangle hachuré sur le bord gauche, fléchée, mais sa forme réelle (FM2 traverse CL2 en Y 250–265) n'est pas expliquée ; face vue et sens du fil absents.
- (a) PS : rectangle plein dessiné, échancrure FM3 en pointillés **à l'extérieur** du rectangle (coin bas-gauche) : on ne sait pas si PS est entaillée ou si c'est l'ensemble PS+PSb qui contourne FM3 (le modèle : PS Y 265–805 plein, PSb Y 805–835 X 27–435, FM3 X 0–27 Y 805–850). En l'état, trompeur : on peut entailler PS à tort. PSb non dessinée, bords non nommés.
- (b) E4 répète B:4.2 (mêmes cotes) : doublon assumé ou à fusionner ; ici la cote verticale gauche « 246 » arrondie (246,3 en B:4.2).

### B:4.4 (1/2) PTa/M4 + soudure (p.28)
- (a) Coupe PTa/M4 : PTa (18), M4 (21), J14n (11,3), Ta14 nommés par code+épaisseur, **matériaux et dimensions absents**, pas d'axes ni d'échelle, baguette chêne dessinée en carré plein non arrondi, W1/W2 : une seule vis rose dessinée, positions X 500/560 absentes, angle 17° sans arc, texte « marge 6,4 mm sous M4 » **chevauché par le dessin de J14n** (illisible en partie). Ta8/Ta22 absents.
- (a) Platine : une seule PL dessinée (PL1/PL2 en titre), TQ1 dessinée en **bloc carré plein** (pas un profil en L 40×40×3), cordon rouge en bas du bloc alors que la soudure PL/TQ1 est au trait pointillé rouge non légendé au-dessus ; S1 et M8 non dessinés (seuls « S1 : Z 1934–2016 » et pointillé « haut M8 »), trous Ø5,5 sans cotes Z sur le dessin, capots V5 non dessinés.
- (b) Encadré « Décisions validées » P5/P11/P4/P6-P7 : codes non définis dans B, contenu répété de B:2.3/C ; prend un tiers de page.

### B:4.4 (2/2) Tiroir éclaté (p.29) — la mieux fléchée
- (a) Éclaté : flanc gauche, arrière, flanc droit, avant plein, fond, façade, coulisses gauche/droite tous fléchés avec matériau et dimensions (variante T3 entre parenthèses) — bien. Réserves : avant plein en filaire bleu **derrière** la façade, difficile à distinguer ; flanc droit sans dimensions (inférées = gauche) ; vis par joint en texte (« +4× 3,5×25 / bout ») sans positions ; avant-trou Ø2 seulement dans la séquence ; poignée/push-lock absents ; sens d'ouverture non fléché.
- (a) Face J5+J6→CM3 : J6 et CM3 nommés en vertical minuscule, coulisses = blocs gris **non nommés dans cette vue**, caisse = grand rectangle non nommé (avant plein ?), fond = trait fin non nommé, jeux 13/13 en texte sans lignes de cote, hauteur de coulisse non cotée.
- (a) Coupe Y–Z : arrière « Arr. 11,3 » et « Fac. 15 » en micro-texte, flanc non visible/non nommé, coulisse = bande grise nommée en texte central, vis de fond = 3 traits rouges sans cotes d'espacement, vis façade bleues sans positions, jeu CT3/Tv1 (6 mm) et Tv1 absent du dessin.

### B:4.5 TQ1+PL1/PL2+M8 (p.30)
- (a) Vue nord : PL1/PL2, TQ1, M8, S1, plancher mezzanine, CM8 (fond), E5, Ta5, Ta6, J10h nommés — bien. Non nommés/non dessinés : **J6** (joue est X 435–450, M8 semble en porte-à-faux à gauche), **Ta25** (sous M8 contre CM8), capots V5, vis TQ1 bleues (4, sans étiquette dans cette vue), trous PL rouges (sans étiquette), cordons de soudure fléchés seulement côté PL2, mur hachuré à droite avec « mur X=0 » vertical minuscule. Cote 390 sans dire X 30→420.
- (a) Coupe EST : PL1/PL2 en trait, S1, M8, E5, TQ1 nommés ; plancher étiquette minuscule tronquée, points rouges aux extrémités de TQ1 non légendés, axe « Y' : escalier ← | → cuisine » confus, vis 5×30/4×20 nommées en micro-texte.
- (b) « Cotes clés » répète les cotes du dessin et B:4.2/B:4.4 ; hauteurs libres 173,7/213,7 cotées deux fois (vue + coupe).

### B:4.6 J10b/J10+J10h (p.31)
- (a) Profil bien coté (244, 181,5+62,5, 75/70/509/225/734, chute 62,5×225 nommée, Ø10 d'angle, Ta17/Ta18/Ta6 nommés avec leur étagère, FM2 libre hachuré, PT et M8 en contexte). Réserves : **« F8/F9 derrière CL2 » faux pour F9** (Y 360, hors CL2 Y 250–265) ; CL2 = pointillé vertical à gauche avec étiquette rotée illisible ; E3/E4/E5 non dessinées (seuls les taquets, pointillés au-dessus des taquets non légendés) ; positions des vis arrière 3,5×20 dans Ta17/Ta18/Ta6 non dessinées ; cordon MS / collage chant CL2 non dessinés ; TR3 « derrière FM2 » en micro-texte ; sens du fil absent.
- (b) F6/F7 dessinées dans FM2 mais F8/F9 non dessinées (cohérent avec « derrière », mais F9 devrait l'être).

### B:4.7 Caissons C1–C8 (p.32–33) — le plus grand déficit de fléchage
Le générateur l'admet lui-même : chaque carte porte en micro-pied « Non étiqu. : … », liste **tronquée** dès C1/C2. Comptage des mentions : C1 ≥9 pièces non étiquetées (L1, L2, J14n1, Ta9, Ta19, Ta29a, Ta29b, Tp1a, Tp1…), C2 ≥9, C3 6 (L1, L2, L5, J14n3, Ta7, Ta21), C4 5 (L1, L5, Ta8, Ta14, Ta22), C5 7 (LM, L3, L4, PSb, FPb, FPh, Ta12, Ta13), C6 6 (Ta1, Ta2, Ta15, Ta17, Ta11, Ta23), C7 5 (Ta3, Ta4, Ta16, Ta18, Ta24), C8 4 (J6, Ta5, Ta6, Ta25) — soit **plus de 50 occurrences de pièces dessinées non nommées**, essentiellement les taquets/tasseaux/lisses, c'est-à-dire les pièces de fixation.
- (a) Mini-coupes sans axes, sans cotes, sans échelle (échelles très différentes d'une carte à l'autre), couleurs beige/ocre/sable indiscernables malgré la légende ; les boîtes superposées créent des rectangles qui ne correspondent à aucune pièce (C1 : longues barres L1/L2 qui dépassent à gauche non nommées ; C5 : PP/FM3 et M5/Tv3/FM1 étiquettes superposées/clippées en haut ; C4 : PTa/M4 et J5/J6 superposés ; C3 : Tv1/Tv2 superposés, J5 = point, CM3/J12s3 superposés, façades T1–T3 et coulisses absentes alors que CT1–CT3 sont dessinées ; C6 : fragment J10/CL2/E3 détaché à droite ; C7 : coupe éclatée en deux morceaux ; C8 : PL1/PL2/TQ1/M8 minuscules, S1 absent).
- (a) Sous-titre « Éclaté / coupe, cotes de coupe… » trompeur : ce ne sont ni des éclatés ni des fiches cotées ; les « Pièces & coupes » ne donnent les dimensions que de la marche et de quelques pièces.
- (b) Le texte des cartes (recouvrements, vis/colle par joint, ordre) est en revanche utile et juste ; c'est un résumé de montage, redondant avec les phases du doc C (2.1, 6.1, 7.1–7.2, 8.1, 9.1–9.2, 10.1, 11.1) et avec B:4.1–B:4.6. Sa place serait plutôt en tête du doc C ou en annexe de synthèse, pas comme « atelier » de débit.

## 3. Ampleur du déficit de fléchage — synthèse

- **Calepinages B:3.1/B:3.2** : fléchage des pièces quasi complet en code+dimensions (100 % des pièces dessinées étiquetées), mais **0 % de désignations**, chutes/réserves non étiquetées, origine/face de référence non marquées, cotes internes des formes complexes absentes (gradins, fenêtres CL2, encoches E3/E4, entaille M5), dimensions dessinées arrondies. On peut débiter les rectangles depuis B:3.1+B:3.2 seuls ; on ne peut pas débiter les formes complexes sans B:4.1–B:4.6, et les renvois croisés fiche→atelier ne sont écrits nulle part.
- **Ateliers B:4.1–B:4.6** : pièces principales bien nommées et cotées ; le déficit porte sur les pièces secondaires de fixation (taquets hauts/nez, Tp4b/Tp7a, Ta25, vis et leurs positions), les contextes (J6 en B:4.5, S1/M8 en B:4.4, E3–E5 en B:4.6) et les orientations (face vue, sens du fil, dessus/dessous) presque jamais indiquées.
- **B:4.7** : déficit massif et assumé (>50 pièces non étiquetées, listes tronquées), schémas non cotés.
- **Listes d'achat B:2.1–B:2.3** : références présentes pour les panneaux/frigo, absentes ou incomplètes pour sapin, acier, vis (tête/empreinte/conditionnement/prix), coulisses, garde-corps. Doubles lignes de vis non sommées.

Exemples les plus graves (risque de coupe/perçage faux ou d'oubli) :
1. B:4.1 p.25 : Tp4b et Tp7a absents du dessin J14n (et Tp7a du texte).
2. B:3.1 fiche 6/11 : fenêtres CL2 et entaille FM2 sans positions ; PEv sans sens charnières.
3. B:4.2 : encoches E3 sans position ; vis TQ1 sans cotes X sur le dessin.
4. B:4.3 : bac/robinet PT sans cotes de position ; PS échancrure ambiguë (entailler PS à tort) ; CL2 traverse 18 mm et marge 30 mm non cotées.
5. B:1.1 : EQ-L7/capots/baguette absents, PT/PTa en double lecture, caisses ×175 pour CT3.
6. B:2.3 : vis 4×25 et 3,5×16 en doubles lignes non sommées ; aucun conditionnement.
7. B:4.6 : « F8/F9 derrière CL2 » faux pour F9.
8. B:3.1 fiche 11/11 : sens du fil du plan PT visuellement contradictoire.

## 4. Ajouts / refontes préconisés, par fiche

**Priorité 1 — avant débit (cotes/fléchage manquants à risque)**
- B:4.1 p.25 : dessiner et nommer Tp4b et Tp7a sur J14n ; corriger « Fix. bas » ; rattacher chaque gradin à M1–M4 (et CM1–CM4) ; indiquer face vue + sens du fil sur les deux profils (idem p.24).
- B:3.1 fiche 6/11 : coter les fenêtres CL2 (45/360/30 ; 1083/204/18/192/30) ou renvoyer explicitement « fenêtres : B:4.3 » sur la pièce ; nommer l'entaille FM2 en lisible ; flécher le côté charnières de PEv ; coter l'encoche T3 de J6 ou renvoyer B:4.1.
- B:4.2 : coter la position des encoches E3 (98 mm depuis le bord sud, Y 250–265) ; coter X des 4 vis TQ1 et les emprises PL1/PL2 sur la cornière ; arc d'angle 7,68°.
- B:4.3 : coter bac et robinet depuis les chants de PT (ou reprendre le tableau B:2.5 converti en cotes de bord) ; dessiner contour évier + limite paillasse ; nommer les 4 bords ; coter 18 et 30 sur CL2, dessiner les Ø10 ; refaire PS en montrant PS+PSb+FM3 en plan coté (ou écrire « PS pleine, ne pas entailler »).
- B:1.1 : ajouter EQ-L7, capots V5, baguette chêne, BFr1/BFr2 en lignes ; corriger caisses « 175/175/145 » ; fusionner PT+PTa en une ligne « en L 1220×600 (PTa 150×50) » ; remettre Ta14 à sa place ; ajouter colonne ou renvoi « fiche atelier » pour les pièces à forme ; reprendre le rôle des taquets en désignation courte.
- B:2.3 : sommer les vis par référence (une ligne par longueur, y compris hors lot) ; ajouter tête/empreinte/matériau et conditionnement d'achat (boîte de N) ; spécifier 5×30 TX25 tête large et 4×20 métal ; marquer les lots non définis « à définir — ne pas acheter ».
- B:4.6 : corriger « F8 derrière CL2, F9 libre (Y 360) » et dessiner F9.
- B:3.1 toutes fiches : marquer coin origine + flèches X/Y + face de référence ; étiqueter chutes/réserves avec dimensions et usage (capots, gabarit, essais) ; afficher les cotes exactes sur les pièces ou avertissement « cotes du tableau seules valables » ; légender hachures tiroirs et pointillés d'enveloppe ; renvoi atelier par pièce complexe. Fiche 11/11 : clarifier le sens du fil PT.

**Priorité 2 — lisibilité et doublons**
- Fusionner B:2.2 + B:2.4 + B:2.5 (3 pages aux deux tiers vides) en 1–2 pages, B:2.5 devenant un schéma coté du plan ; ou réinvestir la place en cotes d'achat (prix/fournisseurs sapin/acier/vis).
- B:3.1 fiches 5/11 et 10/11 : les regrouper en encadrés sur les fiches voisines du même matériau, ou assumer « une chute physique = une fiche » en l'écrivant.
- B:4.4 (1/2) : refaire la coupe PTa/M4 à l'échelle avec axes, positions W1/W2, matériaux ; dessiner TQ1 en vrai profil L, S1 et M8 en contexte, capots ; supprimer l'encadré « Décisions validées » (doublon C/B:2.3) au profit du zoom.
- B:4.5 : dessiner J6, Ta25, capots V5 ; étiqueter vis TQ1 et trous PL dans la vue nord ; flécher les deux cordons.
- B:4.4 (2/2) : coter hauteur/position des coulisses, espacement des vis de fond, jeux de façade ; nommer coulisses et caisse dans la vue de face ; rendre l'avant plein lisible (couleur pleine, pas filaire derrière façade).
- B:3.2 : dessiner les barres de marge et BFr1/BFr2, orientation plat/chant par pièce, refente FM1 en section, virgules décimales, étiquettes des tronçons courts en renvoi numéroté plutôt qu'en vertical illisible.
- Couverture : soit flécher la perspective (8–10 étiquettes), soit corriger la légende couleurs et la cote 850 (« face sud Y 850 ; largeurs 550/450 »).

**Priorité 3 — B:4.7**
- Choisir : (i) le déplacer en synthèse du doc C (son contenu texte est un résumé de montage), ou (ii) le refaire en vraies fiches cotées. En l'état, au minimum : supprimer « Éclaté / cotes de coupe » du sous-titre, ne plus tronquer les listes « Non étiqu. », augmenter la taille des mini-coupes en réduisant le texte répété de C, harmoniser les échelles et ajouter axes X/Z. Ne pas le présenter comme plan d'atelier de débit.

*Limites : audit visuel et textuel en lecture seule ; aucune vérification d'exécution du générateur, aucun contrôle structurel, prix/disponibilités non revérifiés. Les cotes citées comme « du modèle » viennent de la lecture de `model/model.py` v15.37.*


---

# Annexe 4 — Documents C et D : utilité et fléchage fiche par fiche


**Périmètre :** PDF C « Fabrication et pose » (25 p.) + PDF D « Suivi » (4 p.), copie lecture seule
`repo-v1537` (commit annoncé 538d98d). **Méthode :** rendu des 29 pages à 170 dpi et extraction
texte uniquement via `/opt/hatch/bin/run-sandboxed` (sorties `rendus1537/C|D|txt`), lecture
visuelle de chaque page rendue, croisement texte avec `model/model.py` (PIECES, FIXATIONS,
ASSEMBLAGES, GARDE_CORPS, MODE_ROUTE), `gen/fiches.py`, `gen/chapters_a.py` (C:1.1–C:1.4),
`gen/chapters_b.py` (C:1.5–C:3.4, D:1.1, D:2.1) et `model/vigilances.json`, lus comme texte.
Aucun code du dépôt exécuté, aucun git dans le dépôt, PNG de `public/pdf-pages` non lus.
**Limites :** audit visuel à 170 dpi sur écran ; les textes en corps ≤ 5 pt (annotations rouges,
paumelles C:1.3, cotes C:1.4/C:1.8) sont à la limite du lisible même zoomés — c'est en soi un
constat pour l'impression A4. Les renvois vers A/B n'ont été vérifiés qu'en cohérence de
numérotation (contenu A/B hors périmètre) ; les cotes du modèle sont prises comme référence.

**Corrections v15.34 vérifiées présentes en v15.37 :** hauteur corde C:1.7 corrigée
(M5 : 1022–1243, M4 : 1522–1576, séparées) ; graduation 2025 → 2030 en C:1.8 ; EQ-L7 défini
(40×40×3 L 42, 4× 4×25 + 2× 4×30, C:2.1/C:3.2/D:2.1 V16) ; platines PL1/PL2 L 260
(Z 1740–2000) partout ; capots V5, finition PT V22 et KC6/lambris présentés comme réglés
de façon cohérente entre C:3.x, D:1.1 et D:2.1. Subsistent en revanche « CM1–CM8 »
(CM5 inexistant : C:1.5, C:2.2, C:3.1 étape 2.1), pitons toit « Z 2138–2476 » en C:3.4
étape 13.1 (recalculé 2147–2476, C:1.7 affiche correctement 2147), et « bouts L1/L2 à
X 1180 » (C:2.2, C:3.2 étape 3.3 : ce sont les *vis* d'extrémité, les lisses vont à 1238,7).

---

## 1. Verdict de la partie C+D

Le doc C est **le document de pose de référence et il est globalement utilisable** : le pas à
pas C:3.1–C:3.4 (8 p. + fiche d'essai) est la partie la plus forte du dossier (ordre, points
d'arrêt, étais, contrôles), C:2.1/C:2.2 donnent la visserie complète du modèle, et C:1.2/C:1.3
sont de vrais zooms cotés. Mais **le fléchage des plans C:1.x est très inégal** : les coupes
C:1.5/C:1.6 nomment la plupart des pièces coupées mais **aucune fixation** ; la vue de dessus
C:1.4 et la feuille de traçage C:1.8 — les deux pages censées servir à tracer/percer —
sont les plus confuses du document (leaders croisés, symboles non cotés, légende fausse en
C:1.8) ; C:1.7 dessine la corde sans coter un seul piton ; C:1.9 mélange descente de charges
(schéma sans pièces nommées, flèche Tv5 contradictoire) et mode route (iso non fléchées).
Aucune page n'est totalement inutile, mais **4 pages sont redondantes ou à refondre**
(couvertures C/D identiques, C:1.1 doublon pauvre de C:1.2+C:1.3+C:1.8, C:1.5/C:1.6 doublons
partiels des coupes A, D:1.1 p.1 doublon de synthèse sans schéma). Le doc D est **à jour et
cohérent** (15 vigilances ouvertes = vigilances.json), mais il ne contient **aucun schéma** :
« zones » D:1.1 et suivi D:2.1 sont des tableaux qui renvoient ailleurs, sans date, sans
responsable, sans case de validation par point.

**Ampleur du déficit de fléchage (estimation fiche par fiche, §3) :** sur les 10 pages de
dessin C:1.1–C:1.9, environ **60–70 % des éléments dessinés portent un code**, mais seulement
**~25 % des fixations dessinées sont typées + localisées sur la page même** (le reste exige
C:2.1 ou n'existe nulle part : pitons, charnières Ø35, push-locks, coulisses, paumelles PP
en détail, vis de capots/lambris/crédence, tringle). Les cotes de traçage/perçage directes
sont suffisantes en C:1.2, C:1.3 (partiel), C:1.4 p.2 (tableau Tp) et C:1.9 p.2 (BFr) ;
insuffisantes en C:1.1, C:1.4 p.1, C:1.7, C:1.8.

## 2. Tableau d'utilité page par page

Légende : **IND** indispensable fabrication/pose · **UTI** utile compréhension/contrôle ·
**RED** redondant · **CONF** confus/trompeur en l'état. Doublons : A = plans/légendes,
B = débit/ateliers (B:4.1–B:4.7).

### Document C (25 p.)

| Page | Fiche — titre / contenu | Utilité | Justification courte ; doublons |
|---|---|---|---|
| 1 | Couverture + sommaire + iso SE + repères | UTI | Sommaire exact, repères X/Y/Z utiles. Iso non fléchée (corde, main courante, mezzanine, évier, PP sans noms) : décorative. Identique à couverture D (et A/B présumées). |
| 2 | C:1.1 Fixation murale vue EST d'ensemble (ossature, FM1–FM3, Tm6, EQ1–EQ4, Fen-S/C, S1) | **RED/CONF** | Vue trop petite (Z 0–2960), vis non numérotées, ossature mostly non nommée. Doublon pauvre de C:1.2+C:1.3 (zooms) et C:1.8 (mur complet). Ne sert ni à tracer ni à comprendre mieux que les zooms. |
| 3 | C:1.2 Zoom FM1, FM2, Tm6 (vis 5×80 cotées Y/Z, distances vis–bord) | **IND** | Seule page où F1–F9/F14–F15 sont localisées graphiquement. Manquent n° F sur les symboles. |
| 4 | C:1.3 Zoom FM3 + EQ1–EQ4 + coupe de dessus équerre/PP/jeu 3 | **IND** | Équerres, paumelles PP, pare-vapeur/Tescon expliqués. Coupe de dessus exemplaire ; élévation pauvre (vis d'équerre non dessinées). |
| 5 | C:1.4 p.1 Fixation au sol et sous M8, vue de dessus (23 vis 5×70, Tp, TQ1, M5, W, évier) | **IND mais CONF** | Page de traçage sol indispensable, mais mezzanine hachurée couvre la moitié, leaders croisés/faux, symboles minuscules. À refondre (voir §3). |
| 6 | C:1.4 p.2 Tableau Tp1a–Tp7b (emprises, vis vert./horiz. décalées) | **IND** | Modèle du genre : coordonnées complètes. Page à moitié vide (tableau seul) : y ajouter un schéma de principe Tp. |
| 7 | C:1.5 Coupes A (Y 200) et B (Y 700) | UTI (RED partiel) | Bonne lecture des appuis (frigo, penderie, tiroirs), pièces coupées nommées. Doublon partiel des coupes A:3.1/A:1.x ; aucune fixation, fantômes non nommés. |
| 8 | C:1.6 Coupes C (X 405) et D (Y −600, évier/KC6/lambris) | UTI/**IND** pour coupe D | Coupe D = seule vue évier+parements en section. Coupe C utile (nez/platines). Mêmes défauts que C:1.5. |
| 9 | C:1.7 Garde-corps corde M4+M5 + main courante volée 2 (V15) | **IND** (principe) / CONF (exécution) | Géométrie et point d'arrêt clairs, hauteurs corrigées. Mais aucun piton coté, lisse/chevrons absents : inexécutable en l'état (assumé V15, à dire plus fort sur le dessin). |
| 10 | C:1.8 Feuille de traçage mur + sol, cotes cumulées | **IND mais CONF** | L'idée (plan unique d'implantation) est la bonne ; l'exécution ne permet pas de tracer sans C:1.2/C:2.1 : graduations rares, vis non cotées, légende symboles fausse. À refondre en priorité. |
| 11 | C:1.9 p.1 Descentes de charges + iso SE/NE mode route | UTI/CONF | Intention pédagogique bonne ; schéma de gauche sans pièces nommées et flèche Tv5→sol contradictoire ; iso quasi non fléchées. |
| 12 | C:1.9 p.2 Lot mode route coté (BFr, socle, tranche PT/évier, vue NORD M5/M8 vs E3–E5) | **IND** | Meilleure page de détail du doc C : cotée, fléchée, tableau récap. Modèle à généraliser. |
| 13–15 | C:2.1 Tableau fixations et assemblages (3 p.) | **IND** | Exhaustif vs modèle (FIXATIONS+ASSEMBLAGES, totaux). Limites : positions groupées sans coordonnées pour ~200 vis d'assemblage, fixations hors modèle absentes (voir §3). |
| 16 | C:2.2 Avant-trous et contrôles | **IND** | Clair, chantier-compatible. Manquent 6×90, pitons, Ø35, paumelles, push-locks. |
| 17–18 | C:3.1 Pas à pas phases 0–2 (décisions, atelier, prémontages) | **IND** | Jalon pré-débit, ordre atelier, renvois B. Doublon assumé avec ateliers B:4.x (renvois, pas recopie : sain). |
| 19–20 | C:3.2 Pas à pas phases 3–5 (mur, sol, CL2/Tv6, cuisine, plan) | **IND** | Étais, Tescon, ordre CL2→Tv6→L7→cadre→PT bien séquencé. |
| 21–22 | C:3.3 Pas à pas phases 6–9 (J5+J6, volée 1, M5, volée 2) | **IND** | Montage à blanc 7.1, collage 7.2, barrière provisoire : cœur du chantier. |
| 23–24 | C:3.4 Pas à pas phases 10–13 (M8/S1, aménagements, frigo, corde, route, essais) | **IND** | Points d'arrêt et réception bien placés. « Z 2138 » à corriger. |
| 25 | C:3.4 Fiche d'essai et de réception imprimable | **IND** | À cocher, critères différenciés. Manquent seuils corde/plan chiffrés (assumé « à fixer ») et ligne main courante chiffrée. |

### Document D (4 p.)

| Page | Fiche — titre / contenu | Utilité | Justification courte ; doublons |
|---|---|---|---|
| 1 | Couverture + sommaire (iso identique C) | RED | 1 page pour 2 fiches ; sommaire utile, iso décorative non fléchée. |
| 2 | D:1.1 p.1 Zones sous plan (3 zones) + points d'arrêt/ouverts cuisine | UTI (RED partiel) | Synthèse décisionnelle à jour (V21/V22/KC6 réglés, charnières/V15 en point d'arrêt). Aucun schéma de zones malgré le titre ; recoupe C:3.1 étape 0.1 et D:2.1. |
| 3 | D:1.1 p.2 Mémo après fabrication (finitions, équipements, rappels) | **IND** (fin de chantier) | Checklist unique post-structure, très pratique. Recoupements avec C:3.4 phases 12–13 assumés. |
| 4 | D:2.1 Points de vigilance ouverts (13 À VÉRIFIER + 2 OUVERT) | **IND** | À jour vs vigilances.json, 1 action/point, ancre astérisque. Pas de date/responsable/case validation ; les 11 réglées masquées (renvoi json/index web, pas imprimable). |

## 3. Fléchage / légende exhaustif, fiche par fiche

Convention : **(a)** indispensable construction (pièce, fixation type+position, cote de
traçage/perçage, jeu, étai, point d'arrêt, ordre) manquant/ambigu/faux ; **(b)** utile
compréhension. « Nommé » = code + désignation retrouvables sur la page (dessin ou légende).

### C p.1 — Couverture
- (b) Iso SE : aucun élément nommé (marches, J5+J6, PP, T1–T3, PT/évier/robinet, frigo
  masqué, corde en V, main courante = gros trait noir en haut, mezzanine hachurée, ossature).
  Cotes 1250/850/2030 sans dire à quoi elles se rapportent (850 = face sud, pas une largeur :
  risque déjà signalé en v15.34 sur A:1.1, ici entretenu). Cartouche « L 850 × P 1250 » ambigu.
- (b) Légende couleurs incomplète vs dessins C (violet BFr, jaune Tp, rouge/bleu vis, cyan KC6,
  ocre lambris/sapin non annoncés).

### C:1.1 (p.2) — Fixation murale d'ensemble
Nommés : FM1, FM2, FM3, Tm6, EQ1–EQ4, V1, V3, TR2, TR3, Fen-S, Fen-C, S1 (mezz.), sol.
- (a) **Vis F1–F15 dessinées (points rouges) mais jamais numérotées** : impossible de relier
  un symbole à C:2.1 sans compter. Équerres EQ : 2 points noirs par équerre, symbole différent
  de la légende vis 4×30 (brun) — les 16 vis 4×30 ne sont pas dessinées comme telles.
  Légende vis annonce « + 2 sur L7 (MC1) » : **L7 et ses 2 vis 5×80 absents du dessin**.
- (a) Ossature dessinée non nommée : MC1, MC2, TR1, TR4, TR5, TR6, TR7, TR8, LB (9 éléments
  orange), alors que MC1/MC2 conditionnent L7 (V21). Fenêtres nommées sans cotes Y/Z.
- (a) Graduations quasi absentes : Y = 860/805/400/0, Z = 0/1104/1329 seulement ; cotes
  400+400 et 1104 sans origine explicitée. Tm6 sans cote d'extrémité (Y 375–551,2).
- (b) Leader V1 aboutit sur TR2/R1, leader FM2/TR3 croisés ; point noir d'ancrage des leaders
  sur FM1/FM2/Tm6 indiscernable d'une vis. *V10 en tête sans explication sur la page.
- Verdict : page à supprimer ou transformer en vrai plan d'ensemble coté (voir §5).

### C:1.2 (p.3) — Zoom FM1/FM2/Tm6
Nommés : FM1, FM2, FM3 (partiel), Tm6, V1, V3, TR2, TR3 ; vis 5×80 cotées en Y
(60/160/260/360, 417, 500/600/700/790) et Z (997, 1033, 1295, 1318), distances vis–bord
annotées (10/17/18, 22/60–40, 17,5/11). C'est la référence traçage mur.
- (a) **N° F1–F9, F14, F15 absents sur les symboles** (renvoi global C:2.1) : risque d'inversion
  F1 (V1) vs F2–F5 (TR2). Ajouter l'étiquette F à côté de chaque symbole, coût nul.
- (a) Extrémités des tasseaux non cotées directement (FM1 Y 400–800, FM2 Y 0–400 déductibles
  des 400+400 ; Tm6 176,2 coté mais origine Y 375 non étiquetée, graduation 551,2 orpheline).
  Épaisseur 27 et jeu/ Tescon non dessinés (vue EST : X invisible, à rappeler en note).
- (b) Fen-S bleue non nommée, montant orange à droite (MC1) non nommé, FM3 noir à gauche
  nommé mais hors sujet, points noirs d'ancrage leaders confondables avec des vis,
  annotations rouges en ~4,3 pt illisibles en A4. Légende « gris : EQ1–EQ4 » alors qu'aucune
  équerre n'est sur la page (copier-coller de légende).

### C:1.3 (p.4) — Zoom FM3 + EQ1–EQ4
Nommés : FM3, FM1 (partiel), EQ1–EQ4 (Z 220/445/670/890 cotés), V3 (Y 838–873), paumelles PP
(Z 180/565/950, en bleu minuscule), coupe de dessus : V3 80×35, FM3 27×45, PP, jeu 3,
aile 25/aile 20, pare-vapeur + Tescon, Fen-S Y 873, vis 4×30 (1 par aile dessinée).
- (a) Élévation : les **16 vis 4×30 ne sont pas dessinées** (2 points par équerre, sans type) ;
  positions des vis dans les ailes seulement en note (13 chant X 0 / 10 bord V3) et coupe
  de dessus (1 vis par aile alors qu'il y en a 2 : entraxe vertical des 2 vis non coté).
- (a) Paumelles PP : type, vis (4×16 PP / 4×25 FM3, C:2.1) et sens d'ouverture absents de la
  page ; étiquettes « Z 180/950 » en ~3,8 pt. Jeu PP/FM3 coté en coupe (3) mais pas en élévation.
- (b) Traverse orange en haut à gauche non nommée (TR4), FM1 et ses 2 vis 5×80 visibles sans
  n° F, cote 45 en bas sans dire Y 805–850. Légende renvoi EQ « voir C:1.1 » au lieu de C:2.1.

### C:1.4 p.1 (p.5) — Sol et sous M8, vue de dessus **[page la plus confuse]**
Nommés (légende + leaders) : L1–L5, LM, TQ1, PL1, PL2, PT, PTa, L7, AP1–AP4, Tv5, Tp1–Tp7
(jaune, étiquettes ~4,1 pt), EVIER, Ø35 rob., MC1, MC2, mur. Vis typées par couleur :
5×70 (23), 4×20 TQ1 (4), 4×40 (M5 + Tp), 4×50 (W + Tp).
- (a) **Leaders faux ou invérifiables** : AP3/AP4 pointent dans la mezzanine hachurée en haut
  à droite ; L7/AP1 pointent le mur ; PT pointe l'évier ; PL1/TQ1/PL2 leaders quasi confondus
  sur l'oblique ; Tv5/L4/PTa/AP2 en faisceau illisible vers Y 205–300 ; LM/L5 croisés ;
  L2/L3 en bas indiscernables (L2 Y 793,7–838,7 et L3 Y 805–850 se recouvrent en projection).
  La mezzanine hachurée (non nommée sur la page) couvre ~40 % de la vue et masque PT/AP.
- (a) **Fixations dessinées non cotées ou absentes** : vis sol 5×70 cotées en chaîne pour
  L1/L2/L3/L4 (X) et LM/L5 (Y) mais **Y des vis L1 (333,8) / L2 (816,2) non étiquetés** ;
  vis Tp horizontales 3,5×25 (20) **non dessinées** (seules les verticales, détail p.2) ;
  vis TQ1 cotées en X (100/190/280/350) mais **Y sur l'oblique non coté** (Π+21,5 modèle,
  écart B:4.2/C:1.4 signalé en v15.34 toujours non tranché sur la page) ; M5→FM1 (3× 4×40)
  et W1/W2 (2× 4×50) sans étiquette W/M5 sur les symboles ; équerres AP1–AP3, pions Ø8,
  vis L7→MC1, vis PT←L7/Tv4/Tv5/Tv6, languettes évier : **absents**.
- (a) Pièces dessinées non nommées : J14n/J12s (dont le décalage 11,3 est l'objet de la page),
  J5+J6, CL2, CM1–CM3, PS/PSb, FM1 (sous M5), M4/M5/M8, frigo, BTv/FAP2/JEv/FTk/PlEv.
  Cotes 363/378/402,7/510/788,7/390 sans libellé (longueurs de lisses déductibles seulement).
- (b) Renvois légende « voir A:1.2, A:1.3 » identiques pour presque tout (y compris PL1/PL2,
  EVIER) : non spécifiques, le détail utile (B:4.5, C:1.6, C:1.9) n'est pas cité.
  « Tirets : cachée » alors que le fond est gris plein. Contraste couleur vis (bleu/violet/rose)
  perdu en impression N&B atelier.

### C:1.4 p.2 (p.6) — Tableau Tp
- (a) Rien à redire sur les données (emprise, vis vert./horiz., pose avant M1/M2). Manquent :
  schéma de principe (sens de la vis horizontale, paroi traversée), avant-trou Ø2 et colle D3
  rappelés seulement en note/C:2.1, ordre Tp4a/b vs CT1 (5,7 mm) sans dessin.
- (b) Page à moitié vide : y loger le schéma Tp + coupe C1/C2 fermés.

### C:1.5 (p.7) — Coupes A/B
Nommés : la plupart des pièces coupées (M3–M5, M7, E3/E4, J5/J9/J10/J10b, Ta2/Ta4/Ta7–Ta10,
Ta17/Ta18/Ta20–Ta22, CM1–CM4, CT1–CT3, PT, L5/L7/LM, Tv2/Tv4/Tv5, BTv, FM1/FM2, FPb/FPh, PS,
Tp5b, FRIGO, BFr2, Mezz.). Légende groupée (M1–M8, CM1–CM8 [faux], E*, Ta*, CT1–CT3).
- (a) **Aucune fixation dessinée** (vis Ta, coulisses, équerres AP, vis sol/mur, push-locks) :
  coupe de compréhension, pas de fabrication — à assumer dans le titre/sous-titre.
- (a) Fantômes non nommés : marches/caissons en arrière-plan (M1/M2/M6/M8, E5, TQ1/PL, J6,
  T1–T3/PP, J12s/J14n en coupe B), mezzanine = 1 bande hachurée (plancher 2016–2030 et S1
  1934–2016 non distingués, rive 1905 absente). BFr2 = micro-carré noir au pied du frigo,
  leader traversant toute la page, violet invisible.
- (a) Jeux/appuis non cotés : jeu frigo (64/19/37), jeu tiroirs 13,0, appui J8/J9 sur PT,
  hauteur libre sous mezzanine. Cotes présentes rares (430/450, 818, 362,7, 435/450…).
- (b) Leaders Ta vers des points de 18 mm illisibles en A4 ; axes Z à graduations éparses
  (0/818/882/975/1045/1110/1314/1554) sans grille de lecture.

### C:1.6 (p.8) — Coupes C/D
Nommés : coupe C (M5–M8, E3–E5, Ta1/Ta3/Ta11/Ta15/Ta23–Ta25, CM6–CM8, CL2, PP, PS/PSb, L3/L4,
Tv3, PT/Tv6, TQ1, PL2, FRIGO, JEv, PlEv, Ta27/Ta28, Mezz.) ; coupe D (EVIER, ROBINET, PT, Tv4,
L7, KC6, Fen-C, TR6/TR7/TR8, Lambris, PEv, FTk, PlEv, Plth, LB, Mezz.).
- (a) Fixations absentes : vis PL2→S1 (Z 1965/1990), TQ1→M8, capot V5 (absent du dessin alors
  que PL2 dépasse), charnières PEv, languettes évier, vis Ta/E, coulisses.
- (a) Leaders ambigus coupe D : ROBINET aboutit près de KC6 (robinet = pointillés bleus
  minuscules), Lambris aboutit sur le bord mezzanine, FTk/PEv/Plth pointent des fantômes
  d'escalier en arrière-plan. KC6 : légende « Z 900→~1479 » vs note « Z 900–1222 sous Fen-C »
  vs dessin (900–1222 à Y −600) : les trois sont vrais selon Y, mais la page ne l'explique pas.
- (b) PL1 absent (normal à X 405, non dit), S1/plancher mezzanine non distingués, cotes
  487/540/595/511/1170 et 435/600 sans libellé, « mur X<0 » vertical illisible.

### C:1.7 (p.9) — Garde-corps corde + main courante
Nommés : M4, M5, Tv3, J5, V3, décroché toit, corde A-GC5, hauteurs M5/M4, Fen-S (note) ;
vue mur : M5–M8, Mezz., R1, TR1, V1, V3, Fen-C, Fen-S, plafond 2870, A-GC3, A-GC4, main courante.
Tableau ancrages + point d'arrêt : exemplaires.
- (a) **Aucun piton coté** : X des 5 pitons M5 (58/143/228/313/398), 2 pitons M4 (490/590),
  8 pitons toit (32/106/185/270/355/440/540/640) lisibles seulement à l'axe X (0/200/400/600/800).
  Y (821/825/850) en tableau mais **aucune vue de dessus** pour les implanter ; type/longueur
  pitons M5 (longs, prise M5+Tv3), M4 traversants + rondelle + écrou borgne : **non dessinés**
  (note modèle seulement). Lisse d'ancrage toit, chevrons, membrane, Tescon : absents
  (la ligne brune est le décroché, pas la lisse). Extrémités de corde (départ/arrivée,
  tension/arrêt) non marquées : la corde semble boucler sur le toit.
- (a) Main courante : déport X 60, 3× 6×90, supports/embouts, longueur 800 (achat) vs ~595
  droite : en note seulement, **invisibles en élévation Y–Z** ; A-GC3/A-GC4 = 2 points alors
  que 3 vis ; phase « 3.2 » au tableau vs « poser après essai 10.1 » en note (repérage en 3.2,
  pose en 10.1 : à écrire dans le tableau). Volée 1/est ouverts : dit en note, pas dessiné
  (pas de zone rouge sur M1–M4/est).
- (b) Vue mur : TR2/TR3 orange non nommés, corde écrasée en trait vertical sur V3/Fen-S
  (confus), encadré A-GC5 sans leader, J5 étiquette verticale illisible, Tv3 hachuré sous M5
  sans cote Y 808–835 (axe pitons Y 821).

### C:1.8 (p.10) — Feuille de traçage mur + sol **[à refondre]**
Nommés mur : ossature (V1/V2/V3, MC1/MC2, TR1/TR4–TR8, R1, LB ; TR2/TR3 en repères décalés),
Fen-S/Fen-C, FM1/FM2/FM3/Tm6/L7, KC6, lambris, ressaut 11. Sol : LM/L1–L5, AP1–AP4, BFr1/BFr2,
J5/J6/CL2 (étiquettes minuscules). Symboles : rouge mur, bleu sol, violet BFr, vert/violet
A-GC3/A-GC4, triangle toit.
- (a) **Légende symboles fausse** : « ○ rouge = 5×80 (F1–F15 + 2 L7/MC1) » alors que F10–F13
  sont les équerres EQ (vis 4×30) — les 4 points rouges sur FM3/V3 ne sont pas des 5×80.
  De même A-GC3 « 3× 6×90 » = 1 carré vert, toit X 32 = 1 triangle sans les 7 autres pitons.
- (a) **Graduations insuffisantes pour tracer** : mur Y = 850/417/205/0/−195/−950,
  Z = 0/855/975/1104/1329/2030 (1033 en graduation cachée) ; sol X = 0/450/836/1240,
  Y = −920/−350/0/250/562,5/850. Aucune cote d'extrémité FM1 (Y 400–800, Z 1015–1104),
  FM2 (Y 0–400, Z 975–1045), FM3 (Y 805–850), Tm6 (Y 375–551,2, Z 1284–1329), L7 (Z 855–882),
  fenêtres, ossature (largeurs), parements KC6/lambris (zones pointillées sans cotes Y/Z,
  lambris dessiné aussi derrière l'escalier en haut à gauche contrairement à « 0 derrière »).
  Vis mur/sol : points sans coordonnées (il faut C:1.2 + C:2.1 + C:1.4 pour les placer).
- (a) Sol : AP3 sans rectangle visible, AP2 étiquette sans pièce (sous L1), J14n/J12s/CM/J6
  emprise, Tp, PS, frigo, PT/AP cadre, nez oblique (texte seul, non dessiné au sol/mezzanine)
  absents ; « marge 58,7 » sans libellé (vis L2 X 1180 → bout 1238,7). Origines : Y=0 rouge
  au mur et au sol, X=0 rouge au sol, mais pas de croix d'origine cotée ni de sens de lecture
  « cumulé » expliqué (Y croît vers la gauche au mur, vers le bas au sol).
- (b) MC1/MC2 étiquettes noyées dans le pointillé KC6, TR2/TR3 décalés hors de leur traverse,
  pointillés parements en N&B = gris uniforme, textes 4–4,7 pt.

### C:1.9 p.1 (p.11) — Descentes de charges + iso route
- (a) Schéma gauche : **aucune pièce nommée sur le dessin** (masse grise : J5+J6/CL2/M5–M8/E3–E5/
  PT/L7/Tv4/Tv5/Tv6/AP1–AP4/FRIGO/TQ1/PL1/PL2 indiscernables) ; flèches sans origine/destination
  précise. **Flèche rouge Tv5 → sol** contredit « RAIDISSEUR SEUL (0 appui au sol !) » écrit à
  côté. Flèche L7 aboutit dans le vide (pas sur Tv6/Ta26/EQ-L7/CL2, non fléchés). AP3/AP4
  fusionnés, AP1/AP2 absents, frigo non nommé (jeu 19/37 non coté), M8 flèche descendante
  depuis la mezzanine (sens d'effort ambigu).
- (a) Iso SE/NE : seuls push-locks T1–T3/PP/PEv, M5, M8, E3–E5, évier, BFr sont fléchés ;
  tout le reste (marches, joues, PP, PT, robinet, frigo, mezzanine, PL/capots absents des iso)
  non nommé. Leader push-lock PP aboutit sur le chant noir de J5+J6 (PP non visible en SE),
  BFr1/2 leader aboutit au sol devant le frigo (butées cachées), E3–E5 leader sur 1 étagère,
  M8 leader sur les hachures mezzanine. Positions exactes des push-locks non cotées
  (ni ici, ni C:2.1, ni C:3.4).
- (b) Mezzanine flottante hachurée sans S1/nez, échelle/axes absents sur iso.

### C:1.9 p.2 (p.12) — Lot mode route coté
Nommés et cotés : BFr1/BFr2 (120, 330 libre, X 600 façade, vis 4×40), socle/grille/porte,
BFr 18×18, retrait 80–100, plancher 24 (hachuré non nommé), tranche PT/Tv4/BTv, languette
20×2 + 3,5×16, inox/silicone, E3/E4/E5 vs M5/M8 (vue NORD), tableau lot route.
- (a) Positions Y des 4 vis BFr non cotées (points à ±25 des bouts, déductible), X 520–538
  non coté (axe 520 seul) ; 4 languettes évier : **positions le long de la découpe absentes**
  (1 coupe = 1 languette, les 4 où ?) ; AP1/JEv et CL2/AP2 étiquettes groupées sur des
  rectangles ambigus ; vue NORD : J6/J10/J10h, CM6/CM7/CM8, TQ1, Ta1–Ta6/Ta17/Ta18 dessinés
  non nommés, barre brune sous E3 (Ta15) visée par le leader M5 (M5 est derrière, en pointillés
  quasi invisibles).
- (b) Socle frigo gris non nommé, rebord évier/silicone (vert) sans leader, « 40 chant avant »
  et « 10 avant Tv4 » à la limite du lisible.

### C:2.1 (p.13–15) — Tableau fixations/assemblages
- (a) **Positions non coordonnées** pour l'essentiel des assemblages : Ta-J (23 vis), Ta-CM (50),
  E-Ta (19), Coul. (36, aucun Z de coulisse), M1-Ta/M2-Ta (12+12, aucun plan de perçage des
  lamages), CT-fl/av/fd, T-CT, PT-cad/PT-Tv4, Cuis., PlEv-Ta : quantité + principe, pas de
  cote d'implantation (renvoi implicite B:4.4/B:4.7). L7 : « pos. X/Y avant 4.1 » sans valeur
  (C:1.8 dessine Y −184/−171, Z 868,5 sans le dire).
- (a) **Fixations absentes du tableau** : pitons corde (15) + lisse toit, main courante 3× 6×90
  + supports, charnières Ø35 PEv + embases, paumelles PP (vis 4×16/4×25 citées en remarque,
  non comptées), push-locks (5), tringle + brides, baguette chêne M4/PTa, capots V5 (seule
  barre arrière comptée, fabrication/vis des joues absentes), lambris/crédence KC6, FP tasseau
  option, Tv3 (collé seul ?), assemblages directs J14n/J12s/J6/CL2/CM (hors Ta/Tp).
  Totaux « comptes exacts » donc exacts pour le modèle, pas pour l'ouvrage complet.
- (b) Astérisques *V3 *V6 *V9 *V11 *V21 en tête p.13 sans légende sur la page (renvoi D:2.1
  seulement en couverture) ; codes §7a/§7b/§7c/P6/P8/P9/P11-5b non définis dans C ;
  « var. §7b 68 mm » (F10–F13) inexpliquée. Texte ~6,1 pt : lisible, mais dense en atelier.

### C:2.2 (p.16) — Avant-trous
- (a) Absents : 6×90 main courante, pitons (perçage M4/M5/toit), Ø35 charnières (Forstner,
  profondeur, entraxe embases), paumelles 4×16/4×25, push-locks, tringle, lambris/KC6.
  « Bouts L1/L2 à X 1180 » faux (vis). « Taquets→CM1–CM8 » faux (CM5). Soudure renvoi
  « B:4.4–B:4.5 » alors que TQ1/PL est B:4.5.
- (b) Sinon page claire ; y ajouter colonne « profondeur/butée » (déjà en remarques éparses).

### C:3.1 (p.17–18) — Phases 0–2
- (a) Étape 1.1 : débit PEv non listé (PP, T1–T3, caisses, BTv/FAP2/PlEv oui ; PEv, JEv/FTk/Plth
  en 1.2) — risque d'oubli CP 15. Étape 2.1 : « Ta9…Ta25 sur CM1–CM8 » (CM5), positions des
  taquets renvoyées B:4.4 sans cote de contrôle sur place ; lamages M1/M2 « si collage définitif »
  vs trappe M2 : décision non tranchée dans le pas à pas. Charnières Ø35 : test en 2.1 mais
  perçage PEv non localisé (Z des charnières absents de C, renvoi A:4.5).
- (a) Aucun schéma d'ordre/étai dans C:3.x (tout texte) : prémontages à plat 2.1, sens des
  joues uniques, faces de référence non illustrés.
- (b) Renvois B:4.1–B:4.6, A:4.5, C:1.4 p.2 cohérents ; cases à cocher par étape (pas par
  sous-opération) ; pas de colonne durée/2e personne sauf 6.1.

### C:3.2 (p.19–20) — Phases 3–5
- (a) Étape 3.2 : pré-pose A-GC3/A-GC4 « avec patchs Tescon » avant lambris, mais supports/
  tirefonds 6×90 non décrits (percer en 3.2 ou repérer seulement ? C:1.7 dit pose après 10.1).
  Étape 4.1 : étai CL2 (type, point d'appui, angle) non dessiné ; réservations câbles/VMC
  sans emplacement coté ; KC6 mentionnée en 4.1 alors que pose après PT/escalier (D:1.1) :
  risque de pose anticipée. Étape 5.1 : contrôle flèche PT « charge simulée C7–C8 » sans
  charge/seuil (renvoi essais C:3.4, charge plan « à fixer »).
- (b) « Bouts X 1180 » (voir ci-dessus) ; nez oblique Y = 6/30/55/61 arrondi vs C:1.8
  6,1/30,3/54,6/60,7 : harmoniser.

### C:3.3 (p.21–22) — Phases 6–9
- (a) Étai J5+J6 (6.1) et barrière provisoire (9.2) : **aucun schéma, aucune cote d'implantation**,
  type d'étai/barrière non spécifié (sécurité chantier). Montage à blanc 7.1 : appuis provisoires
  volée 2 non décrits. Étape 9.1 : « glisser E4 à travers CL2 » sans jeu/sens illustré ;
  CM6/CM7/Ta11/Ta23/Ta24 enchaînement dense, facile d'inverser.
- (b) Renvois B:4.7 (caissons) pertinents ; « Ta25 sous M8/E5 173,7 mm » sans schéma d'accès.

### C:3.4 (p.23–25) — Phases 10–13 + fiche essai
- (a) Étape 10.1 : main courante posée sans détail supports/embouts/vis (renvoi C:1.7 incomplet) ;
  capots V5 posés sans schéma de fabrication (renvoi B/D). Étape 11.1 : tringle « vis 3,5×16
  côté J6 » (brides ? cale FM1 ? modèle laisse 2 options), poignées/loquets sans position.
  Étape 12.3 : charnières Ø35 « embases X 548 dans AP1, jeu 3–4 » sans Z ni entraxe.
  Étape 13.1 : « Z 2138–2476 » faux (2147), pitons/lisse/tension toujours ouverts (point
  d'arrêt clair, mais pas de fiche de relevé chevrons à remplir). Essais : charge plan et
  traction corde sans seuil chiffré, fiche p.25 sans ligne « charge appliquée » pour PT/corde.
- (b) Fiche essai exemplaire sinon ; ajouter date/version, n° de série des mesures par marche
  (M1–M4 groupées : 1 mesure pour 4 marches insuffisante).

### D p.1 — Couverture
- (b) Même iso non fléchée que C ; sommaire D:1 p.2 / D:2 p.4 exact (D:1.1 fait 2 p., non dit).

### D:1.1 p.1 (p.2) — Zones + points ouverts
- (a) **Aucun schéma** malgré « zones » : plages Y chevauchantes (Escalier 223→300 et Frigo
  −345→250 se recouvrent 223–250 ; Meuble −920→−350 vs frigo −345 : trou −350/−345) sans
  dessin pour trancher. Pièces citées (Tv6, AP2, FAP2, J8/J9, BTv, PEv, FTk, PlEv, Plth,
  BFr1/2) sans renvoi plan par ligne (seul A:4.2/A:4.5 en titre).
- (a) Points ouverts : pas de date, responsable, échéance/phase butoir par ligne (charnières
  avant 2.1 dit, robinet/poubelle sans phase), pas de case validation. « Robinet h ≤ 302+0,84·x »
  formule non expliquée (x = ?). PlEv « Z 55–67 » vs modèle 55–66,3.
- (b) Statuts RÉGLÉ/POINT D'ARRÊT/À acheter clairs et à jour ; recoupe C:3.1 0.1 (doublon utile).

### D:1.1 p.2 (p.3) — Mémo après fabrication
- (a) KC6/lambris/capots/détecteur : aucune cote de pose dessinée (ressaut 11, décaissé 2,
  capots 65×200×15,3 en texte seul, renvoi B:2.3 pour détecteur). Push-locks « à acheter »
  sans référence/position (idem C). Éclairage/VMC et prise frigo « déjà en place » : à vérifier
  sur place, pas de relevé joint.
- (b) Checklist à cocher très utilisable ; ajouter colonne date/validation.

### D:2.1 (p.4) — Vigilances ouvertes
- (a) 15 lignes = vigilances.json (13 À VÉRIFIER + V15/V26 OUVERT) : **à jour**. Mais :
  aucune date d'ouverture/échéance, responsable, phase butoir, case « levé le / par » ;
  ancres astérisque (A:1.1, C:2.1…) sans renvoi à l'étape C:3.x où agir (sauf quelques-unes) ;
  V11 « Lc2/Lc3 » codes anciens non définis ; V24 solives non localisées noyées en fin de ligne.
- (b) Les 11 réglées masquées : renvoi `model/vigilances.json` + index web = **non imprimable
  chantier** ; en cas de doute sur place (ex. V5 capots, V22 finition) il faut D:1.1/C:3.4.
  Couvertures annoncent « *Vn détaillés en D:2.1 » : faux pour les réglées.

## 4. Lisibilité sur chantier (A4 imprimé, atelier)

- **Format :** A4 paysage (lib.py), titres 12 pt, notes 7 pt, tableaux C:2.1 6,1 pt /
  C:2.2 6,15 pt / pas à pas ~6,4 pt : lisibles à bout de bras, corrects en atelier.
  En revanche annotations de dessin à **3,8–5,4 pt** (paumelles C:1.3, vis–bord C:1.2,
  étiquettes Tp C:1.4, cotes C:1.8, leaders C:1.5/C:1.6) : **illisibles en A4** sans loupe,
  surtout en N&B et sous éclairage d'atelier. Règle à appliquer : aucun texte porteur
  d'une cote < 6 pt ; sinon tableau à côté.
- **Contraste/couleur :** l'information par couleur seule (vis bleu/violet/rose/vert C:1.4,
  rouge/bleu/violet C:1.8, violet BFr, cyan KC6, orange ossature, gris pièces) ne survit pas
  à l'impression N&B ni aux photocopies. Chaque symbole doit porter son type en texte
  (ex. « 5×70 » à côté du point) ou une forme distincte. Gris sur gris (pièces #d6d6d6/#e6e6e6,
  fantômes, hachures mezzanine) : contours perdus en N&B.
- **Blanc perdu :** C:1.1, C:1.4 p.2, C:2.1 (3 p.), C:2.2, C:3.1–C:3.4 (chaque fiche 2 p. dont
  ~40 % de blanc), D:2.1 : la pagination par fiche gaspille la place qui manque aux zooms.
  À l'inverse C:1.4 p.1 et C:1.8 sont surchargées. Rééquilibrer : 1 fiche = 1 page utile,
  ou regrouper pas à pas en continu avec sauts de phase.
- **Ambiguïtés récurrentes :** leaders aboutissant sur un point noir indiscernable d'une vis ;
  légendes groupées (M1–M8, Ta*, E*, CM1–CM8) qui ne disent pas quelle pièce est visée ;
  renvois « voir A:1.2, A:1.3 » génériques ; codes §/P/Dxx non définis dans C/D ;
  astérisques *Vn sans légende sur la page ; sens Y inversé selon vue (EST/DESSUS/NORD)
  rappelé en couverture seulement, pas sur chaque plan (trièdre présent mais minuscule).
- **Points forts chantier :** cases à cocher C:3.x/D:1.1 p.2/C:3.4 p.25, encadrés
  ATTENTION/NE PAS OUBLIER systématiques, totaux visserie, fiche d'essai imprimable,
  tableau Tp coordonnées, page mode route cotée. Le pas à pas se suit sans A/B pour l'ordre,
  mais pas pour les cotes (renvois B indispensables : à imprimer ensemble).

## 5. Ajouts / refontes préconisés, par fiche (priorisés)

**P0 — avant traçage/perçage (bloquant exécution) :**
1. **C:1.8 refondre en vraie feuille de traçage** : 2 pages (mur / sol) ou 1 page avec
   tableaux de coordonnées à côté ; coter extrémités FM1/FM2/FM3/Tm6/L7, fenêtres, ossature,
   parements ; étiqueter chaque vis (F1–F15, L7, 23 vis sol) avec Y/Z ou X/Y en tableau ;
   corriger la légende symboles (EQ = 4×30) ; dessiner nez oblique, J14n/J12s, frigo, AP ;
   graduations tous les 100 mm + origines Y=0/X=0/Z=0 en croix cotée.
2. **C:1.4 p.1 refondre** : supprimer/éclaircir la mezzanine hachurée (contour seul),
   leaders courts sans croisement, étiquettes W1/W2, M5, TQ1 (Y coté, trancher Π+16,5 vs
   Π+21,5 et aligner B:4.2/B:4.5), Y des vis L1/L2, J14n/J12s/CL2/J6 nommés, symboles vis
   avec type en texte (N&B-proof). Ajouter équerres AP/pions/vis L7 ou renvoi explicite.
3. **C:1.7 compléter** : tableau des 15 pitons (X/Y/Z, type, longueur, prise), vue de dessus
   M4/M5/toit, coupe lisse/chevron/membrane (après relevé V15), extrémités/tension corde,
   détail main courante (supports, 3× 6×90, déport X 60 en coupe), zone volée 1/est ouverte
   en rouge sur le dessin. Corriger phase main courante (repérage 3.2 / pose 10.1).
4. **C:2.1/C:2.2 compléter** les fixations hors modèle (pitons, 6×90, Ø35, paumelles,
   push-locks, tringle, capots, KC6/lambris, baguette chêne) ou écrire « hors tableau : voir … »
   par ligne ; coordonnées ou renvoi B:4.x précis pour Ta-J/Ta-CM/E-Ta/Coul./lamages M1/M2.
5. **Corrections texte** : « CM1–CM8 » → « CM1–CM4, CM6–CM8 » (C:1.5, C:2.2, C:3.1) ;
   « Z 2138 » → 2147 (C:3.4) ; « bouts L1/L2 X 1180 » → « vis d'extrémité X 1180 »
   (C:2.2, C:3.2) ; nez oblique arrondis harmonisés C:1.8/C:3.2 ; PEv ajouté au débit 1.1.

**P1 — avant pose (compréhension/sécurité chantier) :**
6. **C:1.1 supprimer** (remplacée par C:1.2+C:1.3+C:1.8 refondue) ou la transformer en
   plan d'ensemble coté avec F numérotées et ossature complète nommée (MC1/MC2 inclus).
7. **C:1.5/C:1.6** : nommer ou supprimer les fantômes, distinguer plancher/S1/rive mezzanine,
   coter jeux frigo/tiroirs et appuis J8/J9, ajouter fixations principales en symboles
   ou mention « coupe de compréhension — fixations C:2.1 » dans le titre. KC6 : schéma
   Y/Z des zones 5 mm vs lambris 16 mm.
8. **C:1.9 p.1** : nommer chaque pièce du schéma de charges, corriger flèche Tv5 (pas de
   flèche au sol), flécher Tv6/Ta26/EQ-L7/CL2 et AP1/AP2, iso : flécher ou alléger
   (push-locks cotés, PP/PEv visibles). **C:1.9 p.2** : coter vis BFr et positions des
   4 languettes évier, nommer J6/J10/CM/TQ1 en vue NORD.
9. **C:3.x** : 1 schéma par phase critique (étai CL2 4.1, étai J5+J6 6.1, barrière 9.2,
   montage à blanc 7.1, glissement E4 9.1, capots/main courante 10.1) — même en vignette ;
   seuils chiffrés essais plan/corde ou fiche de relevé à remplir avant essai.
10. **Couvertures C/D** : flécher l'iso (8–10 étiquettes) ou la remplacer par le sommaire
    graphique des fiches ; « L 850 » → « face sud Y 850, largeurs 550/450 ».

**P2 — suivi (doc D) :**
11. **D:1.1** : schéma des 3 zones (plan dessus coté Y), colonne phase butoir + case validation,
    formule robinet expliquée, renvoi plan par ligne. **D:2.1** : colonnes date/responsable/
    phase butoir/« levé le », renvoi étape C:3.x par vigilance, annexe imprimable des
    11 réglées (1 page) pour ne pas dépendre du json/index web sur chantier.
12. **Général** : minimum 6 pt pour toute cote, symboles vis N&B-proof, légende *Vn et
    codes §/P en pied de chaque fiche concernée, renvois « voir » spécifiques (pas A:1.2/A:1.3
    par défaut), rééquilibrer les blancs (pas à pas en continu).

## 6. État du doc D et conclusion

Doc D **à jour, cohérent, sans cote périmée détectée** : statuts V15/V26 ouverts, V21/V22/KC6/
capots/mode route réglés, concordance D:1.1 ↔ D:2.1 ↔ C:3.1/C:3.4 ↔ vigilances.json vérifiée.
Ses faiblesses sont formelles : aucun schéma, pas de traçabilité (dates/responsables/validation),
réglées non imprimables, zones non dessinées. En l'état D sert de **mémo décisionnel**, pas de
document de suivi chantier autonome.

**Conclusion partie C+D :** le pas à pas et les tableaux permettent de fabriquer/poser dans le
bon ordre sans se tromper de phase ; les plans C:1.x permettent de comprendre l'ouvrage mais
**pas encore de tracer/percer seuls** — il faut croiser C:1.2 + C:1.4 p.2 + C:2.1 + B:4.x à
chaque perçage, et C:1.4 p.1/C:1.8 peuvent induire en erreur (leaders, légende fausse).
Les refontes P0 (C:1.8, C:1.4 p.1, C:1.7 pitons, complétude C:2.1) sont le préalable à un
dossier « chantier autonome » ; aucune ne remet en cause la géométrie du modèle.
