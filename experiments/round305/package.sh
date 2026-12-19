set -eu
cd "$(dirname "$0")/.."
zip -qr supplement-305.zip round301 round299/mixed round299/select round117/species/eig.py round250/stress/core.py round250/stress/eig.py round268/scatter/{aliases,run}.py round281/exchange/panel.py round283/backreaction/dynamics.py round304/ward round304/source round305 round297/article/article.md -x '*__pycache__*' '*.DS_Store'
