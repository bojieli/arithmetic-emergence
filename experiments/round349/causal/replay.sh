#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 flux.sha256
for test in order winding flux; do
 python3 -B "$test.py" > "$test.checked"
 diff "$test.txt" "$test.checked"
 rm "$test.checked"
done
