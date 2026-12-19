set -eu
ssh cloudml2 'cd /tmp/matched373.92tpl5vN; while ! test -s t1_12_250_31_2.json || test "$(nvidia-smi -i 0 --query-gpu=memory.used --format=csv,noheader,nounits)" -gt 100; do test $(date +%s) -lt 1797228960 || exit 1; sleep 8; done; sleep 5; test "$(nvidia-smi -i 0 --query-gpu=memory.used --format=csv,noheader,nounits)" -le 100'
bash remote.sh 0
