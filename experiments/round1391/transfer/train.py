from pathlib import Path
import base64,subprocess,json
f,=Path('../../round1343/twice/results').glob('*/1.75_1_0.125_1_1_145.out')
src='train=True\ngains={}\nnames='+repr([f.name])+'\n'+Path('remote.py').read_text()
cmd='cd /dev/shm/ae1343 && echo '+base64.b64encode(src.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
g,out=json.loads(subprocess.check_output(['mier-connect','ssh',f.parent.name,'--',cmd]))
assert out[f.name][0]==json.loads(f.read_text())['sha256'] and len(g)==2
Path('gains.json').write_text(json.dumps(g))
print(g)
