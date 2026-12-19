#!/bin/sh
set -eu
cd "$(dirname "$0")"
verify() {
 if command -v sha256sum >/dev/null; then sha256sum -c "$@"; else shasum -a 256 -c "$@"; fi
}
verify protocol.sha256 source.sha256 follow.sha256 broad.sha256 reverse.sha256 heavy.sha256 analysis.sha256
if [ "${1:-}" = --fresh ];then
 sh run.sh primary
 sh early.sh >early.txt
 sh follow.sh
 sh broad.sh 2>broad.log
 sh reverse.sh 2>reverse.log
 sh heavy.sh 2>heavy.log
else
 verify archive.sha256
fi
python3 -B score.py >score.txt
python3 -B compare.py >compare.txt
python3 -B verify.py
