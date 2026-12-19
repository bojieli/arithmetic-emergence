#!/bin/sh
set -eu
case "${1:-scores}" in
  scores)
    (cd release && sh replay.sh scores)
    (cd checks && sh replay.sh scores)
    (cd registration && python3 verify.py)
    (cd wired && python3 verify.py)
    (cd coupled && sh replay.sh scores)
    ;;
  noise)
    (cd checks && sh replay.sh noise)
    (cd coupled && sh replay.sh noise)
    ;;
  all)
    python3 run.py free
    python3 transport.py
    python3 run.py
    python3 audit.py
    cd local
    python3 inspect_local.py free
    python3 scores.py fine finebox direct finedirect
    python3 phasecheck.py free fine direct finedirect
    python3 variation.py ideal free direct active
    python3 covector.py free direct active
    python3 noise.py free active
    python3 register.py free direct active
    python3 certificate.py free direct active
    python3 causal.py free direct active
    python3 pathscore.py free direct active
    python3 audit.py free direct active
    python3 figure.py
    ;;
  *)
    echo "Use scores, noise or all" >&2
    exit 1
    ;;
esac
