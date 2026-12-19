"""Score local records. Pass --fresh to reacquire the CPU trajectories."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys,subprocess,hashlib,json
from statistics import median
def py(s):subprocess.run([sys.executable,s+'.py'],check=True,stdout=subprocess.DEVNULL)
def build(tmp,name,outputs,conservative=False):
 exe=tmp+'/'+name
 subprocess.run(['c++','-O3','-ffp-contract=off','-std=c++17']+(['-DCHECK_RULE'] if conservative else [])+[name+'.cpp','-o',exe],check=True)
 for inp,out,*args in outputs:
  req=Path(inp+'.txt').read_text() if inp else ''
  r=subprocess.run([exe]+args,input=req,capture_output=True,text=True)
  if r.returncode:raise ValueError(name,r.stderr)
  Path(out+'.txt').write_text(r.stdout)
  print(out,'recomputed',flush=True)
for p in ['protocol','bounds','origin','hidden','validation','gain']:
 h,file=Path(p+'.sha256').read_text().split()
 assert hashlib.sha256(Path(file).read_bytes()).hexdigest()==h
if '--fresh' in sys.argv:
 py('cases');py('origincases')
 with TemporaryDirectory() as t:
  build(t,'heat',[('graphs','heat','1','.08'),('graphs','fine','2','.08')])
  build(t,'heat',[('graphs','check','1','.08')],True)
  build(t,'origin',[('rays','origin','1','.08')])
  build(t,'origin',[('rays','origincheck','1','.08')],True)
  build(t,'direct',[('','direct')])
  build(t,'pulsecloud',[('','cloudrecord')])
  build(t,'hidden',[('','hidden')])
for s in ['estimate','origin','hidden','validate','gain']:py(s)
def load(p):return json.loads(Path(p+'.json').read_text())
a=load('estimate');o=load('origin');v=load('validation');g=load('gain')
def stats(x):return [min(x),median(x),max(x)]
out=dict(hidden=load('hidden'),validation=v,active=[],signed=a['signed'],direct=a['direct'])
for d in [2,3,4]:
 panels=[r for r in a['graphs'] if r['name'].startswith('p'+str(d))]
 fit=[q for r in panels for q in r['clouds']]
 cond=[r for r in o if r['name'].startswith('h'+str(d))]
 hs=[q for r in cond for q in r['clouds']]
 out['active'].append(dict(dim=d,
   hull=[min(r['positive']['sharp'][0] for r in panels),max(r['positive']['sharp'][1] for r in panels)],
   tolerances=[sum(x) for x in zip(*(r['robust'] for r in panels))],
   primary=sum(round(t['primary'])==d for t in fit),secondary=sum(t['fit'][1]==d for t in fit),
   origin_n=len(hs),four=sum(r['n4'] for r in cond),three=sum(r['n3'] for r in cond),
   inferred=stats([q[1][0] for q in hs]),
   offset_error=stats([abs(q[1][1]-q[0]) for q in hs]),
   noise=[sum(x['noise'][j][0] for x in cond) for j in range(3)],
   raw_per_sample=stats([e for k,q in g.items() if k.startswith('h'+str(d)) for e in q['threshold']])))
out['compact']=[r['positive'] for r in a['graphs'] if r['name'].startswith('c')]
out['all_refinement']=max(r['refinement'] for r in a['graphs'])
out['shift']=max(abs(r['shift_error']) for g in a['graphs'] for r in g['clouds'])
out['budget']=list(map(max,zip(*(r['budget'] for r in g.values()))))
print('classified',sum(x['primary'] for x in out['active']),sum(x['secondary'] for x in out['active']),sum(x['four'] for x in out['active']))
Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
