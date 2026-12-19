set -eu
sh send.sh cloudml 0 orbit1a 2 orbit1b &
sh send.sh cloudml2 0 orbit4a &
sh send.sh cloudml3 0 orbit4b &
sh send.sh cloudml4 0 pair6a &
sh send.sh cloudml5 3 pair6b &
wait
