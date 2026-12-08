#!/bin/bash
# Lanceur reprenable — champignons champion + tension (7 déc. 2026)
cd /home/hatch/workspace/mushroom-tension || exit 1
export PYTHONHASHSEED=0
log() { echo "[$(date -u +%FT%T)] $*" >> campaign.log; }
step() {
  local name="$1" script="$2" csv="$3"
  if [ -f "$csv" ]; then log "ÉTAPE $name : CSV présent, sautée"; return 0; fi
  log "ÉTAPE $name : début"
  python3 "$script" >> campaign.log 2>&1
  log "ÉTAPE $name : fin rc=$?"
}
step moteur1 run_moteur1_rotations.py results/moteur1_rotations_signatures.csv
step paires run_paires_top5.py results/moteur1_paires_top5.csv
step champion run_champion.py results/champion_signatures.csv
log "CAMPAGNE TERMINÉE"
