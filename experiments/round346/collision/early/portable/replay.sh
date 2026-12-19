#!/bin/sh
set -eu
python3 check.py
cd early
python3 evaluate.py
python3 odd.py
