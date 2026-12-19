from drift import *
def confirm(A,B,v,reverse):
 w=array(v);m=len(w)//2
 x=w[:m]@A[:m];y=w[m:]@A[m:];u=-w@B
 def score(g):return val(x+g*y)+val(u)-offset(g)
 lower=min(score(0),score(1))
 assert abs(lower-v['lower'])<1.e-11
 a=sensitivity(A,w);b=sensitivity(B,w)
 return dict(lower=lower,w=v['w'],relative=a+b,at_zero=score(0),at_one=score(1))
def directcheck(key,v):
 rev,tag,sw=key.split('/')
 k=np.r_[np.arange(81)/40,np.random.default_rng(344).uniform(0,2,60)]
 def G(tag,sw):
  R=np.stack([np.r_[np.ones((1,len(k))),direct(tag,j,k)][::4] for j in (1,2)])
  return scaled(sysmat(R,k,sw,False),.5)
 A=G('01234',0);B=G(tag,int(sw))
 if rev=='1':A,B=B,A
 w=array(v)
 lo=min(val(w@scaled(A,g))+val(-w@B) for g in (0,1))
 print(key,lo,v['lower'],flush=True)
 assert lo>=v['lower']-1.e-10
 return lo
if __name__=='__main__':
 k=nodes(2,.04);t=np.arange(65)/2
 R=responses('01234',k,t,False)
 A=pre(scaled(sysmat(R,k,False,False),.5));D={}
 for j,tag in enumerate(tags):
  if tag=='01234':continue
  M=responses(tag,k,t,False)
  for sw in (0,1):
   B=pre(scaled(sysmat(M,k,sw,False),.5))
   for rev,(X,Y) in enumerate(((A,B),(B,A))):
    p=test(X,Y,0.,1.)
    D[f'{rev}/{tag}/{sw}']=confirm(X,Y,p,rev)
  if j%4==0:print(j,tag,min(v['lower'] for v in D.values()),flush=True)
 print('below',sum(v['lower']<=2e-6 for v in D.values()),sorted((v['lower'],t) for t,v in D.items())[:5],flush=True)
 for rev in ('0','1'):
  for key in sorted([q for q in D if q[0]==rev],key=lambda s:D[s]['lower'])[:3]:
   D[key]['direct']=directcheck(key,D[key])
 Path('reverse.json').write_text(json.dumps(D))
