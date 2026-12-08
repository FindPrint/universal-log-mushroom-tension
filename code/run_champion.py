#!/usr/bin/env python3
"""Champion 29 agents champignons, contrôle class, katz27 primaire /
agents28 témoin sur les mêmes résultats. Checkpoints par cible.
PYTHONHASHSEED=0 requis."""
import importlib.util, sys, time
from pathlib import Path
import numpy as np, pandas as pd

BASE = Path(__file__).parent
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); sys.modules[name] = mod
    spec.loader.exec_module(mod); return mod

m2 = load("m2", BASE / "Universal-Log-V8-11-3-Agents-Monolith-tension-grammar.py")
df = pd.read_csv(BASE / "data/mushrooms_tension_357.csv")
COLS = [c for c in df.columns if c not in
        ("rarete_moyenne", "nb_modalites_rares", "entropie_rang")]
UNCOMMON = ["rarete_moyenne", "nb_modalites_rares", "entropie_rang"]
TRAITS = [c for c in COLS if c != "class"]
OUT = BASE / "results/champion"; OUT.mkdir(parents=True, exist_ok=True)
orch = m2.MultiAgentOrchestrator(max_workers=1)

def analyze_ctx(target, context, tag):
    y = df[target].values.astype(float)
    X = (df[context].values.astype(float) if context
         else np.zeros((len(y), 0)))
    residual = m2._tg_ridge_residual(y, X)
    seed = 42 + abs(hash(target + tag)) % 1000
    hv = orch.analyze(residual, n_surrogates=33, surrogate_mode="iaaft",
                      seed=int(seed))
    k27 = m2.compute_maxT_global_pvalue(
        hv.results, orch.agents, n_surrogates_requested=33, alpha=0.03,
        exclude_boundary_sensitive=True)
    a28 = m2.compute_maxT_global_pvalue(
        hv.results, orch.agents, n_surrogates_requested=33, alpha=0.03,
        exclude_boundary_sensitive=False)
    return {"target": target, "context": tag, "n_context": len(context),
            "n_points": len(y), "dsat": hv.d_sat, "dcrit": hv.d_crit,
            "ddiv": hv.d_div, "dnull": hv.d_null_score,
            "tension_gap": hv.tension_gap,
            "regime_signature": str(hv.regime_signature),
            "p_maxT_agents28": hv.p_maxT_global,
            "p_maxT_agents28_recomputed": a28.get("p_maxT_global"),
            "driver_agents28": a28.get("driver_agent"),
            "p_maxT_katz27": k27.get("p_maxT_global"),
            "driver_katz27": k27.get("driver_agent"),
            "agents_tested_katz27": k27.get("agents_tested"),
            "retention_katz27": k27.get("surrogate_retention_ratio")}

def run_target(target):
    context = [c for c in TRAITS if c != target]
    rows = [analyze_ctx(target, context, "FULL")]
    for removed in context:
        rows.append(analyze_ctx(target, [c for c in context if c != removed],
                                f"REMOVED_{removed}"))
    for u in UNCOMMON:
        rows.append(analyze_ctx(target, context + [u], f"ADD_{u}"))
    rows.append(analyze_ctx(target, context + UNCOMMON, "ADD_ALL"))
    return pd.DataFrame(rows)

def main():
    t0 = time.time()
    for target in TRAITS:
        ck = OUT / f"cible_{target}.csv"
        if ck.exists():
            print(f"[champion] {target} : checkpoint présent, sauté", flush=True)
            continue
        r = run_target(target)
        r.to_csv(ck, index=False)
        print(f"[champion] {target} : {len(r)} signatures, "
              f"{time.time()-t0:.0f}s écoulées", flush=True)
    allr = pd.concat([pd.read_csv(OUT / f"cible_{t}.csv") for t in TRAITS],
                     ignore_index=True)
    allr.to_csv(BASE / "results/champion_signatures.csv", index=False)
    print(f"[champion] TERMINÉ : {len(allr)} signatures", flush=True)

if __name__ == "__main__":
    main()
