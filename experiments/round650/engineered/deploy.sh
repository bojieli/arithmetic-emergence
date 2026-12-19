set -eu
echo '0c29db7d2aa8f31b0b144c39c642e9f971113a2752d40292da58fe205d8b3c80  predictions.txt'|shasum -a 256 -c -
cmp zero.bin ../../round629/boundary/mixed_0.bin
date >launch.log
sh send.sh cloudml2 6 even .05 cancel &
sh send.sh cloudml3 0 full .05 cancel 5 full .05 boost &
sh send.sh cloudml4 6 even .05 boost &
wait
