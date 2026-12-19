#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 tangent.sha256 follow.sha256
for f in rotating tangent onset radial full; do python3 -B "$f.py"; done
shasum -a 256 -c output.sha256
