set -eu
cd "$(dirname "$0")"
sh ../round301/replay.sh
for study in ../round304/source ../round304/ward angle; do
 sh "$study/replay.sh"
 echo "PASS $study"
done
