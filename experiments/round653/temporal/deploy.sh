set -eu
shasum -a 256 -c frozen.sha256
date >launch.log
sh send.sh cloudml 3 all .025 650 &
sh send.sh cloudml2 1 all .025 651 5 all .025 652 &
sh send.sh cloudml3 3 all .025 653 &
sh send.sh cloudml4 7 all .025 654 &
sh send.sh cloudml5 0 all .025 655 &
wait
