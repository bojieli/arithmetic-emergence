set -eu
shasum -a 256 -c prereg.sha256 secondary.sha256 >/dev/null
(cd ../local;shasum -a 256 -c method.sha256 >/dev/null)
sh fetchblind.sh
../../round417/relational/.venv/bin/python runfit.py >compact.txt
shasum -a 256 compact.txt verify.py blind.npz center.csv >frozen.sha256
cat frozen.sha256
