set -eu
cd "$(dirname "$0")"
for dr in 2 1 .5; do sh axial.sh "$dr" 1 .02; done
py=../../round408/clocks/.venv/bin/python
for tag in mixed pure; do "$py" axial.py "$tag" 1 .5 .02 & done
wait
for dr in 2 1; do
    for tag in mixed pure weak; do "$py" axial.py "$tag" "$dr" 1 .02 shell & done
    wait
done
sh replay.sh
