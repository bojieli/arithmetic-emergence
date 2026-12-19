set -eu
case "$1" in
cloudml4) n=8; offset=0;;
cloudml5) n=4; offset=8;;
*) exit 1;;
esac
scp score.py start.sh clock.py driver.sh native_0.38798_4.npz native_0.3894_4.npz native_0.394591845_4.npz native_0.407_4.npz "$1":/public-tools/r488/
mier-connect ssh "$1" -- "cd /public-tools/r488; bash start.sh $n $offset"
