from predict_delta import *
def slope(x):
 t0=t[2000:]-5000
 return t0@x[2000:]/(t0@t0)
def data(r):return np.load(f'../../round{r}/light/readings/k1axial.npz')
def boost(d,u,n):
 b=1/np.sqrt(1-u*u)
 tc=t*(b*(1-v*u));zc=t*(b*(v-u))
 h=2/3
 j=np.clip(np.floor(tc).astype(int)-n//2+1,0,8001-n)
 idx=j[:,None]+np.arange(n)
 x=zc[:,None]/h-np.floor(t[idx]*v/h+.5)+36
 k=np.floor(x).astype(int)-n//2+1
 assert k.min()>=0 and k.max()+n<=73
 def interp(Q,tau):
  for l in range(1,n):
   f=tau[...,None]-np.arange(n-l)
   Q=((l-f)*Q[...,:-1]+f*Q[...,1:])/l
  return Q[...,0]
 arr=d['window'][idx[...,None],k[...,None]+np.arange(n)]
 return interp(interp(arr,x-k),tc-j)
def short(Y,end):
 R=scan(Y[:end+1],tau[:end+1],1000)
 sq=0.
 for i in range(2000,end+1-1119):
  j=i+1119;w=1e6*((Y[j:end+1]-Y[i])/(tau[j:end+1]-tau[i])-1);sq+=w@w
 return dict(worst=R['worst'],i=R['i'],j=R['j'],whole=1e6*((Y[end]-Y[2000])/(tau[end]-tau[2000])-1),rms=np.sqrt(sq/R['n']))
def compute(actual):
 rows=[]
 m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
 for r,ref in base.items():
  u=(profile(r,64)[3]-profile(ref,64)[3])/m
  d=data(ref);w=slope(d['direct']);w1=(w+u)/(1+w*u)
  print('r',r,'u',u,'control',w,'pred speed',w1,'delta',w1-w,'time at end',8000*(1-v*u)/np.sqrt(1-u*u))
  if actual:print('observed',slope(data(r)['direct']),'delta',slope(data(r)['direct'])-w)
  before=obs(ref)
  a,b=modeled(r,4)
  if actual:y=obs(r)
  for n in (8,12):
   assert max(abs(boost(d,0.,n)-d['nominalq']))<1e-8
   shifted=F(phase(boost(d,u,n)))-F(phase(boost(d,0.,n)))
   for model,c in [('none',0*t),('even',a-b),('odd',shifted),('both',shifted+a-b)]:
    for end in (8000,7998):
     out=tau+y-before-c if actual else before+c
     rows.append(dict(r=r,model=model,n=n,end=end,**short(out,end)))
 write('odd-errors' if actual else 'odd-forecast',rows)
if __name__=='__main__':compute('--actual' in sys.argv)
