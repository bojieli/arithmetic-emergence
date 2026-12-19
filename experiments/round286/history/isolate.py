from exact import *
def full(N,mag,gap):
 geom=geometry(N,mag)
 plus=init(N,geom,1);minus=init(N,geom,-1)
 if gap==4:
  for state,s in ((plus,1),(minus,-1)):
   q=state[2];p=5*(10*N+1)
   q[p:p+5]=[D(0)]*5
   q[p+15:p+20]=[s*A]*5
 for t in range(N+1):
  assert plus[0]==minus[0]
  prev=plus[2]
  plus,inv=step(plus,geom,t)
  minus,_=step(minus,geom,t)
 diff=sum(b-a for a,b in zip(plus[0],minus[0]))
 target=D(0);terms={}
 for span,k in [(1,D('.8')*K),(4,D('.2')*K)]:
  value=D(0)
  for offset in range(span-gap+1):
   for x in range(5):
    i=5*(5*N-offset)+x;j=i+5*span
    value+=r*gamma*k*prev[i]*prev[j]*(inv[i]**3+inv[j]**3)
  target+=value;terms[str(span)]=str(value)
 if gap==4:
  a=25*N
  isolated=r*gamma*D('.2')*K*A*A*(r*H)**(2*N)*sum(inv[a+x+y]**3 for y in [0,20] for x in range(5))
  assert abs(isolated/target-1)<D('1e-100')
 err=abs(diff/target-1)
 print(N,mag,gap,float(diff),float(err),flush=True)
 assert err<D('1e-34')
 return dict(obs=str(diff),target=str(target),relative=str(err),terms=terms)
if __name__=='__main__':
 result={}
 for N in [1,4,8,16,32]:
  for m in [0,1]:
   for g in [1,4]:result[f'{N}/{m}/{g}']=full(N,m,g)
 Path('isolated.json').write_text(json.dumps(result,indent=1))
