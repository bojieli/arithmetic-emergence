#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c protocol.sha256
for tag in async916 merged projection validate strict intrinsic refine;do
   case "$tag" in
      async916) dest=initial ;;
      validate) dest=validation ;;
      *) dest=$tag ;;
   esac
   "$P" -B "$tag.py" > "$dest.txt"
done
