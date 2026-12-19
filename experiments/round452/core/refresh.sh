set -eu
cd "$(dirname "$0")"
sh fetch.sh j44 y1j38 "$@"
python3 sector.py >sector.txt
python3 compare.py >compare.txt
python3 figure.py
rsvg-convert -w 1260 energy.svg -o energy.png
