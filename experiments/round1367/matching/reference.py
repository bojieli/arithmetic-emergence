from pathlib import Path
import json,base64,subprocess
for f in Path('../../round1357/long/results').glob('*/*_158.out'):
 code='names='+repr([f.name])+'\n'+Path('remote.py').read_text().replace("r['charge0']","float(a[0,i,4])").replace("r['initial']","float(a[0,i,0])")
 cmd='cd /dev/shm/ae1357 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 digest,rows=json.loads(subprocess.check_output(['mier-connect','ssh',f.parent.name,'--',cmd],timeout=120))[f.name]
 assert digest==json.loads(f.read_text())['sha256']
 for r in rows:
  r['pct']=100
  print(r['h'],r['dt'],r['eps'],r['end'],r['ordinary'],r['peak'],r['coherence'],r['near'])
 Path('control_'+f.name+'.json').write_text(json.dumps(rows))
