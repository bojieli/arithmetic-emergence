set -eu
cd "$(dirname "$0")"
for study in echo transport front ../round299/select ../round299/mixed; do
 sh "$study/replay.sh"
 echo "PASS $study"
done
