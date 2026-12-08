#!/usr/bin/env python3
"""Analyse lecture gelée — champignons x champion katz27 + tension (7 déc 2026).
Descriptif seulement, aucun claim FWER. Lit results/*.csv, écrit analyse_resultats.json.
"""
import csv, json, collections, hashlib, pathlib
ROOT = pathlib.Path(__file__).parent

def load(p):
    with open(ROOT/p, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def sha(p):
    return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()

m1 = load('results/moteur1_rotations_signatures.csv')
pairs = load('results/moteur1_paires_top5.csv')
ch = load('results/champion_signatures.csv')
out = {'comptes': {'moteur1': len(m1), 'paires': len(pairs), 'champion': len(ch)},
       'sha256': {p: sha(p) for p in ['results/moteur1_rotations_signatures.csv',
                  'results/moteur1_paires_top5.csv','results/champion_signatures.csv',
                  'data/mushrooms_tension_357.csv','campaign.log']}}

# --- Moteur 1 ---
full = {(r['control'], r['target']): r['verdict'] for r in m1 if r['context']=='FULL'}
out['m1_full_n'] = len(full)
out['m1_full_verdicts'] = dict(collections.Counter(full.values()))
out['m1_all_verdicts'] = dict(collections.Counter(r['verdict'] for r in m1))
# verdicts FULL par contrôle
by_ctrl = {}
for (c,t),v in full.items():
    by_ctrl.setdefault(c, collections.Counter())[v]+=1
out['m1_full_par_controle'] = {c: dict(v) for c,v in sorted(by_ctrl.items())}
# ablation ordre1
rem = [r for r in m1 if r['context'].startswith('REMOVED_')]
chg = [r for r in rem if r['verdict'] != full[(r['control'],r['target'])]]
out['m1_ablation'] = {'n': len(rem), 'changes': len(chg), 'taux': len(chg)/len(rem)}
# par contrôle, par cible, par flux retiré (pivot)
for name, key in [('par_controle', lambda r: r['control']),
                  ('par_cible', lambda r: r['target']),
                  ('par_flux_retire', lambda r: r['context'][len('REMOVED_'):])]:
    agg={}
    for r in rem:
        k=key(r); a=agg.setdefault(k,[0,0]); a[1]+=1
        if r['verdict']!=full[(r['control'],r['target'])]: a[0]+=1
    out['m1_ablation_'+name] = {k:{'changes':a[0],'n':a[1],'taux':a[0]/a[1]}
                                for k,a in sorted(agg.items(), key=lambda kv:-kv[1][0]/kv[1][1])}
# transitions de verdict sous ablation
out['m1_transitions_ablation'] = dict(collections.Counter(
    f"{full[(r['control'],r['target'])]} -> {r['verdict']}" for r in chg).most_common())
# ADD peu communs
add = [r for r in m1 if r['context'].startswith('ADD_')]
out['m1_add'] = {}
for ctx in sorted(set(r['context'] for r in add)):
    rows=[r for r in add if r['context']==ctx]
    c=sum(1 for r in rows if r['verdict']!=full[(r['control'],r['target'])])
    out['m1_add'][ctx]={'changes':c,'n':len(rows),'taux':c/len(rows)}
c=sum(1 for r in add if r['verdict']!=full[(r['control'],r['target'])])
out['m1_add']['TOUS']={'changes':c,'n':len(add),'taux':c/len(add)}
# paires
pc=sum(1 for r in pairs if r['changed_pair']=='True')
out['paires']={'n':len(pairs),'changes':pc,'taux':pc/len(pairs)}
# synergie/annulation paires vs retraits simples (contrôle class seulement, design paires)
single={}
for r in rem:
    if r['control']=='class':
        single[(r['target'], r['context'][len('REMOVED_'):])] = (r['verdict']!=full[('class',r['target'])])
cats=collections.Counter()
for r in pairs:
    s1=single.get((r['target'],r['flux1']),False); s2=single.get((r['target'],r['flux2']),False)
    p = r['changed_pair']=='True'
    if p and not s1 and not s2: cats['synergie_pure']+=1
    elif not p and (s1 or s2): cats['annulation']+=1
    elif p: cats['flip_partage']+=1
    else: cats['invariant']+=1
out['paires_interactions'] = dict(cats)

# --- Champion ---
cfull = {r['target']: r for r in ch if r['context']=='FULL'}
out['ch_full_verdicts'] = dict(collections.Counter(r['regime_signature'] for r in cfull.values()))
out['ch_all_verdicts'] = dict(collections.Counter(r['regime_signature'] for r in ch))
crem=[r for r in ch if r['context'].startswith('REMOVED_')]
cchg=[r for r in crem if r['regime_signature']!=cfull[r['target']]['regime_signature']]
out['ch_ablation']={'n':len(crem),'changes':len(cchg),'taux':len(cchg)/len(crem)}
agg={}
for r in crem:
    k=r['context'][len('REMOVED_'):]; a=agg.setdefault(k,[0,0]); a[1]+=1
    if r['regime_signature']!=cfull[r['target']]['regime_signature']: a[0]+=1
out['ch_ablation_par_flux_retire']={k:{'changes':a[0],'n':a[1],'taux':a[0]/a[1]}
    for k,a in sorted(agg.items(), key=lambda kv:-kv[1][0]/kv[1][1])}
agg={}
for r in crem:
    a=agg.setdefault(r['target'],[0,0]); a[1]+=1
    if r['regime_signature']!=cfull[r['target']]['regime_signature']: a[0]+=1
out['ch_ablation_par_cible']={k:{'changes':a[0],'n':a[1],'taux':a[0]/a[1]}
    for k,a in sorted(agg.items(), key=lambda kv:-kv[1][0]/kv[1][1])}
out['ch_transitions_ablation']=dict(collections.Counter(
    f"{cfull[r['target']]['regime_signature']} -> {r['regime_signature']}" for r in cchg).most_common())
cadd=[r for r in ch if r['context'].startswith('ADD_')]
out['ch_add']={}
for ctx in sorted(set(r['context'] for r in cadd)):
    rows=[r for r in cadd if r['context']==ctx]
    c=sum(1 for r in rows if r['regime_signature']!=cfull[r['target']]['regime_signature'])
    out['ch_add'][ctx]={'changes':c,'n':len(rows),'taux':c/len(rows)}
c=sum(1 for r in cadd if r['regime_signature']!=cfull[r['target']]['regime_signature'])
out['ch_add']['TOUS']={'changes':c,'n':len(cadd),'taux':c/len(cadd)}
# Katz pilote + significatifs alpha 0.03
katz_pilote=[r for r in ch if r['driver_agents28']=='Katz']
out['katz']={'pilote_agents28_n':len(katz_pilote),'pilote_agents28_taux':len(katz_pilote)/len(ch),
             'drivers_agents28':dict(collections.Counter(r['driver_agents28'] for r in ch).most_common()),
             'drivers_katz27':dict(collections.Counter(r['driver_katz27'] for r in ch).most_common())}
def pf(r,col):
    return float(r[col]) if r[col]!='' else None
sig28={id(r) for r in ch if pf(r,'p_maxT_agents28') is not None and pf(r,'p_maxT_agents28')<=0.03}
sig27={id(r) for r in ch if pf(r,'p_maxT_katz27') is not None and pf(r,'p_maxT_katz27')<=0.03}
out['significatifs_alpha003']={'agents28':len(sig28),'katz27':len(sig27),
    'perdus':len(sig28-sig27),'gagnes':len(sig27-sig28),
    'p_moyen_agents28':sum(pf(r,'p_maxT_agents28') for r in ch if pf(r,'p_maxT_agents28') is not None)/sum(1 for r in ch if pf(r,'p_maxT_agents28') is not None),
    'p_moyen_katz27':sum(pf(r,'p_maxT_katz27') for r in ch if pf(r,'p_maxT_katz27') is not None)/sum(1 for r in ch if pf(r,'p_maxT_katz27') is not None),
    'p_manquants':sum(1 for r in ch if pf(r,'p_maxT_agents28') is None),
    'retention_min':min(pf(r,'retention_katz27') for r in ch if pf(r,'retention_katz27') is not None)}
# significatifs FULL seulement
out['significatifs_full']={
  'agents28':[t for t,r in cfull.items() if pf(r,'p_maxT_agents28') is not None and pf(r,'p_maxT_agents28')<=0.03],
  'katz27':[t for t,r in cfull.items() if pf(r,'p_maxT_katz27') is not None and pf(r,'p_maxT_katz27')<=0.03]}
out['ch_full_detail']={t:{'verdict':r['regime_signature'],
    'p_agents28':pf(r,'p_maxT_agents28'),'p_katz27':pf(r,'p_maxT_katz27'),
    'driver_agents28':r['driver_agents28'],'driver_katz27':r['driver_katz27']}
    for t,r in sorted(cfull.items())}

# --- Concordance moteurs par cible (contrôle class, FULL) ---
# lecture 6 déc : accord majoritaire structure/nul. M1 nul = NULL_CONTRADICTED ;
# champion nul = LINEAR_OR_STOCHASTIC_NULL. INSUFFICIENT = indéterminé, nommé.
conc={}
agree=dis=indet=0
for t,cr in sorted(cfull.items()):
    m1v=full.get(('class',t))
    m1_struct = (m1v!='NULL_CONTRADICTED')
    if cr['regime_signature']=='INSUFFICIENT_VALID_SURROGATES':
        verdict='INDETERMINE'; indet+=1
    else:
        ch_struct = (cr['regime_signature']!='LINEAR_OR_STOCHASTIC_NULL')
        verdict='ACCORD' if m1_struct==ch_struct else 'DESACCORD'
        if verdict=='ACCORD': agree+=1
        else: dis+=1
    conc[t]={'moteur1_class_FULL':m1v,'champion_FULL':cr['regime_signature'],'lecture':verdict}
out['concordance']={'par_cible':conc,'accord':agree,'desaccord':dis,'indetermine':indet,
                    'taux_hors_indetermine': agree/(agree+dis) if agree+dis else None}
# aussi : verdict M1 FULL sous class distribution
out['m1_full_class'] = dict(collections.Counter(v for (c,t),v in full.items() if c=='class'))

(ROOT/'analyse_resultats.json').write_text(json.dumps(out,indent=1,ensure_ascii=False),encoding='utf-8')
print(json.dumps({k:out[k] for k in ['comptes','m1_full_verdicts','m1_ablation','m1_add','paires',
  'paires_interactions','ch_full_verdicts','ch_ablation','ch_add','significatifs_alpha003',
  'significatifs_full','m1_full_class']},indent=1,ensure_ascii=False))
print('katz pilote', out['katz']['pilote_agents28_n'], out['katz']['pilote_agents28_taux'])
print('concordance', agree, dis, indet, out['concordance']['taux_hors_indetermine'])
print('top pivots m1', list(out['m1_ablation_par_flux_retire'].items())[:8])
print('top pivots ch', list(out['ch_ablation_par_flux_retire'].items())[:8])
print('ablation par controle m1', out['m1_ablation_par_controle'])
print('transitions m1', out['m1_transitions_ablation'])
print('transitions ch', out['ch_transitions_ablation'])
