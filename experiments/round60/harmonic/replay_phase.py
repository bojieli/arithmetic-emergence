from run import *
def trajectory():
 prior=load('first_rest.txt')
 w=math.sqrt(1.3+.25*l2)
 a,b=cmath.exp(-.2j*w),1+0j
 x=[]
 for r in prior[4][0]:
  x.append(.004*b)
  a,b=b,2*b-a+.04*(-1.1-.25*l2+.1*math.log(max(1.e-100,r[4]**2)))*b
 rate=slope(phase(list(map(cmath.phase,x[300:]))))
 assert abs(rate-tangent(prior[4][0],l2))<1e-12
 return x,rate
def main():
 verify('replay_phase')
 z,rest=trajectory();out=[]
 for item in json.loads(Path('predictions.json').read_text()):
  s,d,v=item['nominal'],item['axis'],item['v']
  path=Path(f'late{s}_{d}.txt')
  if not path.exists():continue
  data=load(path)
  for name,scale in [('projected',predict(rest,v,d,False)/rest),('p',item['p']),('prior',predict(rest,v,d,False,chi1)/rest)]:
   h=[interp(z,(300+j)*scale) for j in range(601)]
   for R,x in data.items():
    out.append(dict(s=s,d=d,R=R,method=name,scale=scale,score=decision(x,h,.0004)))
 end='results.json' if len(out)==180 else 'partial.json'
 Path('phase_'+end).write_text(json.dumps(out,indent=2)+'\n')
 for name in ['projected','p','prior']:
  for wider in [False,True]:
   q=[x['score'] for x in out if x['method']==name and (not wider or x['R']>=6)]
   print(name,wider,len(q),sum(all(x['sparse']) for x in q),sum(x['late']==121 for x in q),sum(x['late'] for x in q)/(121*len(q)))
if __name__=='__main__':main()
