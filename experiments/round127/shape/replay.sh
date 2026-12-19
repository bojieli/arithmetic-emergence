#!/bin/sh
set -eu
cd "$(dirname "$0")"
sh run.sh
shasum -a 256 -c output.sha256
