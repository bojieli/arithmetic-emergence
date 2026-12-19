set -eu
cd "$(dirname "$0")/.."
zip -qr supplement-317.zip round317 round315/window round316/stencil round307/clock/portable round307/long round304/ward round250/stress/core.py round250/stress/eig.py -x '*__pycache__*' '*.DS_Store'
