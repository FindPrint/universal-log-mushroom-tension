#!/usr/bin/env python3
"""Paires ordre 2 sélectionnées : top-5 pivots par cible, contrôle class.
Sélection nommée au protocole. PYTHONHASHSEED=0 requis."""
import importlib.util, itertools, sys
from pathlib import Path
import numpy as np, pandas as pd

BASE = Path(__file__).parent
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); sys.modules[name] = mod
    spec.loader.exec_module(mod); return mod

m1 = load("m1", BASE / "Universal-Log-V8-11-3-Agents-Monolith-tension-grammar-1.py")
df = pd.read_csv(BASE / "data/mushrooms_tension_357.csv")
COLS = [c for c in df.columns if c not in
        ("rarete_moyenne", "nb_modalites_rares", "entropie_rang")]
TRAITS = [c for c in COLS if c != "class"]
sig = pd.read_csv(BASE / "results/moteur1_rotations_signatures.csv")
sub = sig[sig.control == "class"]
full = sub[sub.context == "FULL"].set_index("target").verdict
rows = []
d = df.sort_values("class", kind="mergesort")
for target in TRAITS:
    rem = sub[(sub.target == target) &
              sub.context.str.startswith("REMOVED_")].copy()
    rem["removed"] = rem.context.str[len("REMOVED_"):]
    rem["changed"] = rem.verdict != full[target]
    # pivots : changement d'abord, puis |z_null| décroissant en départage
    rem = rem.sort_values(["changed", "z_null"], ascending=[False, False])
    top5 = list(rem.removed.head(5))
    context = [c for c in TRAITS if c != target]
    y = d[target].values.astype(float)
    for a, b in itertools.combinations(top5, 2):
        ctx = [c for c in context if c not in (a, b)]
        X = d[ctx].values.astype(float)
        residual = m1._tg_ridge_residual(y, X)
        seed = 42 + abs(hash("class" + target + f"PAIR_{a}_{b}")) % 1000
        s = m1._tg_contextual_signature(residual, n_permutations=100, seed=seed)
        verdict = m1._tg_verdict(s, len(y))
        rows.append({"control": "class", "target": target, "flux1": a,
                     "flux2": b, "verdict_full": full[target],
                     "verdict_pair": verdict,
                     "changed_pair": verdict != full[target]})
    print(f"[paires] {target} : top5 {top5}", flush=True)
out = pd.DataFrame(rows)
out.to_csv(BASE / "results/moteur1_paires_top5.csv", index=False)
print(f"[paires] TERMINÉ : {len(out)} paires, "
      f"taux changement {out.changed_pair.mean():.3f}", flush=True)
