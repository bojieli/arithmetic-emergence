import pathlib,subprocess,json,base64
from pathlib import Path
f=next(Path('../../round1676/late/results/cloudml').glob('*_4401.out'))
def run(script):
 code='names='+repr([f.name])+'\n'+Path(script+'.py').read_text()
 cmd='cd /dev/shm/ae1676 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 digest,rows=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd]))[f.name]
 assert digest==json.loads(f.read_text())['sha256']
 Path(script+'.json').write_text(json.dumps(rows))
 return rows
print([(x['site'],x['E'],x['max'],x['steps']) for x in run('fit')])
