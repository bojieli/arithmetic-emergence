set -eu
sh send.sh cloudml3 2 pair1a 6 pair3a 0 pair4a &
sh send.sh cloudml4 1 pair1b 2 pair2a 6 pair3b 0 pair4b 3 pair6a 4 pair6b &
sh send.sh cloudml5 3 pair2b &
sh send.sh cloudml 0 pair5a 2 pair5b &
wait
