set -eu
P=../../round417/relational/.venv/bin/python
"$P" validate.py >verify.log
"$P" design.py >design.txt
cat verify.log design.txt
shasum -a256 *.py *.cpp *.md *.sh drive.npz design.txt ../../round1002/restore/kernel_?.npz >freeze.sha256
bash run.sh .0625 .04 >results.log
