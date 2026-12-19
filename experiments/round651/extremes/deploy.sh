set -eu
shasum -a 256 -c frozen.sha256
date >launch.log
sh send.sh cloudml 3 all .05 6838 &
sh send.sh cloudml2 1 all .05 6473 5 all .05 5495 &
sh send.sh cloudml3 3 all .05 3354 &
sh send.sh cloudml4 7 all .05 8407 &
sh send.sh cloudml5 0 all .05 3092 &
wait
