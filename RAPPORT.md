# Champignons × champion katz27 + grammaire de tension — Rapport de campagne

**7 décembre 2026. Protocole gelé avant lancement** (`PROTOCOLE.md`, go de
Zackary 11h32 EST : « Les deux, champion d'abord »). Provenance complète :
`PROVENANCE.md`. Analyse : `analyse_resultats.py` → `analyse_resultats.json`.
Campagne descriptive : aucun claim FWER, verdicts discrets seulement, aucun
score composite. Lignes = échantillons hypothétiques, mots humains du guide
de 1981, aucune mesure instrumentale.

## Verdict

1. **Les champignons se situent au milieu de la mesure du 6 décembre, pas
   avec les strates cliniques faibles.** Retirer un seul flux du contexte
   change le verdict moteur 1 dans **10,2 %** des ablations (1 080/10 626) —
   exactement le taux global des 12 systèmes du 6 décembre (10,1 %), au-dessus
   de WDBC malin (9,8 %) et des strates cliniques restantes (4,8–11,0 %),
   sous WDBC bénin (12,5 %), NCI-60 (12,2 %) et loin sous la physique
   (Ising classique 17,6 %, quantique 15,2 %). Côté champion : **10,4 %**
   (48/462), au-dessus du global champion du 6 décembre (8,0 %).
2. **Les flux peu communs dérivés comptent à l'ajout, ici aussi — et plus
   que dans les strates cliniques.** Ajouter les trois ensemble change
   **16,2 %** des verdicts moteur 1 (82/506) ; un par un : nb_modalites_rares
   12,3 %, entropie_rang 11,7 %, rarete_moyenne 11,1 % (tous ajouts confondus
   12,8 %, 259/2 024). Le 6 décembre, l'ajout changeait 45 % (quantique),
   33 % (classique), 23 % (WDBC malin), 15 % (NCI-60), 2–10 % (strates
   cliniques). Les champignons, mots humains catégoriels, répondent à
   l'ajout comme un système intermédiaire, pas comme une strate faible.
   Champion : ajout 14,8 % (13/88), entropie_rang seule 22,7 % (5/22).
3. **Le champion ne dit presque rien en FULL, et ce qu'il dit est fragile.**
   Sur 22 cibles (contrôle class) : 19 LINEAR_OR_STOCHASTIC_NULL, 1
   NONLINEAR_STRUCTURE (stalk-color-below-ring, p MaxT 0,088 dans les deux
   variantes), 1 DIM_ANOMALY_VS_SURROGATE (cap-shape, p 0,647), 1
   INSUFFICIENT_VALID_SURROGATES (veil-type, constante : 357/357 même
   modalité, aucun substitut valide, p manquant sur ses 26 signatures).
   **Aucune cible FULL significative à α = 0,03**, ni en katz27 ni en
   agents28. Et les deux verdicts non-nuls basculent au nul sous 14 des 21
   ablations chacun : ce sont des verdicts de contexte, pas des propriétés
   stables des cibles.
4. **Katz ne pilote presque jamais ici, et l'exclusion ne change aucun
   significatif.** Katz pilote le MaxT agents28 dans 13/572 signatures
   (**2,3 %**, 2,4 % des 546 valides), contre 11,7 % le 6 décembre.
   Significatifs à α = 0,03 : **18 en agents28, 18 en katz27, 0 perdu,
   0 gagné** (sur 546 signatures valides ; les 26 veil-type sans p sont
   exclues et nommées). p moyen 0,540 (agents28) contre 0,537 (katz27).
   Cohérent avec la calibration : exclure Katz n'inflate rien ; ici il n'y
   avait presque rien à retirer.
5. **Les deux moteurs concordent moins qu'en décembre, et les désaccords
   vont dans les deux sens.** Accord structure/nul par cible (contrôle
   class, FULL) : **14/21 déterminables (66,7 %)**, 7 désaccords,
   1 indéterminée (veil-type) — contre 86,9 % le 6 décembre. Cinq cibles
   SATURATED côté moteur 1 sont nulles côté champion (gill-size, habitat,
   ring-type, stalk-root, veil-color) ; les deux cibles non-nulles côté
   champion sont NULL_CONTRADICTED côté moteur 1. Pas d'inversion
   systématique comme le quantique : un croisement, chaque loupe voit ce
   que l'autre ne voit pas, sur des données catégorielles encodées.
6. **Les paires confirment des interactions, surtout de l'annulation.**
   Paires top-5 pivots (sélection nommée, taux gonflé par la sélection) :
   changement 22,7 % (50/220), contre 15,2 % en paires non sélectionnées le
   6 décembre — non comparable directement. Interactions lues contre les
   retraits simples sous contrôle class : invariant 122/220 (55,5 %),
   flip partagé 43 (19,5 %), **annulation 48 (21,8 %)** — la paire restaure
   le verdict FULL alors qu'un retrait seul le changeait — synergie pure
   7 (3,2 %).

## Exécution et comptes (vérifiés sur disque)

Campagne lancée 7 déc. 2026 11h34 EST, terminée 18h52 EST
(`[2026-12-07T23:52:37] CAMPAGNE TERMINÉE` dans `campaign.log`), lanceur
reprenable `run_campaign.sh` sous l'unité systemd `mush-tension-campaign`,
checkpoints par contrôle×cible (moteur 1) et par cible (champion) : les
redémarrages en cours de campagne ont été absorbés, aucun run partiel
compté. Comptes exacts : moteur 1 **13 156** signatures (506 FULL +
10 626 ablations + 2 024 ajouts), paires **220**, champion **572**
(22 FULL + 462 ablations + 88 ajouts). Total **13 948** évaluations.
Checkpoints : 23 contrôles moteur 1 (462 fichiers contrôle×cible),
22 cibles champion. Données : n = 357 stratifié par class (185/172),
graine 42, SHA-256 `7da275e7…c25823` (chaîne complète dans
`PROVENANCE.md`). Hachages des résultats : moteur 1 `51863e98…`,
paires `46c512ad…`, champion `3b39bf32…` (complets dans
`analyse_resultats.json`).

## Moteur 1 — détail

Verdicts FULL (506 rotations contrôle×cible) : NULL_CONTRADICTED 424
(83,8 %), SATURATED 64 (12,6 %), DIVERGENT 13 (2,6 %), TENSION_SPLIT 5
(1,0 %), CRITICAL 0 en FULL (8 sur l'ensemble des 13 156). Même profil
qu'en décembre (nul 84,7 %, saturé 12,1 %) : le contexte explique
linéairement l'essentiel, le reste est le plus souvent compatible avec le
nul par blocs. Sous contrôle class seul : 17 NULL_CONTRADICTED,
5 SATURATED (gill-size, habitat, ring-type, stalk-root, veil-color).

Ablation ordre 1 par contrôle (chaque loupe nommée) : stalk-root 17,1 %,
odor 16,2 %, population 14,3 %, ring-type 13,6 %, cap-color 13,4 %,
gill-size 13,2 %, class 12,8 %, bruises 12,3 %, habitat 12,1 %,
stalk-surface-below-ring 11,5 %, gill-color 11,3 %, ring-number 10,8 %,
cap-shape 10,6 %, gill-spacing 9,3 %, cap-surface 9,1 %, veil-color
8,2 %, gill-attachment 7,8 %, stalk-color-below-ring 6,9 %,
spore-print-color 6,5 %, stalk-surface-above-ring et
stalk-color-above-ring 4,5 %, stalk-shape 4,3 %, veil-type 3,2 %
(constante : la loupe ne trie rien, le taux résiduel vient des cibles).
Le contrôle change la contextualité mesurée d'un facteur 5 : il n'y a pas
un taux champignons, il y a 23 loupes.

Pivots (flux retiré qui change le plus de verdicts, toutes rotations) :
gill-size 13,4 % (62/462), gill-spacing 12,3 %, stalk-shape 12,1 %,
ring-number et class 11,7 %, bruises 11,5 %. Aucun pivot dominant :
l'écart entre le premier et le sixième est de 1,9 point — la
contextualité est diffuse, pas portée par un flux. Cibles les plus
sensibles à l'ablation : cap-surface 17,1 %, bruises 15,6 %,
stalk-shape et stalk-root 15,4 % ; les moins : veil-type 0,0 %
(constante), gill-color 1,3 %, stalk-color-below-ring 3,5 %,
cap-shape 4,3 %.

Transitions sous ablation (1 080 changements) : NULL_CONTRADICTED →
SATURATED 352, SATURATED → NULL_CONTRADICTED 207, DIVERGENT →
NULL_CONTRADICTED 206, NULL_CONTRADICTED → DIVERGENT 198,
TENSION_SPLIT → SATURATED 63, autres 54. Les bascules vont dans les deux
sens entre nul et saturé : retirer un flux crée autant de verdicts
saturés qu'il en détruit, à peu près.

Verdicts FULL par contrôle : population (10 SATURATED/22) et stalk-root
(8/22) sont les loupes qui saturent le plus ; veil-type 22/22 nul ;
cap-color, spore-print-color, veil-color 20/22 nuls. Table complète dans
`analyse_resultats.json` (`m1_full_par_controle`).

## Moteur 2 champion — détail

Ablation : 48/462 changements (10,4 %), concentrés sur trois cibles :
cap-shape 14/21 et stalk-color-below-ring 14/21 (leurs verdicts non-nuls
FULL retombent au nul), gill-color 11/21 (nul FULL → non-nul sous
ablation), sept cibles à 1/21, onze cibles à 0/21. Transitions :
DIM_ANOMALY → nul 14, NONLINEAR_STRUCTURE → nul 14, nul → DIM_ANOMALY 11,
nul → NONLINEAR_STRUCTURE 9. Le taux global champion (10,4 %) décrit
trois cibles instables et dix-neuf cibles inertes, pas un comportement
uniforme — à lire comme tel.

Pivots champion (flux retiré) : stalk-root 5/21 (23,8 %), puis sept flux
à 3/21 (odor, gill-size, stalk-shape, stalk-surface-below-ring,
stalk-color-below-ring, veil-type, veil-color). Retirer veil-type, une
constante, change 3 verdicts : sur données catégorielles encodées, même
un flux sans variance déplace la géométrie du contexte — artefact
d'encodage nommé, pas un effet biologique.

Katz et pilotes : pilotes agents28 diffus — Danco 50, PermutationEntropy
40, Autocorr1 33, LocalPCA 32, Katz 13 (à égalité avec Sevcik et
PersistentHomology, loin derrière). En katz27, les pilotes se
redistribuent sans concentration. Rétention IAAFT minimale 1,0 sur les
546 signatures valides. Significatifs α = 0,03 : 18/546 dans les deux
variantes, les mêmes ; aucun en FULL — les significatifs vivent dans les
contextes ablatés/ajoutés, ce qui, en descriptif, ne se lit pas comme une
structure des cibles.

## Concordance des moteurs

14 accords, 7 désaccords, 1 indéterminée (veil-type, champion sans
substituts valides). Accords : 14 cibles nulles des deux côtés.
Désaccords : 5 SATURATED moteur 1 / nul champion, 2 nul moteur 1 /
non-nul champion. Contrairement au quantique du 6 décembre (inversion
totale, un seul sens, hypothèse « deux nuls, deux questions » sur courbes
lisses), ici le croisement va dans les deux sens sur données
catégorielles encodées par ordre d'apparition : chaque nul voit une
structure que l'autre absorbe. Lecture descriptive seulement ; aucun des
deux moteurs ne valide l'autre.

## Limites nommées

- Échantillons hypothétiques du guide de 1981 (Audubon Society Field
  Guide, Lincoff, donateur Jeff Schlimmer, UCI 73 / Kaggle
  `uciml/mushroom-classification`) : mots humains, aucune mesure
  instrumentale, chimique ou spectrale ; espèce par ligne inconnue.
- Encodage par ordre d'apparition, arbitraire et déjà prouvé sensible
  (27 octobre) ; manquant stalk-root = modalité −1 ; veil-type constante.
- n = 357, sous-échantillon stratifié (graine 42) d'un sous-échantillon
  de 2 000 des 8 124 lignes ; flux dérivés calculés sur les 2 000.
- Moteur 1 : nul par blocs non calibré ; moteur 2 : 33 IAAFT, p au pas
  ~1/34, contrôle unique class, ordre des lignes = ordre du fichier
  mélangé à l'échantillonnage. Descriptif : aucun claim FWER.
- Paires sélectionnées top-5 pivots : taux gonflé par la sélection,
  nommé, non comparable aux paires neutres du 6 décembre.

## Suites proposées (décisions de Zackary)

1. Publication GitHub : nouveau dépôt dédié ou dépôt calibration —
   rien publié sans son choix.
2. Second bras : dataset primaire 173 espèces (mesures réelles), selon
   le go du 7 décembre « les deux, champion d'abord » ; brouillon de
   protocole déjà sur disque (`PROTOCOLE_173_ESPECES_BROUILLON.md`),
   à geler avant tout run.

## Fichiers

`PROTOCOLE.md`, `PROVENANCE.md`, `analyse_resultats.py/.json`, données
hachées sous `data/` (357 + 2 000 + dérivés + table d'encodage),
résultats sous `results/` (3 CSV d'étapes + checkpoints moteur 1 et
champion), moteurs copiés tels quels de la campagne du 6 décembre
(aucun code moteur modifié), runners `run_moteur1_rotations.py`,
`run_paires_top5.py`, `run_champion.py`, lanceur reprenable
`run_campaign.sh`, journal `campaign.log`.
