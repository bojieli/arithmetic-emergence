#!/bin/sh
set -eu
cd "$(dirname "$0")"/..
zip -q -r supplement-331.zip round331/local round331/charged round331/package.sh round331/README.md round250/stress/core.py round250/stress/eig.py round304/ward/*.py round315/window/{cone,verify_cone}.py round316/stencil/stencil.py round317/orient/{orient,predict}.py -x '*__pycache__*'
