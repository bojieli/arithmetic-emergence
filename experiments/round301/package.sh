set -eu
cd "$(dirname "$0")/.."
zip -q -r supplement-301.zip round301 round299/mixed round299/select round117/species/eig.py round250/stress/core.py round250/stress/eig.py round268/scatter/{aliases,run}.py round281/exchange/panel.py round283/backreaction/dynamics.py -x '*__pycache__*' '*.DS_Store'
