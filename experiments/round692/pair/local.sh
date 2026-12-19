. ./env.sh
$py verify.py > verify.txt
$py archive.py > archive.txt
$py static.py > static.txt
$py pole.py > pole.txt
$py predictions.py > predictions.txt
$py power.py > power.txt
$py complementary.py > complementary.txt
$py loss.py > loss.txt
$py growth.py > growth.txt
$py secondscore.py > secondscore.txt
$py single.py > single.txt
$py - <<'PY' > small.txt
from single import proc
for path in ['small0.0001.raw','small-0.0001.raw']:proc(path)
PY
