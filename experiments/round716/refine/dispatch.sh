set -eu
sh send.sh cloudml 0 orbit1a 1 orbit1b &
sh send.sh cloudml2 0 orbit4a 1 orbit4b &
sh send.sh cloudml5 2 pair6a 3 pair6b &
wait
