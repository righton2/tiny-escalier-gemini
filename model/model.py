"""Modèle de pièces de l'escalier Tiny A850 — SOURCE UNIQUE DES COTES (v15).

Repère (mm) : X depuis le mur gauche vers l'est ; Y le long du mur, Y=0 au nez de mezzanine
AU MUR, Y>0 vers le salon (sud), mezzanine/évier à Y<0, paroi SDB à Y=-920 ; Z au-dessus du
plancher fini. Boîte = (x0, x1, y0, y1, z0, z1). Les pièces obliques (M8, E3-E5, TQ1, PL1-PL2)
sont données par leur boîte englobante ; Π : Y = 0,1348·X.
Une décision n'existe que si elle est dans ce fichier. Modifier ici, puis lancer tools/check.py.
"""
from collections import namedtuple
VERSION = 15                      # version majeure du modèle (jalon)
REVISION = 37                     # sous-version incrémentée à chaque modification (v15.1, v15.2, …)
K = 0.1348
def pi(x, off=0): return K * x + off
P = namedtuple("P", "grp mat desc box role")   # groupe, matériau, désignation, boîte, rôle

# Groupes -> gris (hex), hachure ; ils pilotent le générateur
GROUPES = {
 "M": ("#b4b4b4", ""), "J": ("#d6d6d6", ""), "CL": ("#d6d6d6", ""), "CM": ("#e6e6e6", ""), "E": ("#e6e6e6", ""),
 "CI": ("#e6e6e6", ""), "FN": ("#fafafa", ""), "T": ("#d6d6d6", ""), "PP": ("#d6d6d6", ""), "PS": ("#f1f1f1", ""),
 "L": ("#4a4a4a", "////"), "LM": ("#5c5c5c", "////"), "Tv": ("#a6a6a6", "xxxx"), "Tm": ("#c2c2c2", "...."),
 "Ta": ("#dcdcdc", "----"), "FM": ("#2a2a2a", "||||"), "TQ": ("#909090", "++++"), "PL": ("#111111", ""),
 "PT": ("#8d9096", ""), "LL": ("#4a4a4a", "////"), "ENV": ("#f4f4f4", ""),
}

PIECES = {
    'M1': P('M', 'CP bouleau 21', 'Marche', (1050,1250,300,850,204,225), 'Marche du caisson de même numéro'),
    'M2': P('M', 'CP bouleau 21', 'Marche', (850,1050,300,850,429,450), 'Marche du caisson de même numéro'),
    'M3': P('M', 'CP bouleau 21', 'Marche', (650,850,300,850,654,675), 'Marche du caisson de même numéro'),
    'M4': P('M', 'CP bouleau 21', 'Marche', (450,650,300,850,879,900), 'Marche du caisson de même numéro'),
    'M5': P('M', 'CP bouleau 21', 'Marche / plate-forme prolongée', (0,450,363,850,1104,1125), 'Pièce unique entaillée 15×199,5mm pour passage J6'),
    'M6': P('M', 'CP bouleau 21', 'Marche', (0,450,375,562.5,1329,1350), 'Marche du caisson de même numéro'),
    'M7': P('M', 'CP bouleau 21', 'Marche', (0,450,187.5,375,1554,1575), 'Marche du caisson de même numéro'),
    'M8': P('M', 'CP bouleau 21', 'Marche', (0,450,pi(450,3),187.5,1779,1800), 'Marche du caisson de même numéro'),
    'J14n': P('J', 'CP 12 (11,3)', 'Joue unique nord 4 gradins C1–C4 (cuisine)', (450,650,300,311.3,0,879), 'Pièce unique 4 gradins X 450–1250 × Y 300–311,3 × Z 0–879 (devant L1, ferme C1–C4 et N4 côté cuisine)'),
    'J14n3': P('J', 'CP 12 (11,3)', 'Zone de J14n (boîte de contrôle)', (650,850,300,311.3,0,654), 'Zone C3 de la joue unique J14n (jusqu\'au sol devant L1)'),
    'J14n2': P('J', 'CP 12 (11,3)', 'Zone de J14n (boîte de contrôle)', (850,1050,300,311.3,0,429), 'Zone C2 de la joue unique J14n (jusqu\'au sol devant L1)'),
    'J14n1': P('J', 'CP 12 (11,3)', 'Zone de J14n (boîte de contrôle)', (1050,1250,300,311.3,0,204), 'Zone C1 de la joue unique J14n (jusqu\'au sol devant L1)'),
    'J12s': P('J', 'CP 12 (11,3)', 'Joue unique sud C1–C2 + retour C3 (salon)', (850,1050,838.7,850,0,429), 'Pièce unique 3 gradins X 838,7–1250 × Y 838,7–850 × Z 0–654 (devant L2, ferme C1–C2 + bout CM3 jusqu\'au sol)'),
    'J12s1': P('J', 'CP 12 (11,3)', 'Zone de J12s (boîte de contrôle)', (1050,1250,838.7,850,0,204), 'Zone C1 de la joue unique J12s (jusqu\'au sol devant L2)'),
    'J12s3': P('J', 'CP 12 (11,3)', 'Zone de J12s (boîte de contrôle)', (838.7,850,838.7,850,0,654), 'Zone retour CM3 de la joue unique J12s (jusqu\'au sol devant L2)'),
    'CM1': P('CM', 'CP 12 (11,3)', 'Contremarche / cloison', (1238.7,1250,311.3,838.7,0,204), 'Contremarche / cloison CP 12 (11,3 mm) entre J14n et J12s'),
    'CM2': P('CM', 'CP 12 (11,3)', 'Contremarche / cloison', (1038.7,1050,311.3,838.7,27,429), 'Contremarche / cloison CP 12 (11,3 mm) entre J14n et J12s'),
    'CM3': P('CM', 'CP 12 (11,3)', 'Contremarche / cloison', (838.7,850,311.3,838.7,27,654), 'CP 12 (11,3 mm) entre J14n et J12s ; vis coulisses ≤ 10mm'),
    'CM4': P('CM', 'CP 12 (11,3)', 'Contremarche / cloison', (638.7,650,311.3,850,665.3,879), 'Contremarche / cloison CP 12 (11,3 mm) contre J14n'),
    'E2': P('E', 'CP 12 (11,3)', 'Étagère', (450,650,311.3,850,654,665.3), 'Plancher de niche N4 (contre J14n), CP 12 (11,3 mm)'),
    'T1': P('T', 'CP peuplier 15', 'Façade de tiroir', (452,836.7,835,850,30,245), ''),
    'T2': P('T', 'CP peuplier 15', 'Façade de tiroir', (452,836.7,835,850,248,463), ''),
    'T3': P('T', 'CP peuplier 15', 'Façade de tiroir', (452,836.7,835,850,466,651), ''),
    'J5': P('J', 'CP peuplier 15', 'Zone de J6 (boîte de contrôle)', (435,450,562.5,835,27,1104), 'Zone sud-basse de la joue unique J6 (sous M5, jusqu\'au sol)'),
    'J6': P('J', 'CP peuplier 15', 'Joue unique en gradins J5+J6 (C5-C8)', (435,450,375,562.5,27,1329), 'Pièce unique pleine Y 63–835 × Z 27–1779 (sans fenêtre N5) ; M5 entaillée 15×199,5'),
    'J7': P('J', 'CP peuplier 15', 'Zone de J6 (boîte de contrôle)', (435,450,250,375,27,1554), 'Zone basse de la joue unique J6 (jusqu\'au sol)'),
    'CL2': P('CL', 'CP peuplier 15', 'Cloison nord de C7', (0,435,250,265,27,1554), 'Au sol ; ajourée par 2 fenêtres 360mm (Z 1110–1314 et 1332–1524 ; pleine Z 27–1110) ; entaille FM2 ; étayée'),
    'CM7': P('CM', 'CP 12 (11,3)', 'Contremarche / cloison', (0,435,363.7,375,1125,1554), 'CP 12 (11,3 mm) ; entière (volume ex-N5 fermé), repose sur M5 (Z 1125)'),
    'CM6': P('CM', 'CP 12 (11,3)', 'Contremarche / cloison', (0,435,551.2,562.5,1125,1329), 'CP 12 (11,3 mm) ; repose sur M5 à Z 1125'),
    'FPb': P('FN', 'CP marine 5', 'Fond de penderie bas (contre pare-vapeur)', (0,5,265,805,38.3,588.3), 'CP marine 5mm (chute 590×550) ; cordon MS périphérique, 0 vis pare-vapeur X 0'),
    'FPh': P('FN', 'CP marine 5', 'Fond de penderie haut (contre pare-vapeur)', (0,5,265,805,588.3,975), 'CP marine 5mm (plaque 2504×458 B) ; sous FM2 (Z 975), jeu 40mm sous FM1, cordon MS'),
    'PP': P('PP', 'CP peuplier 15', 'Porte de penderie', (30,448,835,850,30,1101), 'Jeu 3mm côté FM3 pour paumelles de surface'),
    'PS': P('PS', 'CP 12 (11,3)', 'Plancher de penderie', (0,435,265,805,27,38.3), 'Échancrure pour FM3 (PS + PSb), CP 12 (11,3 mm)'),
    'J8': P('J', 'CP peuplier 15', 'Zone de J6 (boîte de contrôle)', (435,450,63,187.5,900,1779), 'Zone haute de la joue unique J6 (sur le plan, sous M8)'),
    'J9': P('J', 'CP peuplier 15', 'Zone de J6 (boîte de contrôle)', (435,450,187.5,250,900,1554), 'Zone intermédiaire de la joue unique J6 (sur le plan)'),
    'J10b': P('J', 'CP marine 5', 'Joue murale basse (sous FM2)', (0,5,6,250,900,975), 'CP marine 5mm calée entre PT (Z 900) et FM2 (Z 975), contre CL2 (Y 250)'),
    'J10': P('J', 'CP marine 5', 'Joue murale C7–C8 (au-dessus FM2)', (0,5,6,250,1045,1554), 'CP marine 5mm (fragile route, P1.4) ; Ta17/Ta18/Ta6 collés D3 + vissés 3,5×20 arrière avant pose ; cordon MS continu contre FM2/CL2'),
    'J10h': P('J', 'CP marine 5', 'Joue murale haute (sous M8)', (0,5,6,187.5,1554,1779), 'CP marine 5mm, prolongement en gradin de J10 jusqu\'à M8 (Z 1779) ; 25mm libres avant TQ1'),
    'E3': P('E', 'CP 12 (11,3)', 'Étagère', (5,435,pi(435,3),363,1110,1121.3), 'CP 12 (11,3 mm), 430mm (Π+3), entre J10 et J6, encoches CL2 40×15 et 30×15'),
    'E4': P('E', 'CP 12 (11,3)', 'Étagère', (5,435,pi(435,3),363.7,1332,1343.3), 'CP 12 (11,3 mm), 430mm (Π+3), entre J10 et J6, languette 360mm X 45–405 sur Y 250–363,7'),
    'E5': P('E', 'CP 12 (11,3)', 'Étagère', (5,435,pi(435,3),187.5,1554,1565.3), 'CP 12 (11,3 mm), 430mm (Π+3), entre J10 et J6'),
    'CM8': P('CM', 'CP 12 (11,3)', 'Contremarche / cloison', (5,435,176.2,187.5,1565.3,1779), 'CP 12 (11,3 mm), 430mm entre J10h et J6'),
    'L1': P('L', 'Sapin 27×45', 'Lisse de sol', (450,1238.7,311.3,356.3,0,27), 'Décalée +11,3mm (derrière J14n) ; vis 5×70 dans le plancher'),
    'L2': P('L', 'Sapin 27×45', 'Lisse de sol', (836,1238.7,793.7,838.7,0,27), 'Décalée -11,3mm (derrière J12s) ; un seul tronçon sous CM3 à CM1 (vis 5×70)'),
    'L3': P('L', 'Sapin 27×45', 'Lisse de sol', (72,450,805,850,0,27), 'Vis 5×70 dans le plancher'),
    'L4': P('L', 'Sapin 27×45', 'Lisse de sol', (72,435,250,295,0,27), 'Vis 5×70 dans le plancher'),
    'L5': P('L', 'Sapin 27×45', 'Lisse de sol', (405,450,295,805,0,27), 'Vis 5×70 dans le plancher'),
    'LM': P('LM', 'Sapin 27×45', 'Lisse murale de sol', (27,72,250,850,0,27), "S'arrête à Y 250 (frigo)"),
    'Tv1': P('Tv', 'Sapin 27×45', 'Traverse de tiroir', (450,838.7,790,835,627,654), '27×45 plat : jeu 6mm sur CT3, 3mm sur T3'),
    'Tv2': P('Tv', 'Sapin 27×45', 'Traverse de tiroir', (629,674,311.3,790,627,654), '27×45 plat : bute sur J14n (Y 311,3) et Tv1 (Y 790)'),
    'Tv3': P('Tv', 'Sapin 27×45', 'Traverse haute de penderie', (27,435,808,835,1059,1104), 'Entre FM3 et J5 (L 408mm) sous M5 ; collée D3'),
    'Tm6': P('Tm', 'Sapin 27×45', 'Tasseau mural', (0,27,375,551.2,1284,1329), 'Seul tasseau mural (vis F14-F15 dans V1 ; Y 375–551,2)'),
    'Ta1': P('Ta', 'Sapin 18×18', 'Taquet', (5,435,232,250,1092,1110), 'Porte E3, côté CL2 (18×18 §7c, entre J10 et J6)'),
    'Ta2': P('Ta', 'Sapin 18×18', 'Taquet', (417,435,62,232,1092,1110), 'Porte E3, côté J8/J9'),
    'Ta3': P('Ta', 'Sapin 18×18', 'Taquet', (5,435,232,250,1314,1332), 'Porte E4, côté CL2 (18×18 §7c, entre J10 et J6)'),
    'Ta4': P('Ta', 'Sapin 18×18', 'Taquet', (417,435,62,232,1314,1332), 'Porte E4, côté J8/J9'),
    'Ta5': P('Ta', 'Sapin 18×18', 'Taquet', (417,435,62,187.5,1536,1554), 'Porte E5, côté J8'),
    'Ta6': P('Ta', 'Sapin 18×18', 'Taquet', (5,23,8,187.5,1536,1554), 'Porte E5, côté J10 (collé D3 + vissé arrière)'),
    'Ta7': P('Ta', 'Sapin 18×18', 'Taquet', (450,468,311.3,790,636,654), 'Porte E2 (contre J14n Y 311,3 et Tv1 Y 790, §7c)'),
    'Ta8': P('Ta', 'Sapin 18×18', 'Taquet', (450,468,329.3,835,861,879), 'Porte M4 (derrière Ta14, N4 pleine prof.)'),
    'Ta9': P('Ta', 'Sapin 18×18', 'Taquet', (1050,1068,311.3,838.7,186,204), 'Porte M1 (entre J14n et J12s)'),
    'Ta10': P('Ta', 'Sapin 18×18', 'Taquet', (850,868,311.3,838.7,411,429), 'Porte M2 (entre J14n et J12s)'),
    'Ta11': P('Ta', 'Sapin 18×18', 'Taquet', (27,435,375,393,1311,1329), 'Porte M6'),
    'Ta12': P('Ta', 'Sapin 18×18', 'Taquet', (417,435,363,562.5,1086,1104), 'Porte M5 prolongée, côté J6'),
    'Ta13': P('Ta', 'Sapin 18×18', 'Taquet', (27,45,400,562.5,1086,1104), 'Porte M5 prolongée, côté FM1'),
    'Ta14': P('Ta', 'Sapin 18×18', 'Taquet', (450,638.7,311.3,329.3,861,879), 'Porte M4 sur J14n (prolongé X 638,7 ; contre face int. J14n Y 311,3)'),
    'Ta15': P('Ta', 'Sapin 18×18', 'Taquet', (5,435,345,363,1092,1110), 'Appui arrière E3 (430mm, contre M5 6mm : D3 + 4 vis biais dans M5, §7a)'),
    'Ta16': P('Ta', 'Sapin 18×18', 'Taquet', (45,405,345.7,363.7,1314,1332), 'Appui arrière E4 sur CM7 (entre montants CL2)'),
    'Ta17': P('Ta', 'Sapin 18×18', 'Taquet', (5,23,8,232,1092,1110), 'Porte E3, côté J10 (collé D3 + vissé arrière)'),
    'Ta18': P('Ta', 'Sapin 18×18', 'Taquet', (5,23,8,232,1314,1332), 'Porte E4, côté J10 (collé D3 + vissé arrière)'),
    'Ta19': P('Ta', 'Sapin 18×18', 'Taquet nez', (1220.7,1238.7,311.3,838.7,186,204), 'Porte nez M1 contre CM1 (P1.2)'),
    'Ta20': P('Ta', 'Sapin 18×18', 'Taquet nez', (1020.7,1038.7,311.3,838.7,411,429), 'Porte nez M2 contre CM2 (P1.2)'),
    'Ta21': P('Ta', 'Sapin 18×18', 'Taquet nez', (820.7,838.7,311.3,790,636,654), 'Porte nez M3 contre CM3 (P1.2, contre J14n Y 311,3 et Tv1 Y 790)'),
    'Ta22': P('Ta', 'Sapin 18×18', 'Taquet nez', (620.7,638.7,329.3,835,861,879), 'Porte nez M4 contre CM4 (P1.2, derrière Ta14)'),
    'Ta23': P('Ta', 'Sapin 18×18', 'Taquet nez', (27,435,533.2,551.2,1311,1329), 'Porte nez M6 contre CM6 (18×18 standard, plus de refente sans N5)'),
    'Ta24': P('Ta', 'Sapin 18×18', 'Taquet nez', (0,435,345.7,363.7,1536,1554), 'Porte nez M7 contre CM7 (P1.2, 12mm hors fenêtre CL2)'),
    'Ta25': P('Ta', 'Sapin 18×18', 'Taquet nez', (5,435,158.2,176.2,1761,1779), 'Porte nez M8 contre CM8 (P1.2, 61,6mm avant TQ1)'),
    'Ta26': P('Ta', 'Sapin 18×18', 'Taquet appui L7/Tv6', (0,45,232,250,837,855), 'Reprise porte-à-faux L7 (365mm) sur CL2 + équerre EQ-L7 (P1.4)'),
    'Ta27': P('Ta', 'Sapin 18×18', 'Taquet sous PlEv (sud)', (150,585,-893,-875,37,55), 'Porte PlEv côté AP3/SDB (collé D4/PU + cales sol, P1.4)'),
    'Ta28': P('Ta', 'Sapin 18×18', 'Taquet sous PlEv (nord)', (150,585,-400,-382,37,55), 'Porte PlEv côté JEv/AP1 (collé D4/PU + cales sol, P1.4)'),
    'Ta29a': P('Ta', 'Sapin 18×18', 'Taquet haut J14n (C1)', (1068,1220.7,311.3,329.3,186,204), 'Porte M1 contre J14n (pos. avant M1, 3,5×25)'),
    'Ta29b': P('Ta', 'Sapin 18×18', 'Taquet haut J12s (C1)', (1068,1220.7,820.7,838.7,186,204), 'Porte M1 contre J12s (pos. avant M1, 3,5×25)'),
    'Ta30a': P('Ta', 'Sapin 18×18', 'Taquet haut J14n (C2)', (868,1020.7,311.3,329.3,411,429), 'Porte M2 contre J14n (pos. avant M2, 3,5×25)'),
    'Ta30b': P('Ta', 'Sapin 18×18', 'Taquet haut J12s (C2)', (868,1020.7,820.7,838.7,411,429), 'Porte M2 contre J12s (pos. avant M2, 3,5×25)'),
    'Tp1a': P('Ta', 'Sapin 18×18', 'Tasseau de pied C1 est (L1)', (1198.7,1238.7,311.3,329.3,27,45), 'Sur L1 contre J14n dans C1 fermé ; posé avant M1 ; 4×40 vert. + 3,5×25 horiz. décalée 14mm'),
    'Tp1b': P('Ta', 'Sapin 18×18', 'Tasseau de pied C1 est (L2)', (1198.7,1238.7,820.7,838.7,27,45), 'Sur L2 contre J12s dans C1 fermé ; posé avant M1 ; 4×40 vert. + 3,5×25 horiz. décalée 14mm'),
    'Tp2a': P('Ta', 'Sapin 18×18', 'Tasseau de pied C1 ouest (L1)', (1050,1090,311.3,329.3,27,45), 'Sur L1 contre J14n dans C1 fermé ; posé avant M1 ; 4×40 vert. + 3,5×25 horiz. décalée 14mm'),
    'Tp2b': P('Ta', 'Sapin 18×18', 'Tasseau de pied C1 ouest (L2)', (1050,1090,820.7,838.7,27,45), 'Sur L2 contre J12s dans C1 fermé ; posé avant M1 ; 4×40 vert. + 3,5×25 horiz. décalée 14mm'),
    'Tp3a': P('Ta', 'Sapin 18×18', 'Tasseau de pied C2 ouest (L1)', (850,890,311.3,329.3,27,45), 'Sur L1 contre J14n dans C2 fermé ; posé avant M2 ; 4×40 vert. + 3,5×25 horiz. décalée 14mm'),
    'Tp3b': P('Ta', 'Sapin 18×18', 'Tasseau de pied C2 ouest (L2)', (850,890,820.7,838.7,27,45), 'Sur L2 contre J12s dans C2 fermé ; posé avant M2 ; 4×40 vert. + 3,5×25 horiz. décalée 14mm'),
    'Tp4a': P('Ta', 'Sapin 18×18', 'Tasseau de pied J14n C3–C4 (L1)', (480,560,311.3,329.3,27,45), 'Sur L1 contre J14n (5,7mm avant CT1 Y 335 ; 5×70 L1 X 580 dégagée) ; 4×40 vert. + 3,5×25 horiz. décalée'),
    'Tp4b': P('Ta', 'Sapin 18×18', 'Tasseau de pied J14n C3–C4 (L1)', (710,790,311.3,329.3,27,45), 'Sur L1 contre J14n (5,7mm avant CT1 Y 335) : 4×40 vert. (22mm prise) + 3,5×25 horiz. décalée ≥15mm'),
    'Tp5a': P('Ta', 'Sapin 18×18', 'Tasseau de pied J5+J6 (L5/PS)', (417,435,310,410,38.3,56.3), 'Côté penderie sur PS (11,3)/L5 : 4×50 vert. (20,7mm prise) + 3,5×25 horiz. décalée 20mm'),
    'Tp5b': P('Ta', 'Sapin 18×18', 'Tasseau de pied J5+J6 (L5/PS)', (417,435,680,780,38.3,56.3), 'Côté penderie sur PS (11,3)/L5 : 4×50 vert. (20,7mm prise) + 3,5×25 horiz. décalée 20mm'),
    'Tp6a': P('Ta', 'Sapin 18×18', 'Tasseau de pied CL2 (L4/PS)', (90,190,265,283,38.3,56.3), 'Côté penderie sur PS (11,3)/L4 : 4×50 vert. (20,7mm prise) + 3,5×25 horiz. décalée 20mm'),
    'Tp6b': P('Ta', 'Sapin 18×18', 'Tasseau de pied CL2 (L4/PS)', (290,390,265,283,38.3,56.3), 'Côté penderie sur PS (11,3)/L4 : 4×50 vert. (20,7mm prise) + 3,5×25 horiz. décalée 20mm'),
    'Tp7a': P('Ta', 'Sapin 18×18', 'Tasseau de pied C2 est (L1)', (998.7,1038.7,311.3,329.3,27,45), 'Sur L1 contre J14n dans C2 fermé ; posé avant M2 ; 4×40 vert. + 3,5×25 horiz. décalée 14mm'),
    'Tp7b': P('Ta', 'Sapin 18×18', 'Tasseau de pied C2 est (L2)', (998.7,1038.7,820.7,838.7,27,45), 'Sur L2 contre J12s dans C2 fermé ; posé avant M2 ; 4×40 vert. + 3,5×25 horiz. décalée 14mm'),
    'FM1': P('FM', 'Sapin 27×95 recoupé H 89', 'Tasseau de fixation murale', (0,27,400,800,1015,1104), "27×95 recoupé H 89 mm (Option A P8) ; vissé ossature V1/TR2 (F1-F5 à Z 1033)"),
    'FM2': P('FM', 'Sapin 27×70', 'Tasseau de fixation murale', (0,27,0,400,975,1045), "27×70 ; vissé dans l'ossature (F6-F9)"),
    'FM3': P('FM', 'Sapin 27×45', 'Tasseau de fixation murale', (0,27,805,850,0,1104), "Retenu (préco 5c) : 4 équerres L 25×20×2 (chant sud FM3 / V3, Z 220/445/670/890 ; zéro débord salon)"),
    'TQ1': P('TQ', 'Acier cornière 40×40×3', 'Cornière sous M8 (soudée PL1/PL2)', (30,420,pi(30,3),pi(420,40),1739,1779), '390mm en X / 393,5mm réel (pente 7,68°) ; soudée PL1/PL2 ; 4× 4×20 dans M8'),
    'FRIGO': P('ENV', '—', 'Frigo Beldeko 121 L (595×545×818, 32 kg)', (55,600,-345,250,0,818), 'BUT/CDiscount 380 € ; retrait socle 80–100, grille >200 cm², prise accessible'),
    'CT1': P('ENV', '—', 'Enveloppe de caisse de tiroir', (463,825.7,335,835,40,215), 'Largeur 362,7mm, jeu 13,0mm/côté (coulisse 45kg ép. 12,7mm)'),
    'CT2': P('ENV', '—', 'Enveloppe de caisse de tiroir', (463,825.7,335,835,258,433), 'Largeur 362,7mm, jeu 13,0mm/côté (coulisse 45kg ép. 12,7mm)'),
    'CT3': P('ENV', '—', 'Enveloppe de caisse de tiroir', (463,825.7,335,835,476,621), 'Largeur 362,7mm, jeu 13,0mm/côté (coulisse 45kg ép. 12,7mm)'),
    'PSb': P('PS', 'CP 12 (11,3)', 'Plancher de penderie', (27,435,805,835,27,38.3), 'Échancrure pour FM3 (PS + PSb), CP 12 (11,3 mm)'),
    'PL1': P('PL', 'Acier 40×3', 'Platine droite (soudée TQ1)', (35,75,pi(35),pi(75,3),1740,2000), 'Alignée dans TQ1 (0 débord X) ; soudée en bas'),
    'PL2': P('PL', 'Acier 40×3', 'Platine droite (soudée TQ1)', (375,415,pi(375),pi(415,3),1740,2000), 'Alignée dans TQ1 (0 débord X) ; soudée en bas'),
    'PT': P('PT', 'CP Twin Okoumé CTBX 18', 'Plan de travail', (0,600,-920,250,882,900), 'Une pièce en L avec PTa'),
    'PTa': P('PT', 'CP Twin Okoumé CTBX 18', 'Avancée du plan', (450,600,250,300,882,900), 'Contre le chant de M4 (W1/W2)'),
    'L7': P('LL', 'Sapin 45×27 plat', 'Lisse arrière du plan', (0,45,-950,205,855,882), 'Vis dans MC1 et MC2 ; encoche cloison SDB ; bute sur Tv6 Y 205'),
    'Tv4': P('Tv', 'Sapin 27×45 sur chant', 'Rail avant du plan', (558,585,-920,300,837,882), 'Reculé 15mm (façade affleurante X 600) ; appui AP2 ; bute sur J14n (Y 300)'),
    'Tv5': P('Tv', 'Sapin 27×45 plat', 'Raidisseur sous J8/J9', (435,480,63,223,855,882), 'RAIDISSEUR seul (aucun appui au sol) — ne pas compter comme appui porteur'),
    'AP1': P('Tv', 'Sapin 27×45', 'Pied avant côté évier/frigo', (540,585,-377,-350,0,837), 'Reculé 15mm (façade affleurante X 600) ; niche frigo 600mm'),
    'AP2': P('Tv', 'Sapin 27×45', 'Pied sous Tv4', (540,585,263,290,0,837), 'Reculé 15mm sous Tv4 (masqué par FAP2)'),
    'AP3': P('Tv', 'Sapin 27×45', 'Pied avant côté cloison SDB', (540,585,-920,-893,0,837), 'Reculé 15mm (façade affleurante X 600)'),
    'AP4': P('Tv', 'Sapin 27×45', 'Pied arrière sous L7', (0,27,-920,-875,0,855), 'Calé contre pare-vapeur sans le percer'),
    'Tv6': P('Tv', 'Sapin 27×45 plat', 'Appui du plan sur CL2', (0,435,205,250,855,882), '27×45 plat ; collé et vissé sur CL2'),
    'PEv': P('PP', 'CP peuplier 15', 'Porte meuble sous évier', (585,600,-918,-354,70,880), 'Affleurante X 600 ; charnières Ø35 côté frigo (Y −354, jeu 4mm)'),
    'BTv': P('PP', 'CP peuplier 15', 'Bandeau avant (cache Tv4)', (585,600,-350,250,837,882), 'Affleurant X 600 ; masque Tv4 au-dessus du frigo (lot finitions §7f)'),
    'FAP2': P('PP', 'CP peuplier 15', 'Fileur vertical (cache AP2)', (585,600,250,300,0,882), 'Affleurant X 600 ; ferme interstice 50mm escalier/frigo (lot finitions §7f)'),
    'JEv': P('FN', 'CP marine 5', 'Joue séparation frigo/évier', (55,585,-382,-377,0,837), 'CP marine 5mm contre AP1 ; embases charnières dans AP1 (lot finitions §7f)'),
    'FTk': P('FN', 'CP marine 5', 'Fond technique démontable (15 cm)', (145,150,-893,-382,0,650), 'CP marine 5mm à X 150 sous bac évier ; accès KC7 (lot finitions §7f)'),
    'PlEv': P('PS', 'CP 12 (11,3)', 'Plancher bas surélevé évier', (150,585,-893,-382,55,66.3), 'Surélevé Z 55–66,3 (435×511mm, CP 12 basique NON marine — vernir/hydrofuger, lot finitions §7f)'),
    'Plth': P('FN', 'CP marine 5', 'Plinthe basse sous évier', (585,590,-918,-354,0,70), 'CP marine 5mm retrait 10mm sous PEv ; ventilation libre (lot finitions §7f)'),
}

# Paires en contact ou faux positifs admis au contrôle de collision
ADMIS = {frozenset(p) for p in (("CL2", "FM2"), ("E3", "CL2"), ("E4", "CL2"), ("M5", "J6"), ("M5", "J7"), ("TQ1", "PL1"), ("TQ1", "PL2"))}
# Pièces sans effet dans la zone du plan (convention de comptage : 126 avec, 124 sans)
PLATINES = ("PL1", "PL2")
ENVIRONNEMENT = ("FRIGO", "CT1", "CT2", "CT3")        # frigo + enveloppes de caisses de tiroirs
PLAN_DE_TRAVAIL = ("PT", "PTa", "L7", "Tv4", "Tv5", "Tv6", "AP1", "AP2", "AP3", "AP4", "PEv", "BTv", "FAP2", "JEv", "FTk", "PlEv", "Plth", "Ta26", "Ta27", "Ta28")
# Lot habillage cuisine différé après mise en service de l'escalier (§7f, phase 12)
LOT_FINITIONS_CUISINE = ("BTv", "FAP2", "JEv", "FTk", "PlEv", "Plth")
# Tringle de penderie (accessoire hors boîtes de découpe bois) : centrée Y 550 (P2.1 : 285 mm de PP et CL2), Z 1015 (58,5mm libres sous Ta12/Ta13, 965,5mm sous tringle)
TRINGLE = dict(diam=25, x=(27, 435), y=550, z=1015, support="2 supports suspendus sous M5 (ou brides sur J6 à Y 550 / cale sous FM1 à X 27)")
# Niche N5 supprimée : joue unique J5+J6 pleine (Y 63–835 × Z 27–1779), sans fenêtre ni linteau
FENETRE_N5 = None
# Décroché du toit à 2 pentes (relevé Henri 29/12/2026) : au droit de Y = 850 (juste avant Fen-S),
# monte de Z 2130 (mur X = 0) à Z 2540 (X = 759), reste plat jusqu'à X = 1541 puis redescend à Z 2130 (X = 2300).
DECROCHE_TOIT = dict(y=850, z_mur=2130, x_plat=(759, 1541), z_plat=2540, x_max=2300)
def toit_z(x):
    """Hauteur Z (mm) du rampant/décroché du toit à Y = 850 selon X."""
    if x <= 759: return 2130.0 + (2540.0 - 2130.0) * x / 759.0
    if x <= 1541: return 2540.0
    return 2540.0 - (2540.0 - 2130.0) * (x - 1541.0) / (2300.0 - 1541.0)

# Garde-corps sud par corde unique tissée de haut en bas en zig-zag — OPTION B M4 + M5 VALIDÉE (Henri 29/12/2026 ; V15, D26, GC-P supprimé)
# Une seule corde Ø10–12 mm lacée d'un seul tenant entre 7 pitons/vis à œil : M5 (5 pitons, Y 821 = axe Tv3, Z 1125, prise M5+Tv3)
# et M4 (2 pitons, Y 825, Z 900, traversant + rondelle large + écrou) et 8 pitons dans le décroché du toit (Y 850, Z 2138–2476),
# soit 14 brins continus serrés qui s'écartent en V (entraxe ≤ 100 mm).
GARDE_CORPS = dict(
    type="corde_tissee_continue",
    potelet=None,
    option_retenue="M4+M5",
    corde_diam=12,
    cordes_y=821,
    marches_m4_y=825,
    marches_m5_x=(58, 143, 228, 313, 398),
    toit_m5_x=(32, 106, 185, 270, 355, 440),
    marches_m4_option_x=(490, 590),
    toit_m4_option_x=(540, 640),
    main_courante_volee2=dict(x=60, y=(568, 187), z=(2128, 2585)),
    ancrages=dict(
        **{"A-GC5": dict(cible="M5 + M4 + décroché toit", y=821, x=(58, 143, 228, 313, 398, 490, 590), phase="13.1",
                         note="1 corde continue Ø10–12 mm (~17,4 m nets, ach. 19–20 m) en V : 5 pitons longs M5+Tv3 (Y 821, marge 29), 2 pitons traversants M4 (Y 825, marge 25 + rondelle + écrou borgne / tige recoupée), 8 pitons toit (1er X 32 hors lambris 16 mm) sur lisse d'ancrage + Tescon + essai traction"),
           "A-GC3": dict(cible="TR1", y=568, z=(2128,), phase="3.2", note="pied bas M-Cr (+50°, déport X 60 devant lambris 16 → 44 mm libres), 6×90 + Tescon"),
           "A-GC4": dict(cible="V1", y=417, z=(2310,), phase="3.2", note="appui haut M-Cr (2× 6×90, déport X 60 devant lambris 16 + Tescon) → M8 (Y 187, Z 2585)")}
    ),
)

def garde_corps_path(include_m4=True):
    """Chemin continu [(x, y, z), ...] de la corde tissée en V (Option B M4 + M5 par défaut) du décroché du toit (Y 850) aux marches (Y 842)."""
    GC = GARDE_CORPS; DT = DECROCHE_TOIT; cy5 = GC["cordes_y"]; cy4 = GC.get("marches_m4_y", cy5)
    dy = DT["y"]
    zm5 = PIECES["M5"].box[5]; zm4 = PIECES["M4"].box[5]
    ts, bs = GC["toit_m5_x"], GC["marches_m5_x"]
    pts = [(ts[0], dy, toit_z(ts[0]))]
    for bx, tx in zip(bs, ts[1:]):
        pts.append((bx, cy5, zm5))
        pts.append((tx, dy, toit_z(tx)))
    if include_m4:
        for bx, tx in zip(GC["marches_m4_option_x"], GC["toit_m4_option_x"]):
            pts.append((bx, cy4, zm4))
            pts.append((tx, dy, toit_z(tx)))
    return pts
# Sécurité transport sur route (P1.1 — tiny house sur remorque)
MODE_ROUTE = dict(
    loquets=("T1", "T2", "T3", "PP", "PEv"),  # 5 push-locks / loquets à pêne (aimants insuffisants)
    frigo="2 butées sol démontables BFr1/BFr2 (Sapin 18×18 × 120 mm, 4× 4×40 dans plancher 24mm) dans le retrait socle 80–100mm (Y −330..−210 & 120..240 : centre 330mm libre > 200 cm², 0 plinthe fermée, prise accessible)",
    butee_frigo=dict(
        option="a",
        section="Sapin 18×18",
        longueur_mm=120,
        qte=2,
        zones=(dict(id="BFr1", y=(-330, -210), z=(0, 18)), dict(id="BFr2", y=(120, 240), z=(0, 18))),
        retrait_socle_mm=(80, 100),
        x_zone="retrait socle (~520–538 mm, zéro saillie X ≤ 600 ; tracé exact contre pieds/socle en 12.4)",
        espace_central_mm=330,
        vis="4×40",
        vis_qte=4,
        prise_sol_mm=22,
        bois_source="barre marge +1 Sapin 18×18 (B:2.2)",
    ),
    evier="inox 0,6mm : 4 languettes pré-percées (20×2mm) vissées dans la tranche verticale PT 18mm (4× 3,5×16, avant-trou Ø2,0) + silicone élastique continu (sans rainure U)",
    etageres="Option c : vider E3, E4, E5 avant roulage (0 rebord bois, 0 vis)",
    pieds=dict(
        AP1="pion Ø8 + mastic MS au sol + 1 équerre L 25×20×2 (4× 4×20) sous Tv4",
        AP2="pion Ø8 + mastic MS au sol + 1 équerre L 25×20×2 (4× 4×20) sous Tv4",
        AP3="pion Ø8 + mastic MS au sol + 1 équerre L 25×20×2 (4× 4×20) sous Tv4",
        AP4="2 vis 4×40 sous L7 + mastic MS au sol (0 vis pare-vapeur X 0)",
    ),
    essieu="intégrer poids total complet (bois + plan + Beldeko 32 kg + évier + poubelle + quincaillerie) au bilan par essieu",
    equilibre_gd="vérifier la répartition gauche / droite sur la remorque (bloc escalier + frigo + évier concentrés côté mur X = 0 : compenser à l'opposé et peser par roue avant roulage)",
)
# Fiche matériel & fournitures connues (achetées ou à acheter — B:2.1 / B:2.3)
FRIGO_FICHE = dict(
    modele="Beldeko Réfrigérateur Encastrable Sous Plan 121 L (Marque Française)",
    fournisseur="BUT / CDiscount",
    prix_eur=380.0,
    statut="à acheter",
    poids_kg=32.0,
    volume_l="121 L (104 L réfrig. + 17 L congél. 4★)",
    classe="E (148 kWh/an · 38 dBA · R600)",
    dim_mm=(595, 545, 818),
    h_pieds_mm=(818, 898),
    niche_mm="600 × ≥550 × 820–900",
    socle_mm=(100, 180),
    bas_porte_mm=(164, 244),
    retrait_socle_mm=(80, 100),
    ventilation="frontale par grille en bas > 200 cm² (0 plinthe fermée devant)",
    fixation="montage pantographe (kit inclus) ; prise accessible à tout moment",
)
# Sécurité chutes et accrochages escalier (P1.3b, P1.3c, P1.3d — v15.9)
SECURITE_ESCALIER = dict(
    capotage_platines=dict(
        pieces=("PL1", "PL2"),
        z=(1800, 2000),                   # dépassement 200 mm au-dessus de M8 (Z 1800), 134 mm ouverts sous S1 (Z 1934), 16 mm sous plancher (Z 2016)
        obligatoire=True,
        solution="VALIDÉ (CP 12 complet, 0 € chutes) : 2 capots U amovibles CP 12 (65×200×15,3 mm, fente 42 mm, joues en L 25/15,3 mm, chapeau haut, R 3 mm) verrouillés sous S1 par barre arrière CP 12 (65×30×11,3 Z 1840) + 2× 3,5×20 : accès vis S1 5×30 (Z 1965/1990) libre",
    ),
    antiderapant_finition=dict(
        marches=("M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8"),
        solution="vitrificateur escalier mat antidérapant R10 (2–3 couches, ~0,5 L) + chanfrein R 2 mm (P5 validé)",
    ),
    butee_m4_pt=dict(
        x=(450, 600), y=300, z=900,       # arête commune M4 / avancée PTa (hors vis W1/W2 à Y ≈ 280)
        hauteur_max=15,
        solution="baguette chêne 12×15 mm arrondie (R 2–3 mm) collée à Y 300 sur X 450–600, Z 900 (P5 validé)",
    ),
)
# Critères d'essais (3 protocoles distincts — C:3.4 : marches, plan PT/Tv4, corde A-GC5)
CRITERES_ESSAIS = dict(
    charge_kg=120, fleche_max_mm=2.0, residuelle_max_mm=0.5, craquement=False, marge_bord_d5_mm=15,
    plan_note="charge d'usage à fixer (Tv4 seul 27×45 portée 613 mm fléchit ≈ 2,5 mm sous 120 kg au centre : ne pas juger un défaut à 2 mm)",
    corde_note="traction horizontale (charge et déplacement admis à fixer avec le choix des pitons et de la lisse haute)",
)
# Meuble cuisine affleurant (27/12) : porte PEv + poubelle coulissante modélisés ; crédence KC6 5 mm réglée ; ouvert : charnières Ø35
# Parements mur gauche (v15.34 — validé Henri) : posés APRÈS l'escalier autour de l'emprise (0 parement derrière escalier, frigo ni L7)
PAREMENT_MUR = dict(
    credence=dict(mat="Crédence", ep_mm=5, z=(900, 1479), y=(-915, 6),
                  note="Posée sur ossature AU-DESSUS de PT (Z 900) sous Fen-C et à gauche à mi-hauteur Fen-C (Z ≈ 1479) ; affleure J10/J10b (5 mm), découpe bout FM2 ; jeu 40 mm devant socle robinet"),
    lambris=dict(mat="Lambris peuplier", ep_mm=16, pose="après escalier, uniquement autour (0 derrière escalier, frigo ni L7)",
                 ouvrants_verifies=True,
                 apres_fab=("Profilé/baguette sur ressaut 11 mm à mi-hauteur Fen-C (Z ≈ 1479 : crédence 5 → lambris 16)",
                            "Chant propre sur saillie 11 mm le long de J10/J10h (5 mm)",
                            "Léger décaissé 2 mm au dos du lambris au droit des équerres EQ1–EQ4 (Y 850–870)")),
)

# Évier (D15 + D19, relevé Henri — inox 0,6 mm, déjà acheté ; sans rainure U sous paillasse) : hors PIECES (le plan PT reste une boîte ; découpe = données)
# Évier 757 × 450 posé sur le plan ; bac 437 côté cloison SDB, égouttoir (paillasse) 320 côté frigo ; profondeur du bac 250, paillasse à plat au silicone (sans rainure U).
# Jeu de 40 contre la cloison SDB (= jeu avant de 40 au chant du plan, X 560 → 600). Appui du rebord : 12 mm tout autour (découpe = contour − 12 par côté).
# Découpe traversante sous le bac seulement ; 4 languettes pré-percées (20×2 mm) vissées dans la tranche verticale PT 18mm (3,5×16) + silicone continu.
EVIER = dict(
    statut="déjà acheté",
    matiere="Inox",
    inox_ep_mm=0.6,
    contour=(110, 560, -880, -123),            # X, Y du rebord (757 en Y × 450 en X)
    appui=12,                                  # bande d'appui du rebord sur le plan
    bac_y=(-880, -443), egouttoir_y=(-443, -123),   # bac 437 / égouttoir 320
    decoupe=(122, 548, -868, -455),            # traverse le plan : 426 en X × 413 en Y
    bac_profondeur=250, bac_z=(650, 882),      # dessous du bac ≈ Z 650 (rebord et paroi négligés) ; 232 sous le dessous du plan
    rainure=None,                              # supprimée : languette paillasse repliée/coupée et collée au silicone à plat
    paillasse_fix="à plat sur PT au silicone sanitaire (languette repliée ou découpée, sans rainure U)",
    languettes_serrage=dict(qte=4, hauteur=20, epaisseur=2, vis="3,5×16", pose="tranche verticale découpe PT 18mm, avant-trou Ø2,0 (10mm de marge devant Tv4 à X 558)"),
    robinet=dict(x=75, y=-661.5, percage=35, hauteur=300, socle_max=60, dessous_max=56),   # y = axe du bac ; socle et dessous = enveloppes admissibles
)

# Mezzanine (référence, hors contrôle de collision)
MEZZANINE = dict(
    plancher_poly=[(0, 0), (2300, 310), (2300, -920), (0, -920)], plancher_z=(2016, 2030),
    rive_z0=1905, S1_ep=35, S1_poly=[(0, 0), (2300, 310), (2300, 275), (0, -35)], S1_z=(1934, 2016),
    R1=dict(y=(-160, 400), z=(1980, 2060)))

# Ossature du mur gauche (schéma de Henri du 11/12/2026, recalé sur son relevé D02 du 17/12, corrigé les 19 et 20/12 ; AUTORITAIRE) : (désignation, y0, y1, z0, z1, section, rôle)
OSSATURE = {
 "LB":  ("Lisse basse", -920, 1000, 0, 15, "15 en Z", "pose sur le plancher, affleure le mur"),
 "V1":  ("Montant", 400, 435, 15, 2870, "35 en Y × 80 en X", "F1, F14-F15"),
 "V2":  ("Montant haut", 750, 830, 2145, 2870, "80 en Y", ""),
 "V3":  ("Montant, jambage nord de Fen-S", 838, 873, 15, 2145, "35 en Y × 80 en X", "F10-F13"),
 "TR1": ("Traverse haute", 435, 838, 2110, 2145, "35 en Z", ""),
 "TR2": ("Traverse", 435, 838, 1015, 1051, "36 en Z × 80 en X", "F2-F5"),
 "TR3": ("Traverse", -160, 400, 977, 1015, "38 en Z × 80 en X", "F6-F9"),
 "TR4": ("Traverse basse de Fen-S", 873, 1428, 1187, 1222, "35 en Z", "se prolonge côté salon"),
 "TR5": ("Traverse haute de Fen-S", 873, 1428, 1695, 1730, "35 en Z", "se prolonge côté salon"),
 "R1":  ("Traverse de mezzanine", -160, 400, 1980, 2060, "80 en Z", "porte la mezzanine"),
 "MC1": ("Montant côté cuisine", -195, -160, 15, 2870, "35 en Y × 80 en X", "vis de L7"),
 "MC2": ("Montant de rive côté SDB", -950, -915, 15, 2870, "35 en Y × 80 en X", "vis de L7 ; jambage droit de Fen-C ; 30 dans la cloison"),
 "TR6": ("Traverse basse de Fen-C", -915, -195, 1187, 1222, "35 en Z", ""),
 "TR7": ("Traverse haute de Fen-C", -915, -195, 1736, 1771, "35 en Z", ""),
 "TR8": ("Traverse haute côté cuisine", -915, -195, 2145, 2180, "35 en Z", ""),
}
FENETRES = {"Fen-C": (-915, -195, 1222, 1736), "Fen-S": (873, 1428, 1222, 1695)}   # (y0, y1, z0, z1), plan du mur X<0 ; Fen-S calée au nu de V3 (873)
FENETRES_OUVRANT_EP = {"Fen-C": 40}   # épaisseur menuiserie confirmée par Henri (testée IRL : passe bien)
PLAFOND_Z = 2870                      # haut des montants mur gauche après décroché (V1/V2/MC1/MC2 : Z 15→2870 ; 2855 utiles sur LB 15)
PLAFOND_FAITAGE_Z = 3090              # point le plus haut au-dessus et au milieu de la mezzanine (X 1150, h utile 1060 sur Z 2030)
PLAFOND_FAITAGE_X = 1150

# Fixations : (réf, type de vis, quantité, élément, fixé sur, note)
FIXATIONS = [
 ("F1", "5×80", 1, "FM1", "V1", "Y 417, Z 1033 (18 mm du bas FM1 et TR2)"),
 ("F2-F5", "5×80", 4, "FM1", "TR2", "Y 500, 600, 700, 790 ; Z 1033 (centré TR2 Z 1015–1051)"),
 ("F6-F9", "5×80", 4, "FM2", "TR3", "Y 60, 160, 260, 360 ; Z 997"),
 ("F10-F13", "équerre L 25×20×2", 4, "FM3", "V3 (plat)", "Z 220, 445, 670, 890 : aile 25 FM3 + aile 20 V3 (4× 4×30 par éq. ; var. §7b 68 mm)"),
 ("F14-F15", "5×80", 2, "Tm6", "V1", "Y 417 ; Z 1295, 1318 ; + colle D3"),
 ("L7", "5×80", 2, "L7", "MC1", "Opt. a (V21 RÉGLÉ) : 2 vis 5×80 dans MC1 (Y −195→−160) + Tescon ; bout SDB sur AP4 (0 vis MC2 / 0 trappe SDB) ; pos. X/Y avant 4.1"),
 ("M5-FM1", "4×40", 3, "M5", "FM1", "Y 600, 700, 790 ; par dessus + lamage Ø10 prof. 6 mm / bouchon bouleau + retouche R10 + D3"),
 ("TQ1-M8", "4×20", 4, "TQ1 (cornière)", "M8", "X 100, 190, 280, 350 ; par dessous dans bouleau 21 (17 mm de prise, marge 4 mm)"),
 ("PL-haut", "5×30", 4, "PL1, PL2", "S1", "Z 1965 et 1990 ; 2/platine (tête large plate/TX25 charpente ou inox A2, acier Ø5,5 / S1 Ø3,2, réserve 8mm, EC5 ~345–430 kg)"),
 ("PL-bas", "soudure", 2, "PL1, PL2", "TQ1 (cornière)", "cordons soudés définitifs sur cornière 40×40×3 (soudeur pro)"),
 ("AP2-haut", "équerre L 25×20×2", 1, "AP2", "Tv4", "liaison haute sous Tv4 sur chant (4 vis 4×20, impossible en 4×40 traversant 45 mm)"),
 ("W1-W2", "4×50", 2, "PTa", "M4", "retenu (P11-5b / D04) : biais ≈ 17°, X 500 et 560, Y ≈ 280 ; + PU (sans dominos)"),
 ("Tv2-Tv1", "4×50", 1, "Tv2", "Tv1", "about collé et vissé à Y 790 (≥ 1)"),
 ("LM", "5×70", 5, "LM", "plancher", "Y 300, 420, 540, 660, 780 ; + mastic-colle MS"),
 ("L1", "5×70", 5, "L1", "plancher", "X 580, 700, 900, 1100, 1180 (hors Tp4a/Tp4b/Tp1a ; Y 333,8 derrière J14n) ; + MS"),
 ("L2", "5×70", 3, "L2", "plancher", "X 900, 1100, 1180 (dégage Tp1b X 1198,7 ; Y 816,2 derrière J12s) ; + MS"),
 ("L3", "5×70", 3, "L3", "plancher", "X 130, 260, 390 ; + mastic-colle MS"),
 ("L4", "5×70", 3, "L4", "plancher", "X 130, 255, 380 ; + mastic-colle MS"),
 ("L5", "5×70", 4, "L5", "plancher", "Y 350, 470, 590, 710 ; + mastic-colle MS"),
 ("PP", "paumelle de surface", 3, "PP", "FM3", "Z 180, 565, 950 (jeu 3mm ; vis 4×16 côté PP 15mm / 4×25 côté FM3)"),
]

# Assemblages caissons, marches, étagères, tiroirs et équerres (P1.2 — méthode unique : colle D3 + tasseau vissé, JAMAIS dans un chant de 5 ou 10 mm)
# Format identique à FIXATIONS : (réf, vis, qté, élément, fixé sur, note)
ASSEMBLAGES = [
 ("EQ1-EQ4-vis", "4×30", 16, "EQ1–EQ4", "FM3 + V3", "4 vis/équerre (2 chant sud FM3 + 2 plat V3) ; sorties du lot générique"),
 ("M1-Ta", "4×30", 12, "M1 (bouleau 21)", "Ta9, Ta19, Ta29a/b", "par dessus (C1 fermé) : lamage Ø10 prof. 6 mm / bouchons bouleau + retouche R10 + D3 (15mm prise)"),
 ("M2-Ta", "4×30", 12, "M2 (bouleau 21)", "Ta10, Ta20, Ta30a/b", "par dessus (C2 fermé) : lamage Ø10 prof. 6 mm / bouchons + R10 + D3 (ou sans D3/bouchons si trappe)"),
 ("M3-Ta", "4×30", 4, "Ta21", "M3 (bouleau 21)", "par dessous, fraisé 2mm + colle D3 (nez sous CM3)"),
 ("M3-Tv", "4×40", 6, "Tv1, Tv2", "M3 (bouleau 21)", "par dessous traversant 27mm plat (13mm prise, 15mm si fraisé 2mm) + D3"),
 ("M4-Ta", "4×30", 11, "Ta8, Ta14, Ta22", "M4 (bouleau 21)", "4 (Ta8) + 3 (Ta14) + 4 (Ta22), par dessous fraisé 2mm + colle D3"),
 ("M5-Ta", "4×30", 6, "Ta12, Ta13", "M5 (bouleau 21)", "par dessous, fraisé 2mm + colle D3"),
 ("M5-Tv3", "4×40", 3, "M5 (bouleau 21)", "Tv3 (sapin 45)", "par dessus + lamage Ø10 prof. 6 mm / bouchon bouleau + retouche R10 + D3 (25mm prise)"),
 ("M6-Ta", "4×30", 6, "Ta11, Ta23", "M6 (bouleau 21)", "par dessous, fraisé 2mm + colle D3 (Ta23 18×18 standard, sans N5)"),
 ("M6-Tm6", "4×40", 2, "M6 (bouleau 21)", "Tm6 (sapin 45)", "par dessus + lamage Ø10 prof. 6 mm / bouchon bouleau + retouche R10 + D3 (complément F14–F15)"),
 ("M7-Ta", "4×30", 3, "Ta24", "M7 (bouleau 21)", "par dessous, fraisé 2mm + colle D3 (essai 120 kg prioritaire)"),
 ("M8-Ta", "4×30", 3, "Ta25", "M8 (bouleau 21)", "par dessous, fraisé 2mm + colle D3 (essai 120 kg prioritaire)"),
 ("Ta-J", "4×30", 23, "Ta1–Ta5, Ta7, Ta8, Ta12", "J6/CL2", "par le tasseau vers CP 15 (fraisé 2mm, butée prof. 1 mm max → 14mm prise) + D3"),
 ("Ta-CM", "3,5×25", 50, "Ta9–Ta11, Ta14, Ta16, Ta19–Ta25, Ta29a/b, Ta30a/b", "CM1–CM4, CM6–CM8, J12s, J14n", "par le tasseau 18mm → 7mm dans CP 12 (11,3 mm, 0 vis visible) + D3"),
 ("Ta-J10", "3,5×20", 9, "Ta17, Ta18, Ta6", "J10, J10h (CP 5)", "par l'arrière du CP 5 AVANT pose (5+15mm dans tasseau) + colle D3"),
 ("Ta15-M5", "3,5×25", 4, "Ta15 (appui 6mm M5)", "sous-face M5 + E3", "§7a : 4 vis biais bas→haut dans M5 + D3 (renforce appui chant 6mm)"),
 ("E-Ta", "3,5×25", 19, "Ta1–Ta7, Ta17, Ta18", "E2, E3, E4, E5", "par dessous du tasseau (18+7mm dans CP 12 [11,3], 0 trou dessus) + D3"),
 ("FP-MS", "colle MS", 2, "FPb, FPh (CP 5)", "pare-vapeur X 0", "cordon MS (vérif. compatibilité membrane) + option tasseau retenue sur CL2/FM3 (0 vis X 0)"),
 ("CT-fl", "3,5×25", 12, "CT1–CT3 flancs", "arrière CP 12 (11,3)", "4 vis/caisse à plat (2.2) : exception chant CP 12, avant-trou Ø2 oblig. + serrage latéral + D3"),
 ("CT-av", "3,5×25", 12, "CT1–CT3 avants pleins", "flancs CP 12 (11,3)", "Option B P6 (2.2) : exception chant CP 12, avant-trou Ø2 oblig. + serrage latéral + D3"),
 ("CT-fd", "3,5×20", 18, "CT1–CT3 fonds", "chants caisse CP 12", "6 vis/fond par dessous (2.2) : exception chant CP 12, avant-trou Ø2 oblig. + D3"),
 ("T-CT", "3,5×20", 12, "T1–T3 (façades)", "CT1–CT3 (avant plein)", "4 vis/façade depuis l'intérieur (prise 8,7 mm CP 15, 0 débouchage)"),
 ("Coul.", "3,5×10", 36, "3 paires coulisses", "J6 unique, CM3, CT1–CT3", "18 mur directement sur face continue J6 (0 éclisse) + CM3 (CP 12 sans déboucher) + 18 caisse"),
 ("PT-cad", "4×40", 8, "L7, Tv5, Tv6 (27 mm plats)", "PT, PTa (CP 18)", "par dessous depuis tasseaux 27mm plats (4 L7 + 2 Tv5 + 2 Tv6, prise 13mm) + D3"),
 ("PT-Tv4", "4×40", 4, "Tv4 (45 mm chant)", "PT, PTa (CP 18)", "par dessous avec lamage Ø10 prof. 20mm (prise 15mm, marge 3mm ; alt. 4×60) + D3"),
 ("Cuis.", "4×30", 6, "BTv, FAP2", "Tv4, AP2", "habillage cuisine : pose en 12.3, AVANT de glisser le frigo (12.4)"),
 ("JEv", "3,5×20", 4, "JEv (CP 5)", "AP1", "par la face externe (embase charnières PEv traversant dans AP1)"),
 ("AP-cuis-eq", "équerre L 25×20×2", 2, "AP1, AP3", "Tv4 (45 mm chant)", "1 équerre acier/pied sous Tv4 + pion Ø8/MS (AP2 comptée dans AP2-haut)"),
 ("AP-cuis-vis", "4×20", 12, "EQ AP1–AP3", "AP1–AP3 + Tv4", "4 vis/équerre (2 pied + 2 Tv4) : AP1 + AP2 + AP3"),
 ("AP4-haut", "4×40", 2, "AP4", "L7 (27 mm plat)", "2 vis par dessus/dessous sous L7 + mastic MS au sol (0 vis pare-vapeur X 0)"),
 ("Sol-parois-h", "3,5×25", 20, "Tp1a–Tp7b", "CM1–CM3, J12s, J14n, J5+J6, CL2", "horiz. décalées ≥12mm des vert. (C:1.4 p.2 ; avant-trou Ø2, prise 7mm) + D3"),
 ("Sol-parois-nu", "4×40", 12, "Tp1a–Tp3b, Tp4a/b, Tp7a/b (18×18)", "L1, L2 nues (27mm)", "vert. lisses nues (22mm prise ; Tp1–3,7 posés depuis le haut ouvert avant M1/M2)"),
 ("Sol-parois-ps", "4×50", 8, "Tp5a–Tp6b (18×18)", "PS (11,3) + L4/L5", "vert. penderie (embout long léger biais ; 29,3mm trav. → 20,7mm prise)"),
 ("EQ-L7-h", "4×25", 4, "équerre EQ-L7 (40×40×3 L 42)", "L7/Tv6 (aile horiz.)", "Opt. A validée (chute TQ1 0 €) : 4× 4×25 + avant-trou Ø2,5 bout L7 Y 197 (+19mm FRIGO)"),
 ("EQ-L7-v", "4×30", 2, "Ta26 + équerre EQ-L7", "CL2 (aile vert.)", "Opt. A validée : 2× 4×30 Z 815–855 (9mm prise CL2 11,3 ; L7/Tv6→CL2)"),
 ("PlEv-Ta", "3,5×20", 10, "Ta27, Ta28", "PlEv + AP3/JEv", "support plancher sous évier + colle D4/PU + 2 cales sol Z 0–37 (0 dépassement côté frigo)"),
 ("BFr-sol", "4×40", 4, "BFr1, BFr2 (butées frigo)", "plancher peuplier 24mm", "mode route opt. a : 2× Sapin 18×18×120 dans retrait socle 80–100mm (Y −330 à −210 & 120 à 240), démontables"),
 ("Evier-lang", "3,5×16", 4, "4 languettes évier (20×2mm)", "tranche PT 18mm", "inox 0,6mm, pose tranche verticale (avant-trou Ø2,0 ; paillasse à plat au silicone, 0 rainure U)"),
 ("V5-capot", "3,5×20", 4, "2 barres arr. capots U CP 12", "capots V5 sous S1", "V5 RÉGLÉ (0 € chutes CP 12) : verrouillage 65×30×11,3 à Z 1840 (accès vis S1 5×30 libre)"),
]

# Pièces obliques (vue de dessus) : bord bas = Π + off0 ; bord haut = constante y1 de la boîte ('const')
# ou Π + off1 ('pente'). Les autres vues utilisent la boîte englobante.
OBLIQUES = {
 "M8": ("const", 3), "E3": ("const", 3), "E4": ("const", 3), "E5": ("const", 3),
 "TQ1": ("pente", 3, 40), "PL1": ("pente", 0, 3), "PL2": ("pente", 0, 3),
}

# ---- Données complémentaires v14 (pour les plans et tableaux) -----------------------------------------
# Points de vis de fixation murale : (réf, Y, Z, cible, élément)
FPOINTS = [("F1", 417, 1033, "V1", "FM1")] + [(f"F{i+2}", y, 1033, "TR2", "FM1") for i, y in enumerate((500, 600, 700, 790))] + \
          [(f"F{i+6}", y, 997, "TR3", "FM2") for i, y in enumerate((60, 160, 260, 360))] + \
          [(f"F{i+10}", 860, z, "V3", "FM3") for i, z in enumerate((220, 445, 670, 890))] + \
          [("F14", 417, 1295, "V1", "Tm6"), ("F15", 417, 1318, "V1", "Tm6")]
# Vis de sol (vue de dessus) : (X, Y) ; 5×70 dans le plancher (+ mastic-colle MS ; laine de bois dessous confirmée)
SOLVIS = [(49.5, y) for y in (300, 420, 540, 660, 780)] + [(x, 333.8) for x in (580, 700, 900, 1100, 1180)] + \
         [(x, 816.2) for x in (900, 1100, 1180)] + [(x, 827.5) for x in (130, 260, 390)] + \
         [(x, 272.5) for x in (130, 255, 380)] + [(427.5, y) for y in (350, 470, 590, 710)]
# Vis verticales (4×40 nue / 4×50 PS) et horizontales décalées (3,5×25) des tasseaux Tp1a–Tp7b : (x, y, type)
SOL_TASSEAUX_VIS = [
    (1226.7, 320.3, "4×40"), (1226.7, 829.7, "4×40"), (1062, 320.3, "4×40"), (1062, 829.7, "4×40"),
    (862, 320.3, "4×40"), (862, 829.7, "4×40"), (1026.7, 320.3, "4×40"), (1026.7, 829.7, "4×40"),
    (512, 320.3, "4×40"), (550, 320.3, "4×40"), (725, 320.3, "4×40"), (765, 320.3, "4×40"),
    (426, 325, "4×50"), (426, 395, "4×50"), (426, 695, "4×50"), (426, 765, "4×50"),
    (105, 274, "4×50"), (175, 274, "4×50"), (305, 274, "4×50"), (375, 274, "4×50"),
]
# Coordonnées détaillées des vis par tasseau (décalage longitudinal ≥ 12 mm entre horiz. et vert. dans 18×18)
SOL_TASSEAUX_DETAIL = [
    ("Tp1a", "J14n / L1", "X", [(1226.7, 320.3, "4×40")], [(1212.7, 311.3, "3,5×25")], "C1 fermé (posé avant M1) ; 22mm prise L1"),
    ("Tp1b", "J12s / L2", "X", [(1226.7, 829.7, "4×40")], [(1212.7, 838.7, "3,5×25")], "C1 fermé (posé avant M1) ; 22mm prise L2"),
    ("Tp2a", "J14n / L1", "X", [(1062, 320.3, "4×40")], [(1076, 311.3, "3,5×25")], "C1 fermé (posé avant M1) ; 22mm prise L1"),
    ("Tp2b", "J12s / L2", "X", [(1062, 829.7, "4×40")], [(1076, 838.7, "3,5×25")], "C1 fermé (posé avant M1) ; 22mm prise L2"),
    ("Tp3a", "J14n / L1", "X", [(862, 320.3, "4×40")], [(876, 311.3, "3,5×25")], "C2 fermé (posé avant M2) ; 22mm prise L1"),
    ("Tp3b", "J12s / L2", "X", [(862, 829.7, "4×40")], [(876, 838.7, "3,5×25")], "C2 fermé (posé avant M2) ; 22mm prise L2"),
    ("Tp4a", "J14n / L1", "X", [(512, 320.3, "4×40"), (550, 320.3, "4×40")], [(492, 311.3, "3,5×25"), (531, 311.3, "3,5×25")], "5,7mm avant CT1 ; 5×70 L1 X 580 dégagée"),
    ("Tp4b", "J14n / L1", "X", [(725, 320.3, "4×40"), (765, 320.3, "4×40")], [(745, 311.3, "3,5×25"), (780, 311.3, "3,5×25")], "5,7mm avant CT1 ; embout long léger biais"),
    ("Tp5a", "J5+J6 / PS+L5", "Y", [(426, 325, "4×50"), (426, 395, "4×50")], [(435, 345, "3,5×25"), (435, 375, "3,5×25")], "penderie cachée ; 5×70 Y 350 sous PS"),
    ("Tp5b", "J5+J6 / PS+L5", "Y", [(426, 695, "4×50"), (426, 765, "4×50")], [(435, 715, "3,5×25"), (435, 745, "3,5×25")], "penderie cachée ; 5×70 Y 710 sous PS"),
    ("Tp6a", "CL2 / PS+L4", "X", [(105, 274, "4×50"), (175, 274, "4×50")], [(125, 265, "3,5×25"), (155, 265, "3,5×25")], "penderie cachée ; embout long léger biais"),
    ("Tp6b", "CL2 / PS+L4", "X", [(305, 274, "4×50"), (375, 274, "4×50")], [(325, 265, "3,5×25"), (355, 265, "3,5×25")], "penderie cachée ; embout long léger biais"),
    ("Tp7a", "J14n / L1", "X", [(1026.7, 320.3, "4×40")], [(1012.7, 311.3, "3,5×25")], "C2 fermé (posé avant M2) ; 22mm prise L1"),
    ("Tp7b", "J12s / L2", "X", [(1026.7, 829.7, "4×40")], [(1012.7, 838.7, "3,5×25")], "C2 fermé (posé avant M2) ; 22mm prise L2"),
]
TQ1_VIS_X = (100, 190, 280, 350)           # 4×20 par le dessous (cornière 40×40×3 → M8 bouleau 21, prise 17 mm)
TQ1_VIS_Y_OFF = (OBLIQUES["TQ1"][1] + OBLIQUES["TQ1"][2]) / 2  # axe cornière TQ1 : Π + 21,5 mm (18,5 mm de PL1/PL2)
PL_VIS_Z = (1965, 1990)                           # 4× 5×30 PL1/PL2 → S1 (31 mm = 6,2·d du bord bas 1934, ΔZ = 25 mm, 10 mm du haut 2000)
M5_VIS = [(13.5, y) for y in (600, 700, 790)]     # 4×40 dans FM1, à l'axe du tasseau (X, Y)
W_VIS = [(500, 280), (560, 280)]                  # 4×50 en biais W1/W2 (X, Y ≈)
# Caissons (h, l, p) : C1…C8
CAISSONS = [("C1", 225, 550, 200, "caisson fermé (joues uniques J14n/J12s)"), ("C2", 450, 550, 200, "caisson fermé (J14n/J12s ; trappe opt. M2)"),
            ("C3", 675, 550, 200, "tiroirs T1-T3, niche N4 (J14n nord, J12s retour CM3)"), ("C4", 900, 550, 200, "tiroirs T1-T3, niche N4 (J14n nord)"),
            ("C5", 1125, 287.5, 450, "penderie P (fond FPb/FPh)"), ("C6", 1350, 187.5, 450, "penderie P (J6 pleine, sans N5)"),
            ("C7", 1575, 187.5, 450, "étagères E3-E4 ; bas de la penderie"), ("C8", 1800, 187.5, 450, "étagères E3-E4, E5")]
# Niche N4 unique (N1–N3 supprimées) : (id, X, Z intérieur, bas, haut, gauche, droite, fond)
NICHES = [("N4", "450–638.7", "665.3–879", "E2", "dessous M4", "J6", "CM4", "J14n")]
# Ancrage unique de chaque astérisque de vigilance : code explicite Doc:Chapitre (v15)
ANCRES = {"V5": "A:1.1", "V8": "A:1.1", "V14": "A:1.1", "V24": "A:2.1", "V10": "C:1.1", "V12": "C:1.4", "V13": "C:1.4",
          "V3": "C:2.1", "V6": "C:2.1", "V9": "C:2.1", "V11": "C:2.1", "V21": "C:2.1", "V25": "A:3.1",
          "V1": "A:3.2", "V2": "A:3.2", "V4": "A:3.2", "V7": "A:3.2", "V16": "A:4.1", "V17": "A:4.1", "V18": "A:4.1",
          "V19": "A:4.1", "V20": "A:4.1", "V23": "A:4.1", "V26": "D:1.1", "V22": "C:3.1", "V15": "C:3.4"}
# Tiroirs (caisses) : enveloppes CT1-CT3 ; pièces de caisse (2 flancs, arrière en CP 12 [11,3], fond en CP marine 5)

def collisions():
    """(nb de boîtes, collisions hors paires admises) ; recouvrement strictement positif sur les 3 axes"""
    import itertools
    B = {k: p.box for k, p in PIECES.items()}; bad = []
    for a, b in itertools.combinations(B, 2):
        d = [min(B[a][2*i+1], B[b][2*i+1]) - max(B[a][2*i], B[b][2*i]) for i in range(3)]
        if all(x > 0 for x in d) and frozenset((a, b)) not in ADMIS: bad.append((a, b))
    return len(B), bad

def tiroirs():
    """15 pièces de caisses de tiroir (Option B P6 : 2 flancs, arrière, avant plein CP 12 [11,3], fond CP marine 5)"""
    out = []
    for i, ct in enumerate(("CT1", "CT2", "CT3"), 1):
        x0, x1, y0, y1, z0, z1 = PIECES[ct].box; h = z1 - z0
        out += [(f"T{i}-flanc a", "CP 12 (11,3)", "Flanc de caisse", (y1 - y0, h, 11.3)),
                (f"T{i}-flanc b", "CP 12 (11,3)", "Flanc de caisse", (y1 - y0, h, 11.3)),
                (f"T{i}-arrière", "CP 12 (11,3)", "Arrière de caisse", (x1 - x0 - 22.6, h, 11.3)),
                (f"T{i}-avant", "CP 12 (11,3)", "Avant plein de caisse (P6)", (x1 - x0 - 22.6, h - 5, 11.3)),
                (f"T{i}-fond", "CP marine 5", "Fond de caisse", (y1 - y0, x1 - x0, 5))]
    return out
