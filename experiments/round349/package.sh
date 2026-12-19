#!/bin/bash
set -eu
cd "$(dirname "$0")"/..
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
zip -qr "$d"/supplement.zip round349/{causal,binding,clock,README.md,package.sh,check.sh} round344/{full,radiation,dimension,audit} round340/match round335/radiation/{moving,emit}.py round331/local/law.py round316/stencil/{stencil.py,report.md} round304/ward/*.py round250/stress/{core,eig}.py round346/{dimension,matter,kick} round352/{dimension,kickreverse,reversal,maintenance,disorder,hierarchy,lifetime} round351/transverse.tar.gz round209/moving/clock.cu -x '*__pycache__*' '*launch.py' '*launch.sha256' '*.pyc'
mv "$d"/supplement.zip supplement-349.zip
