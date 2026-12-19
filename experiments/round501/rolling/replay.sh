set -eu
sh setup.sh
sh run.sh
sh extra.sh
sh map.sh
python3 analyse.py >results.txt
python3 limits.py >limits.txt
python3 mapscore.py >mapscore.txt
