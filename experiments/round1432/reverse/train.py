import base64,subprocess,json
from pathlib import Path
name='1.75_0.5_0.0625_1_1_145.out'
code='gains='+Path('gains.json').read_text()+chr(10)+'train=True\ntables={}\nnames='+repr([name])+'\n'+Path('remote.py').read_text()
cmd='cd /dev/shm/ae1343 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
tables,out=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd]))
assert out[name][0]==json.loads((Path('../../round1343/twice/results/cloudml')/name).read_text())['sha256']
assert len(tables)==2
Path('tables.json').write_text(json.dumps(tables))
print(out[name][1])
