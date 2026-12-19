#!/bin/bash
set -euo pipefail
# Use only with GPU3 already reserved. Stops on any failed independent comparison.
python3 gpu.py b7 b8
python3 run.py 7 8
python3 gpu.py z0 z1
python3 run.py 7 8 0 1
python3 gpu.py a0 a1
python3 run.py 7 8 0 1
python3 gpu.py z9
python3 run.py 7 8 0 1 9
python3 gpu.py a9
python3 run.py
