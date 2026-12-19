set -eu
sh run.sh
sh edge.sh
sh fixed.sh
python3 vertices.py >vertices.txt
python3 analyse.py >summary.txt
python3 verify.py
