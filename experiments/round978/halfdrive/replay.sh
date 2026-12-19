set -eu
cd "$(dirname "$0")"
P=../../round417/relational/.venv/bin/python
shasum -a256 -c freeze.sha256
shasum -a256 -c future.sha256
"$P" score.py >latest.log
# Load local scorer under a distinct name because R914 imports its own score.
"$P" - <<'PY' >check.log
from pathlib import Path
exec(Path("score.py").read_text().split("if __name__")[0])
exec(Path("check.py").read_text().split("\n",1)[1])
PY
