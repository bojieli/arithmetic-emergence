from launch import *
import statistics
def stats(a):
 v=list(map(abs,a));return dict(n=len(v),maximum=max(v),rms=sqrt(statistics.mean(y*y for y in v)))
def main():
 x=json.loads(Path('predictions.json').read_text());lines=Path('observations.txt').read_text().splitlines();assert len(lines)==len(jobs())==96
 rows=[];peak=[]
 def add(n,L,T,t,g,eta,obs):
  r=next(z for z in x if (z['n'],z['L'],z['T'],z['t'],z['g'])==(n,L,T,t,abs(g)))
  rows.append(dict(n=n,L=L,T=T,t=t,g=g,eta=eta,obs=pair(obs),residual={k:pair(obs-complex(*p)) for k,p in r['pred'].items()}))
 for args,line in zip(jobs(),lines):
  n,law,T,L,g,eta=args[:6]
  z=list(map(float,line.split()));assert len(z)==19;peak.append(z[0])
  if z[0]>=1:continue
  _,_,u,v=setup(n,L)[1]
  for j,t in enumerate([T//2,T]):
   y=z[1+9*j:10+9*j];m=5*n*t
   H=mode(complex(*y[3:5]),complex(*y[7:9]),u,v,m)
   add(n,L,T,t,g,eta,H/scale(T,t,L,g)[0])
 for z in json.loads(Path('original.json').read_text())['rows']:
  if z['n']==32 and z['gamma']==.032 and z['law']==0 and z['eta']>0:add(32,5,z['T'],z['t'],.032,z['eta'],complex(*z['H']))
 checks=dict(peak=max(peak),stopped=sum(t>=1 for t in peak))
 summary={}
 for n,L0 in [(32,True),(8,False),(16,False),(32,False)]:
  v=[z for z in rows if z['n']==n and (z['L']==5)==L0]
  u=[z for z in x if z['n']==n and (z['L']==5)==L0]
  q={k:stats(complex(*r['residual'][k]) for r in v) for k in ('-2','0','1','2','fourth')}
  q['improvement']=min(q[k]['rms']/q['2']['rms'] for k in ['-2','0','1'])
  q['terms']=[stats(complex(*r['terms'][j]) for r in u) for j in range(4)]
  q['difference']=stats(r['difference'] for r in u)
  summary['original' if L0 else str(n)]=q
 print(checks,summary['32'])
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows),indent=2)+'\n')
if __name__=='__main__':main()
