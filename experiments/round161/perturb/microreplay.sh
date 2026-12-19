set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import hashlib,tempfile,subprocess,sys,pathlib,json
for line in open('microtest.sha256'):
 h,name=line.split()
 assert hashlib.sha256(pathlib.Path(name).read_bytes()).hexdigest()==h
with tempfile.TemporaryDirectory() as work:
 subprocess.run([sys.executable,str(pathlib.Path('microtest.py').resolve())],cwd=work,check=True)
 assert all(q['passed'] for q in json.loads((pathlib.Path(work)/'microtest.json').read_text()))
PY
