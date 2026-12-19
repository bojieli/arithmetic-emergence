set -eu
cd "$(dirname "$0")"
(
cd ../round307/long
shasum -a 256 -c protocol.sha256 score.sha256 data.sha256
python3 -B run.py
python3 -B summarize.py
shasum -a 256 -c data.sha256
echo "PASS phase"
)
(cd ../round307/clock/portable; sh replay.sh scores; echo "PASS clocks")
sh ../round316/stencil/replay.sh
echo "PASS stencil"
sh orient/replay.sh
echo "PASS orientations"
sh ../round315/window/replay.sh
echo "PASS detector"
