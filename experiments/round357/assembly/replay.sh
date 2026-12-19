#!/bin/sh
set -eu
cd "$(dirname "$0")"
verify() {
 if command -v sha256sum >/dev/null; then sha256sum -c "$@"; else shasum -a 256 -c "$@"; fi
}
verify protocol.sha256 mix.sha256 analysis.sha256
if [ "${1:-}" = --fresh ];then
 sh run.sh 2>run.log
 sh mix.sh
else
 verify archive.sha256
fi
python3 -B score.py >summary.txt
python3 -B mixscore.py >mix.txt
cat summary.txt mix.txt
