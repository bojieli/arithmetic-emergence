import base64,subprocess,json
from pathlib import Path
name='1.75_1_0.125_1_1_3001.out'
code='train=True\ntables={}\nnames='+repr([name])+'\n'+Path('remote.py').read_text()
cmd='cd /dev/shm/ae1392 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
tables,out=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd]))
assert out[name][0]==json.loads((Path('../../round1392/frozen/results/cloudml')/name).read_text())['sha256']
assert len(tables)==4
Path('tables.json').write_text(json.dumps(tables))
print(out[name][1])
