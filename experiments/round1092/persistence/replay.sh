#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c freeze.sha256
python validate.py >validation.log
if [ "${REMOTE:-0}" = 1 ];then bash fetch.sh;fi
python score.py |tee results.log
shasum -a 256 -c secondary.sha256 linear.sha256 gaussian.sha256
python synthetic.py >synthetic.txt
if [ "${REMOTE:-0}" = 1 ];then bash aux.sh;fi
python secondary.py >secondary.log
python linearcheck.py >linearcheck.txt
if [ "${FREE:-0}" = 1 ];then
 python linear.py >linear.replay
 python freeclock.py 1.25 >free.txt
 python freeclock.py 1 >freefine.txt
 python gaussian.py >gaussian.txt
fi
python dynamics.py >dynamics.txt
python tabulate.py >table.txt
python plot.py
shasum -a 256 -c causal.sha256 lag.sha256 query.sha256 refinement.sha256
python causal.py >causal.txt
python lag.py >lag.txt
if [ "${REMOTE:-0}" = 1 ];then bash query.sh;fi
python querycheck.py >query.txt
shasum -a 256 -c local.sha256 stable.sha256
if [ "${REMOTE:-0}" = 1 ];then bash local.sh;bash stable.sh;fi
python localcheck.py >local.txt
python stablecheck.py >stable.txt
shasum -a 256 -c noise.sha256
if [ "${REMOTE:-0}" = 1 ];then bash noise.sh;fi
python noisecheck.py >noise.txt
shasum -a 256 -c volume.sha256
if [ "${REMOTE:-0}" = 1 ];then bash volume.sh;fi
python volumecheck.py >volume.txt
shasum -a 256 -c broadening.sha256
if [ "${REMOTE:-0}" = 1 ];then bash broadening.sh;fi
python curvature.py >curvature.txt
shasum -a 256 -c alias.sha256
python alias.py >alias.txt
python aliasboth.py >aliasboth.txt
python visible.py >visible.txt
python grid.py
python verify.py --final |tee verified.txt
