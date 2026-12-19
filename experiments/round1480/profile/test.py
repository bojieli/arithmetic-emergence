from score import *
import subprocess,tempfile
p=next((source/'results/cloudml').glob('*_3301.out'))
old=json.loads(p.read_text())
code=f'names={[p.name]!r}\n'+Path('remote.py').read_text()
cmd='cd /dev/shm/ae1434 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
digest,x,y=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd],timeout=150))[p.name]
assert digest==old['sha256']
with tempfile.TemporaryDirectory() as tmp:
 f=Path(tmp)/p.name
 f.write_bytes(base64.b64decode(x))
 f.with_suffix('.json').write_text(json.dumps(y))
 for code in range(3):
  a=evaluate(f,old['rows'],code)
  for r in a:
   row,=[z for z in csv.DictReader(open('../../round1478/scaled/summary.csv')) if int(z['seed'])==3301 and float(z['eps'])==r['eps']]
   assert abs(float(row['blindGap'])-r['localGap'])<1e-10
   assert abs(float(row['blindRate'])-r['localRate'])<1e-10
   assert (r['integrated']==r['local'])==(code==1)
  print(code,a[-1]['integrated']/a[-1]['local'])
