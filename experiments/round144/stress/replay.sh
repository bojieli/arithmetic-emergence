#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 lattice.sha256
for f in scalar lattice causal;do python3 -B "$f.py";done
shasum -a 256 -c output.sha256
