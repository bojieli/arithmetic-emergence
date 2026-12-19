#!/bin/sh
set -eu
python3 verify.py
python3 gauge.py
python3 ambiguity.py
