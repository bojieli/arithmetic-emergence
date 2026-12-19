set -eu
(cd ../time;shasum -a 256 -c method.sha256 alias.sha256 >/dev/null)
shasum -a 256 -c prereg.sha256 secondary.sha256 fraction.sha256 >/dev/null
sh fetchblind.sh
py=../../round417/relational/.venv/bin/python
$py infer.py >compact.txt
$py calibrate.py >>compact.txt
shasum -a 256 compact.txt verify.py blind.npz >frozen.sha256
mier-connect ssh cloudml2 'cd /public-tools/r596;python3 clockredact.py' >fraction.digest
mier-connect ssh cloudml2 'cd /public-tools/r596;cat fraction.npz' >fraction.npz
echo "$(cat fraction.digest)  fraction.npz" | shasum -a 256 -c -
$py clockpredict.py >fractionforecast.txt
shasum -a 256 fraction.npz fractionforecast.txt clockscore.py >fractionforecast.sha256
cat frozen.sha256 fractionforecast.sha256
