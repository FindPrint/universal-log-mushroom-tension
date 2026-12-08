# Champignons × champion katz27 + grammaire de tension contextuelle

Campagne du 7 décembre 2026 (protocole gelé avant le premier run, go de
Zackary Drasse-Ménard : « Les deux, champion d'abord »). Moteur 1
(4 piliers, permutations par blocs ×100) en rotations contrôle×cible
complètes sur les 23 colonnes, ablation un-par-un, ajout de 3 flux peu
communs dérivés, paires top-5 ; moteur 2 champion UNIVERSAL_LOG
v8.11.3 (29 agents, 33 IAAFT), contrôle class, **katz27 primaire,
agents28 témoin, jamais fusionnés**. Descriptif seulement, aucun claim
FWER.

## Verdict (détail : RAPPORT.md)

13 948 évaluations (moteur 1 : 13 156 ; paires : 220 ; champion : 572),
n = 357 stratifié par class, graine 42.

- Ablation moteur 1 : **10,2 %** de verdicts changés (≈ global 10,1 %
  des 12 systèmes du 6 décembre 2026, dépôt
  `universal-log-tension-grammar`) ; champion : **10,4 %**.
- Ajout des 3 flux peu communs : **16,2 %** (moteur 1), **14,8 %**
  (champion) — asymétrie ajout/retrait reproduite.
- Champion FULL : 19/22 nuls, 1 NONLINEAR_STRUCTURE, 1 DIM_ANOMALY,
  veil-type constante, aucune cible FULL significative à α = 0,03.
- Katz pilote le MaxT dans 2,3 % des signatures ; significatifs
  18 = 18 entre agents28 et katz27 (0 perdu, 0 gagné).
- Concordance des moteurs : 66,7 %, désaccords dans les deux sens.
- Paires top-5 : changement 22,7 %, annulation 21,8 %, synergie 3,2 %.

## Provenance (complète : PROVENANCE.md)

*The Audubon Society Field Guide to North American Mushrooms* (1981,
G. H. Lincoff, Knopf, pp. 500–525), donateur Jeff Schlimmer
(27 avril 1987), UCI Machine Learning Repository dataset n° 73.
8 124 descriptions d'échantillons **hypothétiques** de 23 espèces
d'*Agaricus*/*Lepiota* — couleurs et odeurs = mots humains du guide,
aucune mesure instrumentale, chimique ou spectrale. Sous-échantillon
stratifié n = 357 (graine 42) tiré d'un réduit de 2 000 ; encodage par
ordre d'apparition (`data/mapping_encodage.json`) ; manquant stalk-root
encodé modalité −1 distincte. Limites nommées au rapport : encodage
arbitraire sensible, nul par blocs non calibré, champion à contrôle
unique class.

## Contenu

- `RAPPORT.md`, `PROTOCOLE.md`, `PROVENANCE.md`,
  `analyse_resultats.json`, rapport PDF.
- `data/` : CSV de campagne (n = 357), réduit 2 000 et dérivés, table
  d'encodage.
- `results/` : signatures agrégées moteur 1, paires, champion, et
  `results/checkpoints/` : les 507 fichiers de checkpoints individuels
  (485 moteur 1 : 23 contrôles + 462 paires contrôle×cible ; 22
  champion, une par cible) — la matière première, rien n'est gardé en
  local seulement.
- `figures/`, `code/` : runners et analyse (moteurs copiés tels quels
  de la campagne du 6 décembre, aucun code moteur modifié).
- `MANIFEST_SHA256.txt` : hachage SHA-256 de chaque fichier publié.
- Release `v1.0` : archive zip complète de la campagne (530 fichiers,
  SHA-256 `ccfec8a9b3317fcd7b51858eb37b8a364614751294daece061ee68713ce11e8c`).

## Reproduire

1. Données : `data/mushrooms_tension_357.csv` (n = 357, graine 42),
   encodage dans `data/mapping_encodage.json`.
2. `PYTHONHASHSEED=0`, puis `code/run_campaign.sh` (reprenable par
   checkpoints : moteur 1 → paires → champion, chaque étape sautée si
   son CSV existe).
3. `code/analyse_resultats.py` régénère `analyse_resultats.json` ;
   `code/build_rapport.py` régénère le PDF.
4. Vérifier : comptes 13 156 + 220 + 572 = 13 948 ; hachages contre
   `MANIFEST_SHA256.txt`.

PDF SHA-256 :
`4a4be522f0ad96a980dbc4f30c278794e5b224b0a09f14091dea8e1613f0f711`.

Aucune licence choisie à ce jour.

---

# Mushrooms × katz27 champion + contextual tension grammar (EN)

Campaign of 7 December 2026, protocol frozen before the first run.
Engine 1 (4 pillars, block permutations ×100) in complete
control×target rotations over the 23 columns, one-by-one ablation,
addition of 3 derived uncommon fluxes, top-5 pairs; engine 2 champion
UNIVERSAL_LOG v8.11.3 (29 agents, 33 IAAFT), class as control,
**katz27 primary, agents28 witness, never merged**. Descriptive only,
no FWER claim.

13,948 evaluations, n = 357 stratified by class, seed 42. Ablation
changes the verdict in 10.2% (engine 1) / 10.4% (champion); adding the
uncommon fluxes changes 16.2% / 14.8%. Champion FULL: 19/22 nulls, no
FULL target significant at α = 0.03. Katz drives the MaxT in 2.3% of
signatures; significant signatures 18 = 18 (agents28 vs katz27).
Engine concordance 66.7%. Top-5 pairs: change 22.7%, cancellation
21.8%, synergy 3.2%.

Provenance: Audubon Society Field Guide to North American Mushrooms
(1981, Lincoff, Knopf), donor Jeff Schlimmer (1987), UCI dataset 73 —
8,124 **hypothetical** sample descriptions, human words, no
instrumental measurement. Full provenance and limits in
`PROVENANCE.md` and `RAPPORT.md` (French). No licence chosen yet.
