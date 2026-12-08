# Provenance — Champignons × champion + tension (7 déc. 2026)

- Source : *The Audubon Society Field Guide to North American Mushrooms*
  (1981, G. H. Lincoff, Knopf, pp. 500–525), donateur Jeff Schlimmer
  (27 avril 1987), UCI Machine Learning Repository dataset n° 73,
  miroir Kaggle `uciml/mushroom-classification`.
- Nature des lignes : 8 124 descriptions d'échantillons **hypothétiques**
  de 23 espèces d'*Agaricus*/*Lepiota*. Couleurs et odeurs = mots humains
  du guide ; aucune mesure instrumentale, chimique ou spectrale.
- Chaîne de réduction : 8 124 → réduit stratifié 2 000 (graine 42,
  `mushrooms_reduced_2000.csv`, SHA-256
  `dee932631ad36ac0f23cae5f744ee02165764ced49bf5e0f9d1fa21458a9cfe8`) →
  stratifié 357 (graine 42, `mushrooms_tension_357.csv`, SHA-256
  `7da275e7287f6598fa533fe3c2effe89188279f80d6f854944305685b1c25823`).
  Avec flux dérivés sur 2 000 : `mushrooms_reduced_2000_derived.csv`,
  SHA-256 `ddc3b7147dddef4b7d019187d84d9be173635396866227867198b8c7c14f0168`.
- Encodage : ordre d'apparition par colonne, table
  `data/mapping_encodage.json`. Manquant stalk-root (589/2 000) encodé −1.
- Flux dérivés : fréquences de modalités sur les 2 000 lignes ;
  définitions au protocole. Aucune information de class dans les dérivés
  (traits seulement), mais fréquences calculées sur tout l'échantillon :
  nommé, descriptif.
- Moteurs copiés tels quels de la campagne du 6 décembre
  (`workspace/tension-grammar-study/`, dépôt public
  FindPrint/universal-log-tension-grammar, tête 9cba6ec) : moteur 1
  4 piliers SHA `eaf1a8b6…`, moteur 2 champion 29 agents SHA `6d1b7b6c…`.
  Aucun code moteur modifié ; runners de campagne écrits ici.
- Ce qui manque : espèce par ligne, mesures, chimie, microscopie, ADN,
  date/lieu — objet du second bras (dataset primaire 173 espèces).
