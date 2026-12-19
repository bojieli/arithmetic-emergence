set -eu
shasum -a 256 -c frozen.sha256 || exit 1
date >launch.log
sh send.sh cloudml 1 all .05 650 &
sh send.sh cloudml3 1 all .05 651 4 all .05 652 6 all .05 653 &
sh send.sh cloudml4 0 all .05 654 2 all .05 655 &
wait
