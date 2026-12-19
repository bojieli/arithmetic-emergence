from run import *
import launch,sys
def configurations():
 out=[]
 for c in cases()[:18]:
  out.append(dict(c,i=len(out)+100,group=f"r{c['r']}"))
 for name,mods in [('near',dict(bx=40)),('mid',dict(bx=90)),('far',dict(bx=120)),('larger',dict(m=600,ramp=1200)),('fast',dict(ramp=32)),('slow',dict(ramp=2000)),('phase',dict(hold=164))]:
  for j in [0,10,-10]:
   c=dict(cases()[0],group=name,i=len(out)+100,j=j,**mods)
   out.append(c)
 return out
def score_tangent(c,d,e):
 t=estimate(c,d,e)
 metrics={k:x for k,x in t['observables'].items() if k.startswith(('A','fixed','moving'))}
 def whole(q):return [complex(*s[3:5]) for s in q]
 a=phase(whole(d));b=phase(whole(e))
 metrics['smooth_end']=a[-1]-b[-1]
 metrics['smooth_slope']=slope([x-y for x,y in zip(a,b)])
 metrics['smooth_peak']=max(abs(x-y) for x,y in zip(a,b))
 return dict(case=c,metrics=metrics,action_variation=t['checks']['action_variation'],min_amp=t['checks']['min_amp'])
def combine(data):
 out=[]
 for name in dict.fromkeys(r['case']['group'] for r in data):
  for j in (1,10):
   selected=[p for p in data if p['case']['group']==name and abs(p['case']['j'])==j]
   if len(selected)!=(4 if name in ['r1','r2'] else 2):continue
   vals={}
   for k in selected[0]['metrics']:
    def avg(sign):return mean(p['metrics'][k]*(copysign(1,p['case']['bx']) if k.startswith('Ax') else 1) for p in selected if p['case']['j']==sign*j)
    vals[k]=dict(odd=.5*(avg(1)-avg(-1)),even=.5*(avg(1)+avg(-1)))
   out.append(dict(group=name,j=j,metrics=vals))
 return out
def main():
 for line in Path('tangent.sha256').read_text().splitlines():
  h,p=line.split();assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
 launch.remote=launch.remote.replace(Path('force.cu').read_text(),Path('tangent.cu').read_text())
 data=[]
 for c in configurations():
  if '--generate' in sys.argv:launch.run(c)
  if not Path("raw%d.txt"%c['i']).exists():continue
  v=load(c['i'])
  if not c['j']:ref=v
  data.append(score_tangent(c,v,ref))
 a=combine(data)
 for g in a:
  t=g['metrics']
  print(g['group'],g['j'],*[f"{t[q][k]:.6g}" for q in ['Ax_bend','fixed_end','smooth_end'] for k in ['odd','even']])
 out='tangent.json' if len(data)==len(configurations()) else 'partial_tangent.json'
 Path(out).write_text(json.dumps(dict(data=data,groups=a),indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
