from calc import *
def check(tag):
 d,R=1,8
 n=2*R*d*5
 L=2*R
 t=4
 i=np.arange(n)
 w=np.cos(np.pi*i/n)**12
 q=(w*(i%5==0))[:,None,None,None]*(w*(i%5==0))[None,:,None,None]*w[None,None,:,None]*(np.arange(5)==0)[None,None,None,:]
 p=q.copy();f=np.array(list(map(int,tag)))[i%5]
 j=np.arange(n)[:,None];z=np.arange(5)[None,:]
 result=[]
 for k in range(5*d*t+2):
  g=(a if k%4 in (0,3) else b)
  S=np.roll(q,1,0)+np.roll(q,-1,0)+np.roll(q,1,2)+np.roll(q,-1,2)
  for s in (1,-1):
   S+=np.roll(q.transpose(0,3,1,2)[j,(z+s*f[:,None])%5].transpose(0,2,3,1),-s,axis=1)
  T=sum(np.roll(q,k,x) for x in range(3) for k in (5,-5))
  p,q=q,(g-.24*(1+K0))*q-p+.04*(K0*S+T)
  if k+1>=5*d*t-2:result.append(q[0,0,0,0])
 expected=calc(tag,R,d,tt=[t])[str(t)]
 err=max(abs(np.array(result)-expected))
 print(tag,'direct',result,expected,err)
 assert err<1.e-11
 return float(err)
if __name__=='__main__':
 checks={tag:check(tag) for tag in ['01234','00131','00000']}
 uniform={}
 for tag in ['01234','00010','00000']:
  B,P=eig(tag,np.array([0]),np.array([0]),1,1)
  v=max(abs((np.cos(t*np.sqrt(B*alpha*K0))*P).sum()-r['values'][tag][str(t)]) for t in times)
  print(tag,'uniform',v);assert v<1.e-11
  uniform[tag]=v
 pad={}
 for tag in ['01234','00011','01144','01414','00000']:
  for R in (20,40,80):
   for d in (0,16):
    small=calc(tag,R,d)
    big=calc(tag,R,d,True)
    err=float(np.max(abs(np.array(list(small.values()))-np.array(list(big.values())))))
    pad[f'{tag}/{R}/{d}']=dict(error=err,values=big)
    print('padded',tag,R,d,err)
 raw={}
 for R in (20,40,80):
  for d in (0,4,16,64):
   raw[f'{R}/{d}']={tag:calc(tag,R,d) for tag in tags}
   print('done',R,d,flush=True)
 Path('results.json').write_text(json.dumps(dict(direct=checks,uniform=uniform,pad=pad,raw=raw)))
