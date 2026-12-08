# Protocole gelé — Champion katz27 + grammaire de tension sur les champignons

**7 décembre 2026, go de Zackary 11h32 EST : « Les deux, champion d'abord »**
(champion + tension sur champignons, puis dataset primaire 173 espèces).
Protocole écrit et gelé avant tout run de campagne. Descriptif seulement :
aucun claim FWER, verdicts discrets, aucun score composite.

## Question

Où se situent les champignons (mots humains du guide de 1981, échantillons
hypothétiques) dans la mesure de contextualité du 6 décembre ? Strates
cliniques faibles (ablation 5–11 %), physique forte (15–18 %), WDBC malin
intermédiaire. Et l'ajout de flux peu communs dérivés déplace-t-il les
verdicts comme sur les systèmes physiques ?

## Données

`data/mushrooms_tension_357.csv` (SHA `7da275e7…`) : sous-échantillon
stratifié par class, n = 357 (185/172), graine 42, tiré du réduit 2 000
(SHA `dee93263…`, lui-même stratifié graine 42 des 8 124 lignes UCI 73 /
Kaggle `uciml/mushroom-classification`). n = 357 choisi pour comparabilité
(WDBC bénin) et coût mesuré (signature moteur 1 : 12,1 s à n = 2 000,
0,35 s à n = 357). Encodage par ordre d'apparition (table
`data/mapping_encodage.json`), sensibilité à l'encodage déjà prouvée le
27 octobre et nommée. Manquant stalk-root = modalité −1 distincte, nommée.
Ordre des lignes : mélangé à l'échantillonnage (graine 42), nommé — moteur 1
trie par l'axe de contrôle, moteur 2 garde l'ordre du fichier.

Flux peu communs dérivés (fréquences calculées sur les 2 000, nommées) :
`rarete_moyenne` (moyenne −log10 fréquence de modalité, 22 traits),
`nb_modalites_rares` (modalités < 5 %), `entropie_rang` (−moyenne p·log p).

## Design

Moteur 1 (4 piliers, permutations par blocs ×100, graines crc32/hash
PYTHONHASHSEED=0) : rotations contrôle×cible sur les 23 colonnes
(506 rotations), contexte FULL = 21 autres flux ; ablation REMOVE chaque
flux de contexte (10 626) ; ADD chaque peu commun et les trois ensemble
(2 024) ; paires ordre 2 sélectionnées : top-5 pivots par cible sous
contrôle class (220, sélection nommée). Total ≈ 13 376 signatures.

Moteur 2 champion (29 agents, 33 IAAFT) : contrôle class (naturel, nommé),
22 cibles traits, contexte FULL + ablation un-par-un (484 analyze) ;
katz27 primaire, agents28 témoin, mêmes résultats, jamais fusionnés.
ADD peu communs champion : 22 cibles × (3 seuls + ensemble) = 88 analyze.

## Lecture gelée avant résultats

Taux de changement de verdict par ablation (ordre 1) comparé aux 12
systèmes du 6 décembre ; pivots par flux retiré ; ajout peu communs contre
retrait ; concordance moteur 1/moteur 2 par cible ; part où Katz pilote le
MaxT et significatifs katz27 contre agents28 à α = 0,03 ; verdicts FULL par
contrôle (chaque loupe nommée). Seuils lus en plateaux de rangs quand un
pourcentage est rapporté.

## Limites nommées

Échantillons hypothétiques, mots humains, aucune mesure instrumentale ;
encodage arbitraire sensible ; n = 357 sous-échantillon d'un sous-échantillon ;
nul par blocs non calibré ; champion contrôle unique class.
