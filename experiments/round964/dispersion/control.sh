set -eu
until test "$(find . -name '*pilot0.25_0.125.npz'|wc -l)" -eq 4;do sleep 5;done
sh interp.sh
