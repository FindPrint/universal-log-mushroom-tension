#!/usr/bin/env python3
"""Figures + PDF + zip — champignons x champion + tension (7 déc 2026).
Figures avec python système (matplotlib), PDF avec reportlab (venv_pdf).
Usage: python3 build_rapport.py figures | ~/workspace/heart-attack/venv_pdf/bin/python build_rapport.py pdf
"""
import hashlib, json, sys, zipfile
from pathlib import Path
BASE = Path(__file__).parent

def figures():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    a = json.loads((BASE/"analyse_resultats.json").read_text())
    FIG = BASE/"figures"; FIG.mkdir(exist_ok=True)
    # Fig1 ablation par contrôle + repères 6 déc
    ctrl = a["m1_ablation_par_controle"]
    names = list(ctrl.keys())[::-1]; rates=[ctrl[k]["taux"]*100 for k in names]
    fig, ax = plt.subplots(figsize=(8.5,5.2))
    ax.barh(names, rates, color="#3a6ea5")
    ax.axvline(10.1, color="#c0392b", ls="--", lw=1.2, label="global 12 systèmes, 6 déc. (10,1 %)")
    ax.axvline(17.6, color="gray", ls=":", lw=1, label="Ising classique (17,6 %)")
    ax.axvline(9.8, color="gray", ls="-.", lw=1, label="WDBC malin (9,8 %)")
    ax.set_xlabel("% verdicts changés (retrait d'un flux, moteur 1)")
    ax.set_title("Contextualité champignons par loupe (contrôle), moteur 1")
    ax.legend(fontsize=8); plt.tight_layout()
    plt.savefig(FIG/"fig1_ablation_par_controle.png", dpi=150); plt.close()
    # Fig2 ajout peu communs vs repères
    labels=["rarete_moyenne","nb_modalites_rares","entropie_rang","les trois (ADD_ALL)","champion, les trois"]
    vals=[a["m1_add"]["ADD_rarete_moyenne"]["taux"]*100, a["m1_add"]["ADD_nb_modalites_rares"]["taux"]*100,
          a["m1_add"]["ADD_entropie_rang"]["taux"]*100, a["m1_add"]["ADD_ALL"]["taux"]*100,
          a["ch_add"]["ADD_ALL"]["taux"]*100]
    fig, ax = plt.subplots(figsize=(8.5,4.2))
    ax.bar(labels, vals, color=["#3a6ea5"]*4+["#c96a3a"])
    for i,v in enumerate(vals): ax.text(i, v+0.4, f"{v:.1f} %", ha="center", fontsize=9)
    ax.axhline(13.8, color="#c0392b", ls="--", lw=1.2, label="ajout global 6 déc. (13,8 %)")
    ax.set_ylabel("% verdicts changés à l'ajout")
    ax.set_title("Ajout des flux peu communs dérivés — champignons")
    ax.legend(fontsize=8); plt.xticks(rotation=15, ha="right"); plt.tight_layout()
    plt.savefig(FIG/"fig2_ajout_peu_communs.png", dpi=150); plt.close()
    # Fig3 p katz27 vs agents28
    import csv
    rows=list(csv.DictReader(open(BASE/"results/champion_signatures.csv")))
    rows=[r for r in rows if r["p_maxT_agents28"]!=""]
    other=[r for r in rows if r["driver_agents28"]!="Katz"]
    katz=[r for r in rows if r["driver_agents28"]=="Katz"]
    fig, ax = plt.subplots(figsize=(5.6,5.2))
    ax.scatter([float(r["p_maxT_agents28"]) for r in other],[float(r["p_maxT_katz27"]) for r in other],
               s=14, alpha=0.55, label="autre pilote")
    ax.scatter([float(r["p_maxT_agents28"]) for r in katz],[float(r["p_maxT_katz27"]) for r in katz],
               s=30, color="#c0392b", alpha=0.85, label=f"Katz pilote agents28 (n={len(katz)})")
    ax.plot([0,1],[0,1],"k--",lw=0.8); ax.axhline(0.03,color="gray",lw=0.7); ax.axvline(0.03,color="gray",lw=0.7)
    ax.set_xlabel("p MaxT agents28 (témoin)"); ax.set_ylabel("p MaxT katz27 (champion, primaire)")
    ax.set_title("Champion contre témoin, 546 signatures valides"); ax.legend(fontsize=8)
    plt.tight_layout(); plt.savefig(FIG/"fig3_katz27_vs_agents28.png", dpi=150); plt.close()
    print("figures OK")

def pdf():
    import re
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer
    styles=getSampleStyleSheet()
    body=ParagraphStyle("body",parent=styles["BodyText"],fontSize=10.5,leading=15,spaceAfter=7)
    h1=ParagraphStyle("h1",parent=styles["Heading1"],fontSize=17,leading=21)
    h2=ParagraphStyle("h2",parent=styles["Heading2"],fontSize=13,leading=16,spaceBefore=12)
    rapport=(BASE/"RAPPORT.md").read_text(encoding="utf-8")
    story=[]
    figs={"## Moteur 1":[("figures/fig1_ablation_par_controle.png",280),
                          ("figures/fig2_ajout_peu_communs.png",230)],
          "## Moteur 2":[("figures/fig3_katz27_vs_agents28.png",420)]}
    for block in rapport.split("\n\n"):
        block=block.strip()
        if not block: continue
        txt=re.sub(r"\*\*(.+?)\*\*",r"<b>\1</b>",block)
        txt=re.sub(r"`([^`]+)`",r"<font face='Courier' size='9'>\1</font>",txt)
        txt=txt.replace("\n"," ")
        if block.startswith("# "): story.append(Paragraph(txt[2:],h1))
        elif block.startswith("## "):
            story.append(Paragraph(txt[3:],h2))
            for k,fl in figs.items():
                if block.startswith(k):
                    for f,h in fl:
                        if (BASE/f).exists():
                            story.append(Image(str(BASE/f),width=460,height=h))
                            story.append(Spacer(1,8))
        else: story.append(Paragraph(txt,body))
    # fig2 avant limites
    out=BASE/"Champignons_champion_tension_Rapport.pdf"
    SimpleDocTemplate(str(out),pagesize=A4,title="Champignons x champion katz27 + tension — 7 déc 2026",
                      author="TagPrint").build(story)
    print("PDF", out, out.stat().st_size)

def make_zip():
    out=BASE/"champignons_champion_tension_resultats.zip"
    include=["RAPPORT.md","PROTOCOLE.md","PROVENANCE.md","analyse_resultats.py","analyse_resultats.json",
             "build_rapport.py","run_campaign.sh","run_moteur1_rotations.py","run_paires_top5.py",
             "run_champion.py","campaign.log","Champignons_champion_tension_Rapport.pdf",
             "PROTOCOLE_173_ESPECES_BROUILLON.md"]
    with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED) as z:
        for f in include:
            if (BASE/f).exists(): z.write(BASE/f,f)
        for d in ["data","results","figures"]:
            for p in sorted((BASE/d).rglob("*")):
                if p.is_file(): z.write(p,str(p.relative_to(BASE)))
    print("ZIP", out, out.stat().st_size)
    for f in [out, BASE/"Champignons_champion_tension_Rapport.pdf", BASE/"RAPPORT.md"]:
        print(f.name, hashlib.sha256(f.read_bytes()).hexdigest())

if __name__=="__main__":
    cmd=sys.argv[1] if len(sys.argv)>1 else "figures"
    {"figures":figures,"pdf":pdf,"zip":make_zip}[cmd]()
