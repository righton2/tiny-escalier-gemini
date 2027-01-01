# NOYAU — Escalier Tiny (plan A850) — état v15 (v15.34)
*Lu au début de chaque chat (dépôt GitHub righton2/tiny-escalier-gemini). ≈ 8 000 jetons. Les COTES ne sont PAS ici : elles sont dans `model/model.py` (seule référence ; une décision n'existe que si elle est dans ce fichier). Archives (historique, anciens dossiers) : seulement si Henri les joint.*

**Vocabulaire et versions :** PDF = « Escalier Tiny - <Doc> vN.R.pdf », `N` = `VERSION` et `R` = `REVISION` dans `model/model.py` (ex. `v15.1`, `v15.2`…). **À chaque modification demandée par Henri, incrémenter `REVISION` dans `model/model.py`** (et remettre `REVISION = 0` lors d'un jalon majeur `VERSION + 1`). Calculé par `gen/lib.py:_edition()`, affiché dans le nom des PDF, sur la couverture et en pied de **chaque page** avec le nom du document ouvert. L'historique est dans Git (commits) ; **un jalon validé = une étiquette Git `vN`**. Fichiers : lettres, chiffres, espaces, `. _ -`.

## PROCÉDURE « Applique le noyau » (déclencheur court : « Applique le noyau (righton2/tiny-escalier-gemini) : Dxx » ; Dxx = fiche de `noyau/DECISIONS.md` ; une demande en clair marche aussi)
1. **Accès au dépôt righton2/tiny-escalier-gemini (public en lecture ; écriture selon le type de chat) :**
   - **Lire / exécuter :** `git clone https://github.com/righton2/tiny-escalier-gemini` (sinon dans le dossier de travail), puis `git pull` : toujours partir de la dernière version de `main`. **`git push` est systématiquement refusé** (403 du proxy git, aucun identifiant d'écriture dans le chat) : ne pas l'essayer ni passer par `add_repo` pour pousser ; l'écriture passe directement par le connecteur GitHub (point 4).
   - **Écrire :** uniquement selon les règles de push (point 4). **AUCUN PUSH SANS L'ACCORD D'HENRI** (prime sur tout le reste).
   Puis lancer `python3 tools/check.py` et `python3 gen/build.py --status`. Répondre en 5 lignes : contrôles, chapitres, décisions en attente. Ne rien générer d'autre.
2. Ensuite, traiter UNIQUEMENT la prochaine action donnée par Henri :
   - **a** décisions en attente (`noyau/DECISIONS.md`) : point par point, sans générer ;
   - **b** meuble cuisine / AP1 / Tv5 (KC1–KC7) : modifier `model/model.py`, puis check.py ;
   - **c** chapitres rendus en test (`gen/build.py --only X,Y -o test.pdf`), relus en planches de 4 pages, retouches listées avec Henri ;
   - **d** PDF final : seulement si Henri écrit « feu vert ».
   Sans action précise : proposer a, b, c ou d et attendre.
3. Règles du chat : le dépôt est la seule source des cotes ; modifications par remplacement ciblé, jamais réécriture complète ; après chaque modification du modèle : check.py, puis prévenir Henri et demander s'il faut pousser ; valider avant de générer ; archives non utilisées sauf demande ; scripts et rendus ne persistent pas d'un chat à l'autre.
4. **RÈGLES DE PUSH** (impératives ; déclencheur : « pousse » ou équivalent). Henri a accordé l'accès complet au dépôt : un échec du connecteur est anormal et ne se contourne jamais en silence (`git push`, lui, est toujours refusé : voir C).
   **A. Accord** — **AUCUN PUSH SANS L'ACCORD D'HENRI** (prime sur tout le reste) ; « pousse » de sa part vaut accord pour ce qui a été listé.
   - Dès que `check.py` passe, **dans cet ordre** : (1) **tenir Henri informé des dernières décisions et choix pris dans ce chat qui vont être poussés** : une ligne chacun (décision ou choix, motif, fichiers touchés), marqué « validé par Henri » ou « proposé par le chat, non contesté » ; (2) afficher la liste « à pousser » (fichier : changement en une ligne) et la liste « non validé / douteux » ; (3) seulement ensuite poser la question avec l'outil de choix (AskUserQuestion ou équivalent), 2 boutons **VALIDER** / **ANNULER**. Sans outil de boutons : demander de répondre VALIDER ou ANNULER.
   - **VALIDER** : pousser les fichiers listés, vérifier le commit sur `main`, confirmer.
   - **ANNULER** : ne rien pousser ; résumer les actions non poussées (une ligne numérotée chacune), puis pour CHACUNE demander « mettre en attente ? » avec 2 boutons **OUI** / **NON** (4 questions au plus par appel, enchaîner).
     - **OUI** : l'ajouter à `noyau/DECISIONS.md` (nouveau Dxx, état EN ATTENTE, fiche assez précise pour refaire le changement). OUI vaut accord pour pousser cette seule mise à jour de la liste.
     - **NON** : point abandonné ; annuler la modification locale, ne plus le proposer.
   - Toute autre réponse (texte libre, pas de réponse) = pas d'accord : ne rien pousser.
   **B. Périmètre** — ce qui est poussé
   - **Ne pousser QUE ce qu'Henri et le chat ont validé ensemble.** Avant tout push, présenter la liste « à pousser » (fichier : changement en une ligne) et la liste « non validé / douteux ».
   - **Doute ou oubli** (point modifié mais jamais validé, point dont Henri n'a pas parlé, changement non écrit dans model.py, fichier touché par accident) : ne pas le pousser, le signaler à Henri et lui proposer explicitement « oui, mettre à jour » ou « non, laisser en l'état », puis attendre sa réponse.
   - **Pousser un lot = l'appliquer à TOUT le document.** Les PDF de contrôle (chapitres témoins) servent à la mise au point. Au « pousse » / VALIDER : étendre les modifications validées à tous les chapitres concernés, contrôler le document complet (`check.py`, 0 chevauchement), pousser, **sans générer ni livrer de nouveau PDF de contrôle**. Le PDF final reste soumis au « feu vert ».
   - **Même règle pour toute décision ou relevé validé (Dxx, mesure d'Henri).** Au « pousse », la modification doit être effective sur **toutes les pages où l'élément apparaît** (vues et coupes, tableaux, calepinage, ordre de pose, vigilances, fiche 1.1), pas seulement sur les vues de contrôle. Avant de dire « effectif partout » : (1) chercher dans le PDF complet (`pdftotext`) les **anciennes valeurs** et les identifiants concernés, lister les pages ; (2) distinguer **appliqué au modèle et aux pages** de **seulement noté** (ex. acquis d'un relevé, texte de vigilance) et le dire à Henri ; (3) `git pull` juste avant le push et vérifier qu'un autre chat n'a pas écrasé du travail déjà poussé (comparer les fichiers touchés avec la version précédente).
   **C. Exécution**
   - Étapes : (a) `git status` + diff ; (b) `python3 tools/check.py` — en cas d'échec, ne rien pousser, expliquer et proposer une solution ; (c) si décision validée ou modèle modifié, mettre à jour NOYAU.md (§3 état) et `noyau/DECISIONS.md` et `python3 tools/noyau_vig.py` ; (d) `git pull`, un seul commit clair, push sur `main` par le connecteur ; (e) vérifier le commit sur main ; (f) répondre en 3 lignes : fichiers poussés, contrôles, message du commit.
   - **Voie d'écriture unique : le connecteur GitHub, directement** (`git push` est systématiquement refusé faute d'identifiants : ne pas l'essayer). `push_files` sur righton2/tiny-escalier-gemini, branche `main`, **un seul commit** regroupant uniquement les fichiers modifiés, contenu lu depuis le clone (outils `mcp__github__*` à charger par ToolSearch si besoin). Si le connecteur échoue, passer à D. Aucun identifiant ne se demande à Henri.
   - **Un seul chat pousse à la fois :** `git pull` juste avant de modifier ; pousser seulement quand `check.py` passe ET qu'Henri a donné son accord.
   - **Après tout push :** vérifier que le commit est bien sur `main` (`git ls-remote` ou `get_commit`), et le dire à Henri avec le message du commit. Ne pas conclure « terminé » tant que le commit n'est pas sur `main` ou que la livraison n'est pas faite.
   **D. Si un push échoue ou n'est que partiel** (connecteur), dans cet ordre, sans sauter d'étape :
     1. **Rapport** : erreur exacte, « mis à jour sur GitHub » (fichiers + commit) et « NON mis à jour » (fichiers + raison), plus la **cause probable** (droit d'écriture de l'application GitHub de Claude sur le dépôt, protection de `main`, commit de base périmé, connecteur déconnecté).
     2. **Proposer SYSTÉMATIQUEMENT à Henri de connecter le connecteur GitHub** pour terminer le travail, à chaque échec : carte de connexion si l'outil existe, sinon Paramètres > Connecteurs > GitHub. Déjà connecté mais refusé : proposer de le reconnecter et de vérifier le droit d'écriture sur le dépôt. Puis attendre ; une fois connecté, `git pull`, pousser le reste (l'accord déjà donné vaut pour la même liste), vérifier le commit.
     3. **Dernier recours** (connexion refusée ou nouvel échec), livrer en fichiers téléchargeables (présentés avec `present_files`) : un **zip** des seuls fichiers non poussés (arborescence du dépôt conservée), un **patch** `git format-patch origin/main`, et le **lien d'envoi cliquable** [Envoyer sur GitHub](https://github.com/righton2/tiny-escalier-gemini/upload/main) avec le message de commit à coller.
        Préciser à Henri : GitHub ne décompresse pas un zip (le décompresser, puis glisser les fichiers et dossiers sur la page) ; l'envoi web écrase sans détecter les conflits (donner le commit de départ, à comparer au dernier de `main`) et ne supprime aucun fichier (suppressions listées à part) ; le patch ne passe pas par cette page (`git am` ou autre chat).
   **E. Tout problème** (hors échec de push)
   - **Tout problème détecté** (incohérence, accès refusé, versioning, conflit de fusion, push partiel, contrôle en échec, autre) : l'expliquer en clair avec le message d'erreur exact et **proposer une solution** ; ne pas contourner en silence, ne jamais écraser (`--force`) sans l'accord d'Henri.

5. **Pour chaque action ou décision à prendre** (liste : `noyau/DECISIONS.md`) :
   - Les traiter dans l'ordre logique de classement, c'est-à-dire l'ordre où elles se débloquent.
   - Chaque action se traite dans un chat séparé (autant que possible ; le rappeler à Henri si besoin).
   - Synthétiser explicitement le contexte, la problématique, l'importance de la décision, ses conséquences et toute autre information pertinente. Ajouter le numéro de page du PDF qui permet de bien visualiser le contexte de la décision.
   - Quand la demande est traitée, vérifier si elle a été poussée. Sinon, demander à Henri s'il faut la pousser.
   - Quand la demande semble traitée définitivement, donner à Henri le message du nouveau chat (« Applique le noyau (…) Prochaine action : … ») avec la prochaine action logique à traiter.

## 0. Règles de travail (par priorité)
1. **Henri** : France (Orléans), bricoleur, construit seul sa tiny house sur remorque. **Français, précis, technique, sans bavardage. Économiser les ressources** (pas d'outil inutile, pas de redite). **Poids minimal** à chaque décision.
2. **Valider AVANT de générer.** Rien de PDF sans feu vert (§3). Ne pas modifier un PDF sans demande.
3. « Réponds juste à ce point » = traiter ce seul point, sans élargir, sans fichier, attendre.
4. « Des solutions » = options + recommandation motivée, puis attendre son choix.
5. **Revue :** liste des points (corrigé / solution proposée) → validation point par point → génération.
6. **Cohérence avec le modèle.** Erreur ou oubli : le dire simplement, corriger, consigner. Les mesures relevées d'ossature sont fixes : ne pas les modifier sans demande. **Schéma d'ossature du 11/12/2026, recalé au relevé du 17/12, corrigé les 19 et 20/12 = référence unique** (`OSSATURE`, `FENETRES`).
7. Un complément daté d'Henri « annule et remplace » le dossier, sauf fait géométrique du modèle contredit ou collision de noms (le signaler).
8. Statuts : **VALIDÉ** (dit/accepté par Henri) · **PROPOSÉ** (non contesté) · **OUVERT** (décision ou donnée manquante). Signaler « à vérifier » plutôt que bloquer, sauf collision réelle.
9. **Un chiffre, une source** : jamais de cote recopiée dans un texte ; renvoyer à l'ID de pièce. Changements au dossier = **remplacements** (old → new), jamais réécriture complète.
10. Pas de prix ni de liens commerciaux non vérifiés ; avant de recommander un produit/outil, vérifier ce qu'Henri possède. Schémas ASCII bienvenus pour le spatial.
11. Avant toute génération : `python3 tools/check.py` (126 boîtes / 124 sans PL1/PL2, 0 collision, vis, vigilances) doit passer.

## 1. Repère et conventions (partout)
- **X** profondeur depuis le mur gauche (ouest) vers l'est. **Y** le long du mur, **Y = 0 au nez de mezzanine AU MUR**, croît vers le salon (sud) ; mezzanine/évier Y < 0 ; paroi SDB Y = −920. **Z** au-dessus du plancher fini (Z = 0). Boîte = (x0,x1,y0,y1,z0,z1) en mm.
- Nez oblique Π : **Y = 0,1348·X** (7,68°) ; platines/TQ1/M8/E3-E5 coupés à Π+3 (canal des platines).
- Vues : **SUD** (depuis le salon) horiz = X ; **EST** (depuis l'entrée) horiz = −Y (salon à gauche, mezzanine à droite) ; **NORD** (depuis la cuisine) horiz = −X (mur à droite) ; **DESSUS** horiz = X, vert = −Y (mezzanine en haut). SUD/NORD/DESSUS voient le mur par la tranche : **fenêtres visibles seulement en EST, perspectives, coupe D-D, coupe horizontale E-E (Z 1500)**.
- Règles de dessin (PDF) : (1) **aucun chevauchement de texte** (contrôle auto) ; (2) point de vue dans chaque titre de vue ; (3) axes X/Y/Z avec flèches et graduations partout ; (4) **mezzanine sur chaque vue** ; (5) gris distincts + hachures, **couleur seulement** ossature (orange `#f28c28` transparent), fenêtres (bleu `#9ed9ea`), encadrés ; (6) découpes/débits **uniquement chapitre 5** ; (7) noms : marche M1…M8 = caisson C1…C8, joues J, niches N, tiroirs T1–T3, penderie P, étagères E, cloisons CL/CM ; **S1 = solive du nez** ; **KC1–KC7** = questions meuble cuisine ; D3 = colle ; **J6 = joue unique en gradins C6-C8** (ex J6+J7+J8+J9, 20/12 ; « J7 », « J8 », « J9 » = ses zones basse, haute et intermédiaire, boîtes de contrôle) ; J5 = joue simple ; PTa = avancée du plan (pièce en L avec PT) ; (8) **vigilances : une seule astérisque *Vn dans tout le PDF**, tableau au chap. 7 avec page de l'astérisque (génération en deux passes) ; (9) étiquettes : identifiants jamais encadrés ; texte au bout d'une flèche fine sur fond `#fbf8ec` ; perspectives : flèches courtes + ID ; (10) encadrés (astuce, à ne pas oublier, attention, danger, à voir plus tard, à valider) réservés aux éléments à valoriser ; (11) tableaux : en-tête sombre, lignes alternées `#efefec` ; (12) bas de page 0,10 réservé aux encadrés : dessins s'arrêtent à 0,13 ; (13) ossature en orange transparent sur plans de fixation/renforts/coupes.
- Gabarit A4 paysage 11,69×8,27 : bandeau noir 6,5 % + filet doré ; pied « Escalier Tiny - <Doc> vN.R - plan A850 - cotes en mm » ; 81 pages. Page `0c` = 1 page unique d'accueil par document (couverture blueprint + sommaire paginé + repères/lecture + cartouche ; `0s`/`0l` supprimés) ; aucune page en couleur hors ossature/fenêtres et encadrés.
- **Demandes graphiques d'Henri :** `noyau/MAQUETTE.md` (lots A à D, D21) ; prime sur les règles de dessin ci-dessus en cas d'écart.
- **4 documents v15 (81 pages au total)**, un PDF chacun, chapitrage unique **`Doc:Chapitre`** sans doublon (pagination propre à chaque doc, renvois explicites ex. `A:3.2`, `B:4.1`, `C:1.4`, `D:2.1` ; une astérisque `*Vn` par vigilance sur l'ensemble) :
  - **A** Plans et légendes (20 p. : `0c`, `A:1.1` fiche, `A:1.2–A:1.3` perspectives SE/NE, `A:1.4–A:1.7` vues SUD/EST/NORD/DESSUS, `A:2.1` élév. ossature, `A:2.2` tableau ossature, `A:2.3` coupe E, `A:2.4` nez oblique, `A:3.1–A:3.4` penderie/tiroirs, niches, renforts, `A:4.1` plan de travail, `A:4.2` cadre cuisine, `A:4.3` évier/robinet + légende complète, `A:4.5` détail PEv/charnières/poubelle ; `A:4.4` supprimée).
  - **B** Débit et achats (32 p. : `0c`, `B:1.1` nomenclature condensée 2 p., `B:2.1` débit + liste retenue Orléans 1 p., `B:2.2` tasseaux/acier, `B:2.3` fournitures/quincaillerie, `B:2.4` outillage, `B:2.5` découpes plan, `B:3.1–B:3.2` calepinage, `B:4.1–B:4.6` plans d'atelier J5+J6/obliques/entaillées/assemblages/tiroir éclaté (`B:4.4` 2 p.)/TQ1/J10, `B:4.7` fiches caissons C1–C8).
  - **C** Fabrication et pose (25 p. : `0c`, `C:1.1` EST fixation, `C:1.2` zoom FM1/FM2/Tm6, `C:1.3` zoom FM3/EQ1–EQ4, `C:1.4` sol & M8 (2 p.), `C:1.5–C:1.6` coupes A–D, `C:1.7` garde-corps, `C:1.8` traçage mur/sol, `C:1.9` descentes/mode route (2 p.), `C:2.1` tableau fixations, `C:2.2` avant-trous/contrôles, `C:3.1–C:3.4` pas à pas 9 p. — 30 étapes `0.1→13.2` + fiche d'essai imprimable `C:3.4 3/3` ; `C:2.3` et `C:3.5` supprimées).
  - **D** Suivi (4 p. : `0c`, `D:1.1` zones sous plan, points ouverts & mémo après fabrication 2 p., `D:2.1` vigilances ouvertes ; `D:1.2` supprimée). Répartition : `gen/reg.py`.

## 2. Décisions de conception (VALIDÉES sauf mention) — cotes → model.py
- **Escalier 850** : 8 marches/caissons, montée 225, dernière contremarche 230 ; volée 1 M1–M4 (Y 300–850), plate-forme M5, volée 2 M6–M8 ; toutes faces sud coplanaires (Y 850) ; marches CP bouleau 21, caissons CP peuplier ; C7-C8 **autoporteurs** (pas de Tm7/Tm8 ; pas de joue nord sur C8). Contrôle de rigidité avant de coller C7-C8 au mur ; renforts options 2/3 en réserve (R1 = ancrage haut possible).
- **Dernière marche** : M8 et E3-E5 coupés à Π+3 ; **platines PL1/PL2 40×3 conservées sans coffrage**, alignées dans TQ1 (X 35–75 et 375–415, 0 débord en X), haut 2 vis 4×30 dans S1 (Z 1955, 1980), bas **soudées** sur **cornière acier TQ1 40×40×3** (5:A + 16:C) ; TQ1 vissée sous M8 par **4×20** (bouleau 21, prise 17, marge 4).
- **Niches & joues (v15.33)** : `N1–N3` supprimées (`E1, E7, E8, CI1–CI4, L6` retirées) ; sud `C1–C3` fermé jusqu'au sol (`Z 0`) par joue unique à 3 gradins **`J12s`** (`CP 12 [11,3]`, `X 838,7–1250`, `Y 838,7–850`) devant **`L2` décalée `11,3 mm` nord** (`Y 793,7–838,7`) ; nord `M1–M4` + fond `N4` fermé jusqu'au sol (`Z 0`) par joue unique à 4 gradins **`J14n`** (`CP 12 [11,3]`, `X 450–1250`, `Y 300–311,3`, supprimant `J1n–J2s/J3/FN4`) devant **`L1` décalée `11,3 mm` sud** (`Y 311,3–356,3`) ; `Tp1–3,7` posés par dessus avant `M1/M2` ; **N4 seule niche conservée** prof. `538,7 mm` (`Ta8`/`Ta22` continus) ; **CM1–CM4, CM6–CM8** en **CP 12 (11,3)** ; **J5+J6 pleine** (`CP peuplier 15`, `1752×772`, **0 N5, FN5 supprimée, CM7 entière**) ; **M5 prolongée** Y 363–850 ; **CL2 ajourée & E3/E4 prolongées** ; **J10/J10b/J10h** (`CP marine 5`).
- **Penderie P** (X 0–435) : **fond pare-vapeur `FPb`/`FPh`** (CP marine 5, X 0–5, Y 265–805, MS périph., **0 vis mur**, jeu 40 sous FM1) ; tringle Ø25 **Z 1015** ; porte **PP 418 mm** (CP peuplier 15, jeu 3 mm côté FM3) + 3 paumelles ; FM3 Z 1104. **L2** X 836–1238,7, Y 793,7–838,7 ; **L1** Y 311,3–356,3 (`5×70` X 580 dégagé `Tp4a`, **23 vis** `5×70` + MS). **Tiroirs CT1–CT3** `362,7 mm` (coulisses 500 mm directes sur J5+J6, 0 éclisse).
- **M5 sur FM1** (« FM1 haute ») : 4×40 + D3 ; Lc1 supprimée ; Lc2 = colle D3 seule (CL2/FM2) ; Lc3 supprimée.
- **Plan de travail (VALIDÉ 12/12)** : CP **Twin Okoumé CTBX 18** (**Articonnex réf. 13058 WBP**, 2440×1220, 120 € ; PT+PTa + 2 plans rés. 760×500 et 1000×450 tiennent sur 1 panneau, chute 48 %), **une couche**, pièce unique en L (PT+PTa), dessus Z 900 = dessus de M4, jusqu'à la SDB (Y −920) ; porte J8/J9 (+E3-E5). Appuis : **L7** (V21 opt. a : vissée MC1 2× 5×80 + Tescon, 0 vis MC2), **Tv4** (rail avant sur chant, reculé 15 mm ; **AP1–AP3 équerres L 25×20×2** + `4×20`), **Tv6** (sur CL2, X 0–435), **AP4** (2× 4×40 sous L7, 0 vis pare-vapeur), **Tv5** (sous J8/J9). CL2 étayée jusqu'après 10.1.
- **Ossature montée, isolée & parements (v15.34)** : pas de traverse ajoutée ; vis 5×80 sur Tescon/butyle ; **pare-vapeur intact (`X = 0`)**. **Crédence `KC6` 5 mm RÉGLÉE** sur ossature au-dessus `PT` (`Z 900→~1479`, sous `Fen-C` & gauche, affleurante `J10/J10b`, hors `L7`) ; **lambris peuplier 16 mm** posé **APRÈS escalier uniquement AUTOUR** (`0` derrière escalier, frigo ni `L7` ; `Fen-C`/`Fen-S` vérifiées OK). `M-Cr` déportée `X 60` (`6×90`) et 1er piton toit `A-GC5` à `X 32`.
- **Plafond** : **Z 2870** au mur gauche après décroché (`V1/V2/MC1/MC2` : `Z 15→2870`, soit `2855` utiles sur `LB 15` ; à vérifier si brute `2870` posée sur `LB` = `Z 2885`), faîtage **Z 3090** au milieu de la mezzanine (`X 1150`, h utile `1060` sur `Z 2030` / `840` au mur). Mezzanine (V8) : dessus 2030, CP 14, rive 1905, `S1` dessous 1934 (**ép. 35 en Y**, suit `Π`), `R1` 80 mm Z 1980–2060.
- **Frigo Beldeko encastrable sous plan 121 L** (BUT / CDiscount, **380 €**, à acheter, **32 kg** ; `595×545×818~898`, niche `600×≥550×820–900`, retrait socle `80–100`, plinthe `100–180`, bas porte `164–244`, grille `> 200 cm²`, pantographe inclus), pieds au min, **avant X 600, arrière X 55**, jeu 64 PT / 19 Tv4, **0 plinthe fermée**, prise accessible, **BFr1/BFr2** dans retrait socle (`18×18×120`, `4× 4×40`, `330 mm` libre centre). **Fenêtres** Fen-C (`Y −915→−195`, ouvrant `40 mm`) et Fen-S (`Y 873→1428`) : hors collision.
- **D07 VALIDÉ 16/12 + 3:A + affleurant 27/12** : cadre reculé de 15 mm pour façade affleurante à `X 600` : **Tv4** sur chant 27×45 (`X 558–585`, Z 837–882, jeu 19 au frigo, 10 avant découpe évier) ; **AP1** (`X 540–585`, Y −377→−350), **AP2** (`X 540–585`, Y 263–290, Z 0–837 ; haut équerre L + `4×20`, bas pion + colle MS), **AP3** (`X 540–585`, Y −920→−893). **AP4** et **Tv5** inchangés (`A:4.2`).
- **Évier inox 0,6 mm (déjà acheté ; D15/D19, cotes → `EVIER`)** : posé sur le plan, bac SDB (`jeu 40`) et avant `40`, paillasse côté frigo ; Fen-C `50°` ; robinet `h ≤ 302+0,84·x`. `757×450`, bac `437` (prof. `250`), égouttoir `320`, appui `12` ; découpe bac `X 122→548, Y −868→−455` ; **sans rainure U** (paillasse collée à plat au silicone continu) ; **4 languettes `20×2 mm` vissées en tranche verticale PT `18 mm` (`4× 3,5×16`, `Ø2,0`, hors `Tv4`)**.
- **Meuble cuisine affleurant (D16 + 3:A + VALIDÉ 27/12)** : **PEv** (`X 585–600`, 2 charnières `Ø35` côté frigo), **BTv**, **FAP2**, **JEv**, **FTk**, **PlEv**, **Plth**. Poubelle utile `511×435×583 mm` (≤ `450×425×470`).
- **W1/W2 (D04, VALIDÉ 20/12 : A)** : 1 vis `4×50` chacune biais `≈ 17°` depuis PTa + colle PU ; essai chute bouleau 21 (V3).
- **VALIDÉ v15 + arbitrag. Henri (30–31/12 + v15.32–v15.34)** : **126 boîtes (124 sans PL1/PL2)** ; **CP 12 (11,3)** + **`CP marine 5`** stock ; **Option 1 + J12s/J14n** (`N1–N3` supprimées, `J12s` sud + `J14n` nord au sol devant `L2`/`L1` décalées `11,3 mm`, `N4` seule niche prof. `538,7 mm`, `0 J1n–J2s/J3/FN4/CI1–CI4/E1/E7/E8/L6`) ; **N5 supprimée + J5+J6 pleine** ; **P1–P2** Option B `M4+M5` (`1er piton toit X 32`, `M-Cr X 60 / 6×90`) ; **P5** baguette chêne + R10 ; **P6** Option B ; **P8** `FM1 27×95→89` ; **P9** `5×70` (23 vis) ; **P11** `5a–5d` ; **P12** Option A ; **Mode route (v15.24)** : `BFr1/BFr2` opt. a, `E3–E5` opt. c, évier `4× 3,5×16` ; **Parements (v15.34)** : crédence `5 mm` `KC6` + lambris `16 mm` autour après escalier. **Différés :** `P3 a/b`, mezzanine, `P4`, détecteur.

## 3. État (v15.34)
1. **v15.34 (Parements muraux 5 / 16 mm)** : crédence `KC6` `5 mm` RÉGLÉE au-dessus `PT` (`Z 900→~1479` sous `Fen-C` & gauche, affleurante `J10/J10b`, hors `L7`) ; lambris peuplier `16 mm` posé APRÈS escalier uniquement AUTOUR (`0` derrière escalier, frigo ni `L7` ; `Fen-C`/`Fen-S` vérifiées OK) ; **`M-Cr` déportée `X 60 mm`** (`44 mm` libres, `3× 6×90`) et **1er piton toit `A-GC5` à `X 32 mm`** ; mémo `D:1.1 p.2` (profilé ressaut `11 mm` mi-hauteur `Fen-C`, chant `J10/J10h`, décaissé `2 mm` dos lambris `EQ1–EQ4`).
2. **v15.31–v15.33** : `J12s` + `J14n` au sol devant `L2`/`L1` décalées `11,3 mm` (`N1–N3` supprimées), `126 boîtes (124 sans PL1/PL2)`, `23 vis 5×70`, `V1/V2/V4 RÉGLÉ`, montants `V1/V2/MC1/MC2 Z 2870` & faîtage `Z 3090`.
3. **Audits MOE Doc A–D (`81 p.`)** : `A 20, B 32, C 25, D 4`, `0` chevauchement, `V1–V26` uniques.
4. **Modèle & pas à pas (30 étapes `0.1→13.2`)** : `0.1` mesure stocks, `2.2` essai vis chant `CP 12`, `3.2` repérage `M-Cr X 60` (`6×90`), `4.1` `CL2` + L7 opt. a, `6.1` étai `J5+J6` axe X, `7.1` niveau `M4=PTa`, `7.2` `Tp1–3,7` par dessus avant `M1/M2`, `12.2` évier `4× 3,5×16`, `12.4` `BFr1/BFr2`, `13.2` vider `E3–E5` + pesée (`69,3 kg` + `32 kg`).
5. **Points ouverts & arrêts Henri** : **ouverts** = protection chute volée 1/est (`V15`), charnières `Ø35` 28 mm / finition `V22`, robinet/poubelle.
6. **Prochaine action** : trancher protection chute volée 1/est (`V15`) + charnières/`V22` et relevés terrain.

**Décisions en attente d'Henri :** liste ordonnée D01–D29 dans `noyau/DECISIONS.md` (ne lire que la fiche traitée et le tableau de suivi).

## 4. Pièges (liste de contrôle)
**Géométrie/modèle**
- [ ] Niches : lister les 4 côtés et faces ouvertes ; niche au sol = plancher. Pas de J nord sur C8, pas de Tm7/Tm8.
- [ ] Ne pas dessiner S1 droite ; mezzanine 2030 (pas 2025).
- [ ] Au-dessus du frigo (818) : jeu 64 sous le plan ; Tv4 sur chant 45 (jeu 19), autres pièces ≤ 27 (jeu 37), pieds du frigo au plus bas. Tout ajout près du frigo → collision.
- [ ] CL2 au sol ; seuls J8/J9 (Y ≈ 63–250) posent sur le plan ; ne pas recopier « Y 0–265 ».
- [ ] Montants atteignables dans Y −920→250 : MC1 et MC2 seulement (pas V1).
- [ ] Plan en 18 : Ta14 sans contact avec l'avancée ; N4 non masqué.
- [ ] Fenêtres = plan du mur, jamais dans le volume ; invisibles sur SUD/NORD/DESSUS.
- [ ] Au droit de l'évier le mur est vide : ni traverse ni montant à hauteur du plan.
- [ ] Pièces obliques/entaillées (PL, TQ1, M8, E3-E5, CL2, M5) : boîtes englobantes → faux positifs ; paires admises CL2/FM2, CL2/E3, CL2/E4, M5/J6, M5/J7, TQ1/PL1, TQ1/PL2.
- [ ] Chaque extrémité d'un rail/lisse a un appui réel (Tv4 ne touche pas Tv6).
- [ ] Ne pas mesurer des pixels d'un dessin d'Henri : cotes écrites seulement.
- [ ] Longueurs de vis = épaisseurs traversées (TQ1 acier → **4×20** dans M8 bouleau 21 ; PL/TQ1 soudées ; W1/W2 pointe au-dessus de Z 879 ; `PlEv-Ta` **3,5×20**).
- [ ] Ordre de pose : une pièce collée sur une autre doit déjà exister.
**Dessin**
- [ ] EST : mezzanine à droite ; NORD : mur à droite (x = −X) ; DESSUS : SDB en haut, polygone mezzanine du côté Y < Π.
- [ ] Astérisques posées à l'exécution, en deux passes, une seule par V.
- [ ] Dessins démarrent à 0,13 ; pas de graduations hors limites (fixer les ticks) ; pas de `twinx` avec aspect égal (utiliser `secondary_xaxis`).
- [ ] Aucun tasseau/taquet visible ni espace visible panneau/plancher (`Tp1–Tp3, Tp7` désormais enfermés dans `C1–C2` fermés, posés par dessus avant `M1/M2` ; Option 1).
- [ ] Noms de lignes de tableau ≠ noms de pièces (« N1 », « S1 à S15 »).
**Procédure**
- [ ] Collision (avec enveloppes de tiroirs CT1–CT3) avant toute génération ; contrôle de chevauchement + contrôle visuel de chaque page ; 26 lignes au chap. 7, une astérisque par V.
- [ ] Un complément ou une pièce nouvelle : vérifier les noms existants (R1, V10–V15…).
- [ ] Ne pas élargir quand Henri demande un point ; ne plus générer les plans séparés (fusionnés dans le PDF).

## 5. Vigilances V1–V26 (texte complet : `model/vigilances.json`)
<!-- VIG:BEGIN -->
| Réf. | Sujet | Statut |
|---|---|---|
| V1 | niches N1–N3 supprimées, C1–C2 fermés et fond de N4 par J14n/J12s | RÉGLÉ |
| V2 | avancée du plan de travail et fermeture nord de N4 par J14n | RÉGLÉ |
| V3 | liaison M4 / plan de travail (W1, W2) | À VÉRIFIER |
| V4 | rigidité de la volée 1 (joues continues J14n et J12s jusqu'au sol) | RÉGLÉ |
| V5 | platines dépassant au-dessus de M8 — capotage obligatoire (P1.3b) | OUVERT |
| V6 | fixation basse des platines PL1/PL2 (soudée sur TQ1) | RÉGLÉ |
| V7 | linteau de J6 supprimé (N5 fermée, J5+J6 pleine) | RÉGLÉ |
| V8 | serrage PL1/PL2 dans S1 (ép. 35 mm) et cotes mezzanine | À VÉRIFIER |
| V9 | jeu entre FM3 et la porte PP (réglé 18:A) | RÉGLÉ |
| V10 | fixation de Tm6 | À VÉRIFIER |
| V11 | liaisons Lc2 et Lc3 | À VÉRIFIER |
| V12 | cornière acier TQ1 soudée sous M8 (réglé 5:A + 16:C) | RÉGLÉ |
| V13 | fixation au sol des lisses (réglé 4:C) | RÉGLÉ |
| V14 | plan de travail porteur | À VÉRIFIER |
| V15 | garde-corps sud corde tissée / support haut & main courante | OUVERT |
| V16 | descente de charges de J8/J9 et appuis cuisine (3:A, P1.4) | À VÉRIFIER |
| V17 | appui avant de Tv4 au-dessus du frigo : portée et flèche | À VÉRIFIER |
| V18 | jeu, ventilation et butée route du frigo Beldeko | À VÉRIFIER |
| V19 | étanchéité de la découpe d'évier, languettes tranche PT et chants | À VÉRIFIER |
| V20 | vissage dans un CP à noyau de peuplier | À VÉRIFIER |
| V21 | fixation de L7 dans l'ossature (opt. a RÉGLÉ : MC1 + AP4) | RÉGLÉ |
| V22 | finition du plan non choisie | OUVERT |
| V23 | données du CP okoumé du plan | À VÉRIFIER |
| V24 | relevé d'ossature, crédence 5 mm (KC6 RÉGLÉE) et lambris 16 mm | À VÉRIFIER |
| V25 | tiroir T1 (bas), lisse L2 décalée et coulisses 45 kg sur J6 continue | À VÉRIFIER |
| V26 | meuble cuisine : points ouverts, charnières (KC6 réglée) | OUVERT |
<!-- VIG:END -->

## 6. Comment travailler avec ce pack
- `model/model.py` : pièces (ID → groupe, matériau, désignation, boîte, rôle), ossature, fenêtres, fixations/vis, mezzanine. **Modifier par remplacement ciblé** ; puis `python3 tools/check.py`.
- `gen/build.py --status` liste les chapitres FAIT/STUB ; `--only 1.4,4.5 -o t.pdf` teste un chapitre ; relecture visuelle par **planches de 4 pages**.
- Le détail historique (journaux des décisions, annexes A/B, anciens extraits) est dans `archives/` (en local chez Henri) : ne le demander que pour retrouver *pourquoi* une décision a été prise.
- Les scripts ne persistent pas d'un chat à l'autre : Henri rejoint le dépôt (ou je le clone).
