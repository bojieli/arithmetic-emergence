from launch import *
def stats(a,t):
 v=list(map(abs,a));return dict(n=len(v),maximum=max(v),fails=sum(y>=t for y in v))
def main():
 x=json.loads(Path('predictions.json').read_text());lines=Path('observations.txt').read_text().splitlines();assert len(lines)==len(jobs())
 rows=[];peak=[]
 for args,line in zip(jobs(),lines):
  n,law,T,gamma,eta=args[:5];s=gamma/g
  z=list(map(float,line.split()));assert len(z)==19;peak.append(z[0])
  if z[0]>=1:continue
  (_,_,a,b),(_,_,u,v)=setup(n,law)
  for j,t in enumerate([T//2,T]):
   y=z[1+9*j:10+9*j];m=5*n*t
   A=mode(complex(*y[1:3]),complex(*y[5:7]),a,b,m)/eta
   H=mode(complex(*y[3:5]),complex(*y[7:9]),u,v,m)
   q=next(w for w in x if (w['n'],w['law'],w['T'],w['t'])==(n,law,T,t))
   b0,h0,p0=q['scale']
   B=y[0]/b0;h=H/h0;phase=A.imag/p0
   discrete=[abs(B-s*q['B']/b0),abs(h-s*complex(*q['H'])/h0),abs(phase-s*s*q['phase']/p0)]
   c1=s*(1-law);smooth=[abs(B-c1),abs(h-1j*c1),abs(phase-c1*c1)]
   rows.append(dict(n=n,law=law,T=T,t=t,gamma=gamma,eta=eta,B=B,H=[h.real,h.imag],phase=phase,discrete=discrete,smooth=smooth))
 v=[r for r in rows if r['n']==32 and r['gamma']]
 pair=[]
 for r in v:
  if r['eta']<0:continue
  y=next(w for w in v if w['eta']==-r['eta'] and all(w[k]==r[k] for k in ('t','law','gamma')))
  pair.extend([abs(r['B']-y['B']),abs(complex(*r['H'])-complex(*y['H'])),abs(r['phase']-y['phase'])])
 checks=dict(peak=max(peak),stopped=sum(t>=1 for t in peak),even=stats(pair,.001),zero=stats((q for r in rows if r['gamma']==0 for q in r['smooth']),.001))
 summary={}
 for k,t in [('discrete',[.02,.02,.05]),('smooth',[.02,.1,.1])]:
  summary[k]=[stats([r[k][i] for r in v],tol) for i,tol in enumerate(t)]
 summary['blend_mean']=stats((r['B'] for r in v if r['law']),.005)
 summary['ratio']=stats((r['harmonic']/r['meanpart'] for r in x if r['T']==r['t'] and r['law']==0 and r['n']==32),.1)
 for n in (32,256):
  a=[[],[],[]]
  for r in x:
   if r['n']!=n:continue
   B,H,P=r['scale'];q=1-r['law']
   for j,y in enumerate([r['B']/B-q,complex(*r['H'])/H-1j*q,r['phase']/P-q]):a[j].append(y)
  summary['recurrence'+str(n)]=[stats(y,t) for y,t in zip(a,[.02,.1,.1])]
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows),indent=2)+'\n')
if __name__=='__main__':main()
