#!/bin/bash
set -euo pipefail
d=$1
COPYFILE_DISABLE=1 tar cf - energy.py energy.sh contain.py |ssh cloudml "cd '$d/control' && tar xf - && bash energy.sh"
ssh cloudml "cat '$d/control/contain.txt'" >contain.txt
