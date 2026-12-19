from theory import *
def stats(a,t):
 w=list(map(abs,a));return dict(n=len(w),maximum=max(w),fails=sum(z>=t for z in w))
def main():
 x=json.loads(Path('predictions.json').read_text());y=json.loads(Path('observations.json').read_text())
 a={(r['n'],r['b'],r['eta'],r['T'],r['law'],r['r'],r['m']):r for r in x['rows']}
 direct=[]
 assert len(y)==len(list(controls()))
 for (n,b,eta,T,law,m,amp),z in zip(controls(),y):
  r=a[n,b,eta,T,law,0,m];direct.append((z-r['measured'])/r['vac'])
 checks=dict(direct=stats(direct,.00005),step=x['step'],identical=max(abs(r['measured']-a[n,2,z,T,l,h,m]['measured']) for (n,b,z,T,l,h,m),r in a.items() if n==1))
 gaps=[]
 def shift(n,b,z,T,l,m):return a[n,b,z,T,l,0,m]['measured']-a[n,b,0.,T,l,0,m]['measured']
 for (n,b,z,T,l,h,m),r in a.items():
  if z<=0 or h or m!=2:continue
  u,v=[(4*shift(n,b,t,T,l,2)-shift(n,b,t,T,l,4))/3 for t in (z,-z)]
  gaps.append(dict(n=n,b=b,eta=z,T=T,law=l,observed=[u,v],pred=r['gap'],even=.5*(u+v),odd=.5*(u-v)))
 summary={}
 for b in (4,2):
  v=[r for r in x['rows'] if r['n']==512 and r['b']==b]
  w=[r for r in gaps if r['n']==512 and r['b']==b]
  summary[str(b)]=dict(omega=stats((r['error'] for r in v),.002),gap=stats((q-r['pred'] for r in w for q in r['observed']),.0005),odd=max(abs(r['odd']) for r in w),large=[r['even'] for r in w if r['eta']==.4 and r['T']==0],linear=stats(((r['measured']-r['lin'])/r['vac'] for r in v if r['m']==0 and abs(r['eta'])==.4),.001))
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,gaps=gaps,direct=direct),indent=2)+'\n')
if __name__=='__main__':main()
