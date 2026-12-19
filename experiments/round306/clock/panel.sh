#!/bin/sh
set -eu
python3 scorepanel.py "$@"
python3 derivatives.py "$@"
python3 compare.py "$@"
python3 bundle.py "$@"
