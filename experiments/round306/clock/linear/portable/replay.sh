#!/bin/sh
set -eu
python3 check.py files
python3 run.py
python3 acoustic.py
python3 tapered.py
python3 decompose.py
python3 check.py results
