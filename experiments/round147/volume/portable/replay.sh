#!/bin/sh
set -eu
case "${1:-scores}" in
scores) python3 run.py ;;
fresh)
  python3 free.py 0 1
  python3 ball.py 0 1
  python3 cuda.py
  python3 run.py --local
  ;;
*) exit 2 ;;
esac
