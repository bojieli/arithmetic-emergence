from pathlib import Path
import base64,subprocess,json
f=next(Path('../../round1684/delay/results/1664/cloudml').glob('*4401.out'))
code=f'names={[f.name]!r}\n'+Path('remote.py').read_text().replace('u=a[:,i]','u=a[:,2]').replace('rows[i]', 'rows[2]').replace("rows[2]['pre']","0.")
cmd='cd /dev/shm/ae1664 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
digest,data=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd]))[f.name]
assert digest==json.loads((Path('../../round1664/standing/results/cloudml')/f.name).read_text())['sha256']
for site,i,w,l,ok,err,late in data:
 if i or w!=12:continue
 prev=next(r[-1] for r in json.loads(f.read_text()) if r[:4]==[site,11,w,l])
 print(site,l,max(err),max(prev))
