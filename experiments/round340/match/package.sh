#!/bin/bash
set -eu
cd "$(dirname "$0")"/../..
zip -qr supplement-340.zip round340/match round250/stress/{core,eig}.py round304/ward/*.py round316/stencil/{stencil.py,report.md} round331/local/law.py round335/radiation/{moving,emit}.py round341/signed.tar.gz round338/continuum.tar.gz round336/bandwidth.tar.gz -x '*__pycache__*'
