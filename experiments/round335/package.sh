#!/bin/bash
set -eu
cd "$(dirname "$0")"/..
zip -qr supplement-335.zip round335/{README.md,package.sh,radiation,congruence} round250/stress/{core,eig}.py round304/ward/*.py round316/stencil/stencil.py round331/local/{law.py,report.md} -x '*__pycache__*'
