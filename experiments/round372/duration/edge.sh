set -eu
d=/tmp/inertia371.uHLUW7Q1
ssh cloudml "cd $d; while [ ! -s tlong_24_6.json ]; do test \$(date +%s) -lt 1797228910 || exit 1; sleep 10; done; test \$(date +%s) -lt 1797228910; sed -e 's/0,15,10,6/0,15/' -e 's/1.25\*R/18/' -e 's/tlong_/tedge_/' resume.py >edge.py; CUDA_VISIBLE_DEVICES=3 END=1797229380 python3 edge.py >edge.log 2>&1"
ssh cloudml "cd $d; tar czf - tedge_* edge.py" |tar xzf -
