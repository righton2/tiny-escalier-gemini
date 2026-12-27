"""Modèle de pièces de l'escalier Tiny A850 — SOURCE UNIQUE DES COTES (v15).

Repère (mm) : X depuis le mur gauche vers l'est ; Y le long du mur, Y=0 au nez de mezzanine
AU MUR, Y>0 vers le salon (sud), mezzanine/évier à Y<0, paroi SDB à Y=-920 ; Z au-dessus du
plancher fini. Boîte = (x0, x1, y0, y1, z0, z1). Les pièces obliques (M8, E3-E5, TQ1, PL1-PL2)
sont données par leur boîte englobante ; Π : Y = 0,1348·X.
Une décision n'existe que si elle est dans ce fichier. Modifier ici, puis lancer tools/check.py.
"""
from collections import namedtuple
VERSION = 15                      # version majeure du modèle (jalon)
REVISION = 1                      # sous-version incrémentée à chaque modification (v15.1, v15.2, …)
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
    'M5': P('M', 'CP bouleau 21', 'Marche / plate-forme prolongée (ex E6)', (0,450,363,850,1104,1125), 'Pièce unique entaillée 15×199,5mm pour J6 (19:A)'),
    'M6': P('M', 'CP bouleau 21', 'Marche', (0,450,375,562.5,1329,1350), 'Marche du caisson de même numéro'),
    'M7': P('M', 'CP bouleau 21', 'Marche', (0,450,187.5,375,1554,1575), 'Marche du caisson de même numéro'),
    'M8': P('M', 'CP bouleau 21', 'Marche', (0,450,pi(450,3),187.5,1779,1800), 'Marche du caisson de même numéro'),
    'J3': P('J', 'CP peuplier 15', 'Joue', (450,840,300,315,27,654), 'Joue sous E2 et M3, côté Y 300'),
    'CM1': P('CM', 'CP marine 5', 'Contremarche / cloison', (1245,1250,300,850,0,204), 'CP marine 5mm (chutes en stock, 27/12)'),
    'CM2': P('CM', 'CP 10', 'Contremarche / cloison', (1040,1050,300,850,27,429), 'Passée en CP 10mm (27/12)'),
    'CM3': P('CM', 'CP 10', 'Contremarche / cloison', (840,850,300,850,27,654), 'CP 10mm (27/12) ; vis coulisses ≤ 10mm'),
    'CM4': P('CM', 'CP marine 5', 'Contremarche / cloison', (645,650,300,850,664,879), 'CP marine 5mm (chutes en stock, 27/12)'),
    'E1': P('E', 'CP 10', 'Étagère', (850,1040,300,850,230,240), 'Plancher de niche N3 (toit de N2), CP 10mm'),
    'E2': P('E', 'CP 10', 'Étagère', (450,650,300,850,654,664), 'Plancher de niche N4, CP 10mm'),
    'E7': P('E', 'CP 10', 'Plancher de niche', (1050,1238,300,850,27,37), 'Plancher N1, CP 10mm (renforcé 9→10)'),
    'E8': P('E', 'CP 10', 'Plancher de niche', (850,1040,300,850,27,37), 'Plancher N2, CP 10mm (renforcé 9→10)'),
    'CI1': P('CI', 'CP marine 5', 'Cloison intermédiaire de niche', (1050,1238,569,574,37,204), 'Une par niche — CP marine 5mm'),
    'CI2': P('CI', 'CP marine 5', 'Cloison intermédiaire de niche', (850,1040,569,574,37,230), 'Une par niche — CP marine 5mm'),
    'CI3': P('CI', 'CP marine 5', 'Cloison intermédiaire de niche', (850,1040,569,574,240,429), 'Une par niche — CP marine 5mm'),
    'CI4': P('CI', 'CP marine 5', 'Cloison intermédiaire de niche', (450,638,569,574,664,879), 'Une par niche — CP marine 5mm'),
    'T1': P('T', 'CP peuplier 15', 'Façade de tiroir', (452,838,835,850,30,245), ''),
    'T2': P('T', 'CP peuplier 15', 'Façade de tiroir', (452,838,835,850,248,463), ''),
    'T3': P('T', 'CP peuplier 15', 'Façade de tiroir', (452,838,835,850,466,651), ''),
    'J5': P('J', 'CP peuplier 15', 'Joue', (435,450,562.5,835,27,1104), 'Joue sous M5, côté nord'),
    'J6': P('J', 'CP peuplier 15', 'Joue unique en gradins C6-C8', (435,450,375,562.5,27,1329), 'Ex J6+J7+J9+J8 en une pièce (20/12) ; zone J6 : fenêtre Y 390–535,5 × Z 1140–1314'),
    'J7': P('J', 'CP peuplier 15', 'Zone de J6 (boîte de contrôle)', (435,450,250,375,27,1554), 'Zone basse de la joue unique J6 (jusqu\'au sol)'),
    'CL2': P('CL', 'CP peuplier 15', 'Cloison nord de C7', (0,435,250,265,27,1554), 'Au sol ; ajourée par 2 fenêtres 360mm (Z 1110–1314 et 1332–1524 ; pleine Z 27–1110) ; entaille FM2 ; étayée (D08)'),
    'CM7': P('CM', 'CP 10', 'Contremarche / cloison', (0,435,365,375,1125,1554), 'CP 10mm ; repose sur M5 prolongée (Z 1125)'),
    'CM6': P('CM', 'CP marine 5', 'Contremarche / cloison', (0,435,557.5,562.5,1125,1329), 'Pièce unique CP marine 5mm (CM6b supprimée), repose sur M5 à Z 1125'),
    'FN4': P('FN', 'CP marine 5', 'Fond de N4 (côté cuisine)', (450,638,300,305,664,861), 'CP marine 5mm collé D3 sur 4 bords (E2, J7, CM4, Ta14) ; ferme N4 côté frigo'),
    'FN5': P('FN', 'CP marine 5', 'Fond de N5', (22,27,375,550.5,1125,1284), 'CP marine 5mm collé D3, sans vis ; repose sur M5 à Z 1125'),
    'PP': P('PP', 'CP peuplier 15', 'Porte de penderie', (30,448,835,850,30,1101), 'Jeu 3mm côté FM3 pour paumelles de surface (18:A)'),
    'PS': P('PS', 'CP 10', 'Plancher de penderie', (0,435,265,805,27,37), 'Échancrure pour FM3 (PS + PSb), CP 10mm'),
    'J8': P('J', 'CP peuplier 15', 'Zone de J6 (boîte de contrôle)', (435,450,63,187.5,900,1779), 'Zone haute de la joue unique J6 (sur le plan, sous M8)'),
    'J9': P('J', 'CP peuplier 15', 'Zone de J6 (boîte de contrôle)', (435,450,187.5,250,900,1554), 'Zone intermédiaire de la joue unique J6 (sur le plan)'),
    'J10b': P('J', 'CP marine 5', 'Joue murale basse (sous FM2)', (0,5,6,250,900,975), 'CP marine 5mm calée entre PT (Z 900) et FM2 (Z 975), contre CL2 (Y 250)'),
    'J10': P('J', 'CP marine 5', 'Joue murale C7–C8 (au-dessus FM2)', (0,5,6,250,1045,1554), 'CP marine 5mm ; taquets Ta17/Ta18/Ta6 collés D3 + vissés par l\'arrière avant pose ; pièce unique avec J10h'),
    'J10h': P('J', 'CP marine 5', 'Joue murale haute (sous M8)', (0,5,6,187.5,1554,1779), 'CP marine 5mm, prolongement en gradin de J10 jusqu\'à M8 (Z 1779) ; 25mm libres avant TQ1'),
    'E3': P('E', 'CP 10', 'Étagère', (5,435,pi(435,3),363,1110,1120), 'CP 10mm, 430mm (Π+3), entre J10 et J6, encoches CL2 40×15 et 30×15'),
    'E4': P('E', 'CP 10', 'Étagère', (5,435,pi(435,3),365,1332,1342), 'CP 10mm, 430mm (Π+3), entre J10 et J6, languette 360mm X 45–405 sur Y 250–365'),
    'E5': P('E', 'CP 10', 'Étagère', (5,435,pi(435,3),187.5,1554,1564), 'CP 10mm, 430mm (Π+3), entre J10 et J6'),
    'CM8': P('CM', 'CP marine 5', 'Contremarche / cloison', (5,435,182.5,187.5,1564,1779), 'CP marine 5mm, 430mm entre J10h et J6'),
    'L1': P('L', 'Sapin 27×45', 'Lisse de sol', (450,1238,300,345,0,27), 'Vis 5×70 dans le plancher'),
    'L2': P('L', 'Sapin 27×45', 'Lisse de sol', (836,1238,805,850,0,27), 'Un seul tronçon sous CM3 à CM1, rien sous T1 (D03 option C) ; vis 5×70 dans le plancher'),
    'L3': P('L', 'Sapin 27×45', 'Lisse de sol', (72,450,805,850,0,27), 'Vis 5×70 dans le plancher'),
    'L4': P('L', 'Sapin 27×45', 'Lisse de sol', (72,435,250,295,0,27), 'Vis 5×70 dans le plancher'),
    'L5': P('L', 'Sapin 27×45', 'Lisse de sol', (405,450,295,805,0,27), 'Vis 5×70 dans le plancher'),
    'LM': P('LM', 'Sapin 27×45', 'Lisse murale de sol', (27,72,250,850,0,27), "S'arrête à Y 250 (frigo)"),
    'Tv1': P('Tv', 'Sapin 27×30', 'Traverse de tiroir', (450,840,808,835,624,654), 'Option A (jeu 3 sur T3)'),
    'Tv2': P('Tv', 'Sapin 27×30', 'Traverse de tiroir', (638,665,315,808,624,654), 'Option A (jeu 3 sur T3)'),
    'Tv3': P('Tv', 'Sapin 27×45', 'Traverse haute de penderie', (27,435,808,835,1059,1104), 'Entre FM3 et J5 (L 408mm) sous M5 ; collée D3'),
    'Tm6': P('Tm', 'Sapin 27×45', 'Tasseau mural', (0,27,375,550.5,1284,1329), 'Seul tasseau mural (vis F14-F15 dans V1)'),
    'Ta1': P('Ta', 'Sapin 15×18', 'Taquet', (5,435,235,250,1092,1110), 'Porte E3, côté CL2 (entre J10 et J6)'),
    'Ta2': P('Ta', 'Sapin 18×18', 'Taquet', (417,435,62,235,1092,1110), 'Porte E3, côté J8/J9'),
    'Ta3': P('Ta', 'Sapin 15×18', 'Taquet', (5,435,235,250,1314,1332), 'Porte E4, côté CL2 (entre J10 et J6)'),
    'Ta4': P('Ta', 'Sapin 18×18', 'Taquet', (417,435,62,235,1314,1332), 'Porte E4, côté J8/J9'),
    'Ta5': P('Ta', 'Sapin 18×18', 'Taquet', (417,435,62,187.5,1536,1554), 'Porte E5, côté J8'),
    'Ta6': P('Ta', 'Sapin 18×18', 'Taquet', (5,23,8,187.5,1536,1554), 'Porte E5, côté J10 (collé D3 + vissé arrière)'),
    'Ta7': P('Ta', 'Sapin 18×18', 'Taquet', (450,468,315,808,636,654), 'Porte E2'),
    'Ta8a': P('Ta', 'Sapin 18×18', 'Taquet', (450,468,318,569,861,879), 'Porte M4'),
    'Ta8b': P('Ta', 'Sapin 18×18', 'Taquet', (450,468,581,835,861,879), 'Porte M4'),
    'Ta9a': P('Ta', 'Sapin 18×18', 'Taquet', (1050,1068,300,569,186,204), 'Porte M1'),
    'Ta9b': P('Ta', 'Sapin 18×18', 'Taquet', (1050,1068,581,835,186,204), 'Porte M1'),
    'Ta10a': P('Ta', 'Sapin 18×18', 'Taquet', (850,868,300,569,411,429), 'Porte M2'),
    'Ta10b': P('Ta', 'Sapin 18×18', 'Taquet', (850,868,581,835,411,429), 'Porte M2'),
    'Ta11': P('Ta', 'Sapin 18×18', 'Taquet', (27,435,375,393,1311,1329), 'Porte M6'),
    'Ta12': P('Ta', 'Sapin 18×18', 'Taquet', (417,435,363,562.5,1086,1104), 'Porte M5 prolongée, côté J6'),
    'Ta13': P('Ta', 'Sapin 18×18', 'Taquet', (27,45,400,562.5,1086,1104), 'Porte M5 prolongée, côté FM1'),
    'Ta14': P('Ta', 'Sapin 18×18', 'Taquet', (450,638,300,318,861,879), 'Cadrage de N4 ; Tv4 bute dessus (positionnement), l\'appui est AP2'),
    'Ta15': P('Ta', 'Sapin 18×18', 'Taquet', (5,435,345,363,1092,1110), 'Appui arrière E3 (430mm, contre M5 à Y 363)'),
    'Ta16': P('Ta', 'Sapin 18×18', 'Taquet', (45,405,347,365,1314,1332), 'Appui arrière E4 sur CM7 (entre montants CL2)'),
    'Ta17': P('Ta', 'Sapin 18×18', 'Taquet', (5,23,8,235,1092,1110), 'Porte E3, côté J10 (collé D3 + vissé arrière)'),
    'Ta18': P('Ta', 'Sapin 18×18', 'Taquet', (5,23,8,235,1314,1332), 'Porte E4, côté J10 (collé D3 + vissé arrière)'),
    'FM1': P('FM', 'Sapin 27', 'Tasseau de fixation murale', (0,27,400,800,1020,1104), "Vissé dans l'ossature (F1-F5)"),
    'FM2': P('FM', 'Sapin 27', 'Tasseau de fixation murale', (0,27,0,400,975,1045), "Vissé dans l'ossature (F6-F9)"),
    'FM3': P('FM', 'Sapin 27', 'Tasseau de fixation murale', (0,27,805,850,0,1104), "4 équerres d'angle L 25×20×2 (chant sud FM3 / plat V3, Z 220/445/670/890) ; monte sous M5"),
    'TQ1': P('TQ', 'Acier cornière 40×40×3', 'Cornière sous M8 (soudée PL1/PL2)', (30,420,pi(30,3),pi(420,40),1739,1779), '5:A / 16:C : soudée à PL1/PL2 ; 4 vis 4×25 dans M8'),
    'FRIGO': P('ENV', '—', 'Frigo Beldeko 595×545×818', (55,600,-345,250,0,818), 'Environnement (notice reçue 16/12)'),
    'CT1': P('ENV', '—', 'Enveloppe de caisse de tiroir', (463.5,824.5,335,835,40,215), 'Jeu 13,5mm/côté (coulisse 45kg ép. 12,7mm, 17:A)'),
    'CT2': P('ENV', '—', 'Enveloppe de caisse de tiroir', (463.5,824.5,335,835,258,433), 'Jeu 13,5mm/côté (coulisse 45kg ép. 12,7mm, 17:A)'),
    'CT3': P('ENV', '—', 'Enveloppe de caisse de tiroir', (463.5,824.5,335,835,476,621), 'Jeu 13,5mm/côté (coulisse 45kg ép. 12,7mm, 17:A)'),
    'PSb': P('PS', 'CP 10', 'Plancher de penderie', (27,435,805,835,27,37), 'Échancrure pour FM3 (PS + PSb), CP 10mm'),
    'PL1': P('PL', 'Acier 40×3', 'Platine droite (soudée TQ1)', (35,75,pi(35),pi(75,3),1740,1990), 'Alignée dans TQ1 (0 débord X) ; soudée en bas (16:C)'),
    'PL2': P('PL', 'Acier 40×3', 'Platine droite (soudée TQ1)', (375,415,pi(375),pi(415,3),1740,1990), 'Alignée dans TQ1 (0 débord X) ; soudée en bas (16:C)'),
    'PT': P('PT', 'CP Twin Okoumé CTBX 18', 'Plan de travail', (0,600,-920,250,882,900), 'Une pièce en L avec PTa'),
    'PTa': P('PT', 'CP Twin Okoumé CTBX 18', 'Avancée du plan', (450,600,250,300,882,900), 'Contre le chant de M4 (W1/W2)'),
    'L7': P('LL', 'Sapin 45×27 plat', 'Lisse arrière du plan', (0,45,-950,223,855,882), 'Vis dans MC1 et MC2 ; encoche dans la cloison SDB'),
    'Tv4': P('Tv', 'Sapin 27×45 sur chant', 'Rail avant du plan', (558,585,-920,300,837,882), 'Reculé 15mm (façade affleurante X 600) ; appui AP2 ; bute sur Ta14'),
    'Tv5': P('Tv', 'Sapin 27×45 plat', 'Reprise sous J8/J9', (435,462,63,223,855,882), '3:A : sous J8/J9, en butée sur Tv6, jeu 37mm frigo'),
    'AP1': P('Tv', 'Sapin 27×45', 'Pied avant côté évier/frigo', (540,585,-377,-350,0,837), 'Reculé 15mm (façade affleurante X 600) ; niche frigo 600mm'),
    'AP2': P('Tv', 'Sapin 27×45', 'Pied sous Tv4', (540,585,263,290,0,837), 'Reculé 15mm sous Tv4 (masqué par FAP2)'),
    'AP3': P('Tv', 'Sapin 27×45', 'Pied avant côté cloison SDB', (540,585,-920,-893,0,837), 'Reculé 15mm (façade affleurante X 600)'),
    'AP4': P('Tv', 'Sapin 27×45', 'Pied arrière sous L7', (0,27,-920,-875,0,855), '3:A : calé contre pare-vapeur sans le percer'),
    'Tv6': P('Tv', 'Sapin ≈ 27×27', 'Appui du plan sur CL2', (0,435,223,250,855,882), 'Collé et vissé sur CL2'),
    'PEv': P('PP', 'CP peuplier 15', 'Porte meuble sous évier', (585,600,-918,-354,70,880), 'Affleurante X 600 ; charnières Ø35 côté frigo (Y −354, jeu 4mm)'),
    'BTv': P('PP', 'CP peuplier 15', 'Bandeau avant (cache Tv4)', (585,600,-350,250,837,882), 'Affleurant X 600 ; masque Tv4 au-dessus du frigo (jeu 19mm intact)'),
    'FAP2': P('PP', 'CP peuplier 15', 'Fileur vertical (cache AP2)', (585,600,250,300,0,882), 'Affleurant X 600 ; ferme l\'interstice 50mm escalier/frigo'),
    'JEv': P('FN', 'CP marine 5', 'Joue séparation frigo/évier', (55,585,-382,-377,0,837), 'CP marine 5mm contre AP1 ; embases charnières traversant dans AP1'),
    'FTk': P('FN', 'CP marine 5', 'Fond technique démontable (15 cm)', (145,150,-893,-382,0,650), 'CP marine 5mm à X 150 sous bac évier ; accès plomberie KC7'),
    'PlEv': P('PS', 'CP 10', 'Plancher bas surélevé évier', (150,585,-893,-382,55,65), 'Surélevé Z 55–65 (435 × 511mm, CP 10mm) pour poubelle coulissante'),
    'Plth': P('FN', 'CP marine 5', 'Plinthe basse sous évier', (585,590,-918,-354,0,70), 'CP marine 5mm en retrait 10mm sous PEv (ventilation frigo libre)'),
}

# Paires en contact ou faux positifs admis au contrôle de collision
ADMIS = {frozenset(p) for p in (("CL2", "FM2"), ("E3", "CL2"), ("E4", "CL2"), ("M5", "J6"), ("M5", "J7"), ("TQ1", "PL1"), ("TQ1", "PL2"))}
# Pièces sans effet dans la zone du plan (convention de comptage : 102 avec, 100 sans après ajout meuble évier affleurant)
PLATINES = ("PL1", "PL2")
ENVIRONNEMENT = ("FRIGO", "CT1", "CT2", "CT3")        # frigo + enveloppes de caisses de tiroirs
PLAN_DE_TRAVAIL = ("PT", "PTa", "L7", "Tv4", "Tv5", "Tv6", "AP1", "AP2", "AP3", "AP4", "PEv", "BTv", "FAP2", "JEv", "FTk", "PlEv", "Plth")
# Tringle de penderie (accessoire hors boîtes de découpe bois) : abaissée à Z 1015 (58,5mm libres sous Ta12/Ta13 avec M5 prolongée)
TRINGLE = dict(diam=25, x=(27, 435), y=620, z=1015, support="2 brides latérales / supports suspendus sous M5")
# Meuble cuisine affleurant (27/12) : porte PEv + poubelle coulissante modélisés ; ouverts : charnières Ø35, crédence KC6

# Évier (D15 reliquat + D19, relevé de Henri 19-20/12, VALIDÉ 20/12) : hors PIECES (le plan PT reste une boîte ; découpe et rainure = données)
# Évier 757 × 450 posé sur le plan ; bac 437 côté cloison SDB, égouttoir (paillasse) 320 côté frigo ; profondeur du bac 250, paillasse sans profondeur.
# Jeu de 40 contre la cloison SDB (= jeu avant de 40 au chant du plan, X 560 → 600). Appui du rebord : 12 mm tout autour (découpe = contour − 12 par côté).
# Découpe traversante sous le bac seulement ; sous la paillasse : rainure en U (languette), fermée sur 3 côtés, bord extérieur = ligne de découpe.
EVIER = dict(
    contour=(110, 560, -880, -123),            # X, Y du rebord (757 en Y × 450 en X)
    appui=12,                                  # bande d'appui du rebord sur le plan
    bac_y=(-880, -443), egouttoir_y=(-443, -123),   # bac 437 / égouttoir 320
    decoupe=(122, 548, -868, -455),            # traverse le plan : 426 en X × 413 en Y
    bac_profondeur=250, bac_z=(650, 882),      # dessous du bac ≈ Z 650 (rebord et paroi négligés) ; 232 sous le dessous du plan
    rainure=dict(x=(122, 548), y=(-455, -135), forme="U fermé sur 3 côtés",
                 largeur="épaisseur de la languette + 1,5 (à relever)", profondeur="hauteur de la languette + 1 (à relever)"),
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
 "V1":  ("Montant", 400, 435, 15, 2775, "35 en Y × 80 en X", "F1, F14-F15"),
 "V2":  ("Montant haut", 750, 830, 2145, 2775, "80 en Y", ""),
 "V3":  ("Montant, jambage nord de Fen-S", 838, 873, 15, 2145, "35 en Y × 80 en X", "F10-F13"),
 "TR1": ("Traverse haute", 435, 838, 2110, 2145, "35 en Z", ""),
 "TR2": ("Traverse", 435, 838, 1015, 1051, "36 en Z × 80 en X", "F2-F5"),
 "TR3": ("Traverse", -160, 400, 977, 1015, "38 en Z × 80 en X", "F6-F9"),
 "TR4": ("Traverse basse de Fen-S", 873, 1428, 1187, 1222, "35 en Z", "se prolonge côté salon"),
 "TR5": ("Traverse haute de Fen-S", 873, 1428, 1695, 1730, "35 en Z", "se prolonge côté salon"),
 "R1":  ("Traverse de mezzanine", -160, 400, 1980, 2060, "80 en Z", "porte la mezzanine"),
 "MC1": ("Montant côté cuisine", -195, -160, 15, 2775, "35 en Y × 80 en X", "vis de L7"),
 "MC2": ("Montant de rive côté SDB", -950, -915, 15, 2775, "35 en Y × 80 en X", "vis de L7 ; jambage droit de Fen-C ; 30 dans la cloison"),
 "TR6": ("Traverse basse de Fen-C", -915, -195, 1187, 1222, "35 en Z", ""),
 "TR7": ("Traverse haute de Fen-C", -915, -195, 1736, 1771, "35 en Z", ""),
 "TR8": ("Traverse haute côté cuisine", -915, -195, 2145, 2180, "35 en Z", ""),
}
FENETRES = {"Fen-C": (-915, -195, 1222, 1736), "Fen-S": (873, 1428, 1222, 1695)}   # (y0, y1, z0, z1), plan du mur X<0 ; Fen-S calée au nu de V3 (873)
FENETRES_OUVRANT_EP = {"Fen-C": 40}   # épaisseur menuiserie confirmée par Henri (testée IRL : passe bien)
PLAFOND_Z = 2775

# Fixations : (réf, type de vis, quantité, élément, fixé sur, note)
FIXATIONS = [
 ("F1", "5×80", 1, "FM1", "V1", "Y 417, Z 1037"),
 ("F2-F5", "5×80", 4, "FM1", "TR2", "Y 500, 600, 700, 790 ; Z 1037"),
 ("F6-F9", "5×80", 4, "FM2", "TR3", "Y 60, 160, 260, 360 ; Z 997"),
 ("F10-F13", "équerre L 25×20×2", 4, "FM3", "V3 (plat)", "Z 220, 445, 670, 890 : aile 25 sur chant sud FM3 + aile 20 sur plat V3 (Y 850–870, 4 vis 4×30/équerre)"),
 ("F14-F15", "5×80", 2, "Tm6", "V1", "Y 417 ; Z 1295, 1318 ; + colle D3"),
 ("L7", "5×80", 4, "L7", "MC1, MC2", "2 par montant, positions à définir (V21)"),
 ("M5-FM1", "4×40", 3, "M5", "FM1", "Y 600, 700, 790 ; + colle D3"),
 ("TQ1-M8", "4×25", 4, "TQ1 (cornière)", "M8", "5:A : X 100, 190, 280, 350 ; par dessous dans bouleau 21"),
 ("PL-haut", "4×30", 4, "PL1, PL2", "S1", "Z 1955 et 1980 ; 2 par platine"),
 ("PL-bas", "soudure", 2, "PL1, PL2", "TQ1 (cornière)", "16:C : cordons soudés sur cornière 40×40×3"),
 ("AP2-haut", "4×40", 2, "AP2", "Tv4", "3:A : liaison haute sous Tv4 (équerre ou vis biais)"),
 ("W1-W2", "4×50", 2, "PTa", "M4", "en biais ≈ 17°, X 500 et 560, Y ≈ 280 ; + colle PU (V3)"),
 ("Tv2-Tv1", "4×50", 1, "Tv2", "Tv1", "about collé et vissé (≥ 1)"),
 ("LM", "5×70", 5, "LM", "plancher", "Y 300, 420, 540, 660, 780 ; + mastic-colle MS (4:C)"),
 ("L1", "5×70", 5, "L1", "plancher", "X 500, 700, 900, 1100, 1200 (reculé 38mm du bout) ; + MS"),
 ("L2", "5×70", 3, "L2", "plancher", "X 900, 1100, 1200 (reculé 38mm du bout) ; + MS"),
 ("L3", "5×70", 3, "L3", "plancher", "X 130, 260, 390 ; + mastic-colle MS (4:C)"),
 ("L4", "5×70", 3, "L4", "plancher", "X 130, 255, 380 ; + mastic-colle MS (4:C)"),
 ("L5", "5×70", 4, "L5", "plancher", "Y 350, 470, 590, 710 ; + mastic-colle MS (4:C)"),
 ("PP", "paumelle de surface", 3, "PP", "FM3", "Z 180, 565, 950 (jeu 3mm côté FM3, 18:A)"),
]

# Pièces obliques (vue de dessus) : bord bas = Π + off0 ; bord haut = constante y1 de la boîte ('const')
# ou Π + off1 ('pente'). Les autres vues utilisent la boîte englobante.
OBLIQUES = {
 "M8": ("const", 3), "E3": ("const", 3), "E4": ("const", 3), "E5": ("const", 3),
 "TQ1": ("pente", 3, 40), "PL1": ("pente", 0, 3), "PL2": ("pente", 0, 3),
}

# ---- Données complémentaires v14 (pour les plans et tableaux) -----------------------------------------
# Points de vis de fixation murale : (réf, Y, Z, cible, élément)
FPOINTS = [("F1", 417, 1037, "V1", "FM1")] + [(f"F{i+2}", y, 1037, "TR2", "FM1") for i, y in enumerate((500, 600, 700, 790))] + \
          [(f"F{i+6}", y, 997, "TR3", "FM2") for i, y in enumerate((60, 160, 260, 360))] + \
          [(f"F{i+10}", 860, z, "V3", "FM3") for i, z in enumerate((220, 445, 670, 890))] + \
          [("F14", 417, 1295, "V1", "Tm6"), ("F15", 417, 1318, "V1", "Tm6")]
# Vis de sol (vue de dessus) : (X, Y) ; 5×70 dans le plancher (+ mastic-colle MS, 4:C)
SOLVIS = [(49.5, y) for y in (300, 420, 540, 660, 780)] + [(x, 322.5) for x in (500, 700, 900, 1100, 1200)] + \
         [(x, 827.5) for x in (900, 1100, 1200)] + [(x, 827.5) for x in (130, 260, 390)] + \
         [(x, 272.5) for x in (130, 255, 380)] + [(427.5, y) for y in (350, 470, 590, 710)]
TQ1_VIS_X = (100, 190, 280, 350)           # 4×25 par le dessous (cornière 40×40×3 → M8 bouleau 21)
M5_VIS = [(13.5, y) for y in (600, 700, 790)]     # 4×40 dans FM1, à l'axe du tasseau (X, Y)
W_VIS = [(500, 280), (560, 280)]                  # 4×50 en biais W1/W2 (X, Y ≈)
# Caissons (h, l, p) : C1…C8
CAISSONS = [("C1", 225, 550, 200, "niche N1"), ("C2", 450, 550, 200, "niches N2 (bas), N3 (haut)"),
            ("C3", 675, 550, 200, "tiroirs T1-T3, niche N4"), ("C4", 900, 550, 200, "tiroirs T1-T3, niche N4"),
            ("C5", 1125, 287.5, 450, "penderie P"), ("C6", 1350, 187.5, 450, "penderie P, niche N5"),
            ("C7", 1575, 187.5, 450, "étagères E3-E4 ; bas de la penderie"), ("C8", 1800, 187.5, 450, "étagères E3-E4, E5")]
# Niches N1–N4 : (X, Z intérieur, bas, haut, gauche, droite, CI)
NICHES = [("N1", "1050–1238", "36–204", "E7", "dessous M1", "CM2", "CM1", "CI1"),
          ("N2", "850–1038", "36–228", "E8", "E1", "CM3", "CM2", "CI2"),
          ("N3", "850–1038", "240–429", "E1", "dessous M2", "CM3", "CM2", "CI3"),
          ("N4", "450–638", "666–879", "E2", "dessous M4", "J5-J6", "CM4", "CI4")]
# Ancrage unique de chaque astérisque de vigilance : code explicite Doc:Chapitre (v15)
ANCRES = {"V5": "A:1.1", "V8": "A:1.1", "V14": "A:1.1", "V24": "A:2.1", "V10": "C:1.1", "V12": "C:1.4", "V13": "C:1.4",
          "V3": "C:2.1", "V6": "C:2.1", "V9": "C:2.1", "V11": "C:2.1", "V21": "C:2.1", "V25": "A:3.1",
          "V1": "A:3.2", "V2": "A:3.2", "V4": "A:3.2", "V7": "A:3.2", "V16": "A:4.1", "V17": "A:4.1", "V18": "A:4.1",
          "V19": "A:4.1", "V20": "A:4.1", "V23": "A:4.1", "V26": "D:1.1", "V22": "C:3.1", "V15": "C:3.4"}
# Tiroirs (caisses) : enveloppes CT1-CT3 ; pièces de caisse (2 flancs, arrière en CP 10, fond en CP marine 5)

def collisions():
    """(nb de boîtes, collisions hors paires admises) ; recouvrement strictement positif sur les 3 axes"""
    import itertools
    B = {k: p.box for k, p in PIECES.items()}; bad = []
    for a, b in itertools.combinations(B, 2):
        d = [min(B[a][2*i+1], B[b][2*i+1]) - max(B[a][2*i], B[b][2*i]) for i in range(3)]
        if all(x > 0 for x in d) and frozenset((a, b)) not in ADMIS: bad.append((a, b))
    return len(B), bad

def tiroirs():
    """12 pièces de caisses de tiroir (déduites des enveloppes CT1-CT3 : flancs/arrière CP 10, fonds CP marine 5)"""
    out = []
    for i, ct in enumerate(("CT1", "CT2", "CT3"), 1):
        x0, x1, y0, y1, z0, z1 = PIECES[ct].box; h = z1 - z0
        out += [(f"T{i}-flanc a", "CP 10", "Flanc de caisse", (y1 - y0, h, 10)), (f"T{i}-flanc b", "CP 10", "Flanc de caisse", (y1 - y0, h, 10)),
                (f"T{i}-arrière", "CP 10", "Arrière de caisse", (x1 - x0 - 20, h, 10)), (f"T{i}-fond", "CP marine 5", "Fond de caisse", (y1 - y0, x1 - x0, 5))]
    return out
