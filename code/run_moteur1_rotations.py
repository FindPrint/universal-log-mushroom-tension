#!/usr/bin/env python3
"""Moteur 1 rotations contrôle×cible champignons.
Checkpoints par (contrôle, cible) — granularité resserrée le 7 déc. 12h40
après 4 morts d'unité sans nouveau checkpoint ; design, graines et
signatures identiques au protocole gelé, seule la reprise change.
PYTHONHASHSEED=0 requis."""
import importlib.util, sys, time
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
UNCOMMON = ["rarete_moyenne", "nb_modalites_rares", "entropie_rang"]
OUT = BASE / "results/moteur1"; OUT.mkdir(parents=True, exist_ok=True)

def signature(d, control, target, context, tag):
    y = d[target].values.astype(float)
    X = (d[context].values.astype(float) if context
         else np.zeros((len(y), 0)))
    residual = m1._tg_ridge_residual(y, X)
    seed = 42 + abs(hash(control + target + tag)) % 1000
    sig = m1._tg_contextual_signature(residual, n_permutations=100, seed=seed)
    return {"control": control, "target": target, "context": tag,
            "n_context": len(context), "n_points": len(y),
            "dsat": sig["observed"]["dsat"], "dcrit": sig["observed"]["dcrit"],
            "ddiv": sig["observed"]["ddiv"], "dnull": sig["observed"]["dnull"],
            "z_sat": sig["zscores"]["dsat"], "z_crit": sig["zscores"]["dcrit"],
            "z_div": sig["zscores"]["ddiv"], "z_null": sig["zscores"]["dnull"],
            "tension_gap": sig["tension_gap"],
            "verdict": m1._tg_verdict(sig, len(y))}

def run_pair(control, target):
    d = df.sort_values(control, kind="mergesort")
    context = [c for c in COLS if c not in (control, target)]
    rows = [signature(d, control, target, context, "FULL")]
    for removed in context:
        rows.append(signature(d, control, target,
                              [c for c in context if c != removed],
                              f"REMOVED_{removed}"))
    for u in UNCOMMON:
        rows.append(signature(d, control, target, context + [u], f"ADD_{u}"))
    rows.append(signature(d, control, target, context + UNCOMMON, "ADD_ALL"))
    return pd.DataFrame(rows)

def main():
    t0 = time.time()
    for control in COLS:
        ctrl_csv = OUT / f"ctrl_{control}.csv"
        if ctrl_csv.exists():
            print(f"[moteur1] {control} : checkpoint présent, sauté", flush=True)
            continue
        parts = []
        for target in COLS:
            if target == control:
                continue
            ck = OUT / f"ctrl_{control}__cible_{target}.csv"
            if ck.exists():
                parts.append(pd.read_csv(ck))
                continue
            tp = time.time()
            r = run_pair(control, target)
            r.to_csv(ck, index=False)
            parts.append(r)
            print(f"[moteur1] {control} × {target} : {len(r)} signatures, "
                  f"{time.time()-tp:.0f}s (total {time.time()-t0:.0f}s)",
                  flush=True)
        allc = pd.concat(parts, ignore_index=True)
        allc.to_csv(ctrl_csv, index=False)
        print(f"[moteur1] {control} : TERMINÉ {len(allc)} signatures", flush=True)
    allr = pd.concat([pd.read_csv(OUT / f"ctrl_{c}.csv") for c in COLS],
                     ignore_index=True)
    allr.to_csv(BASE / "results/moteur1_rotations_signatures.csv", index=False)
    print(f"[moteur1] TERMINÉ : {len(allr)} signatures", flush=True)

if __name__ == "__main__":
    main()
