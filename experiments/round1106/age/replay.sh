#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -c freeze.sha256
py=../../round408/clocks/.venv/bin/python
"$py" age.py >results.txt
"$py" bound.py >bounds.log
"$py" nesting.py >nesting.log
"$py" audit.py >audit.txt
cat audit.txt
"$py" all_windows.py >windows.txt
"$py" offset.py >offset.txt
"$py" check_cover.py >checked.txt
shasum -c transfer.sha256
"$py" transfer.py >transfer.log
shasum -c strain.sha256
"$py" strain.py >strain.log
