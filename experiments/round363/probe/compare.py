from score import *
def high(y,h):
 t=[]
 for i in np.where((y[:-1]<0)&(y[1:]>=0))[0]:
  j=min(len(y)-6,max(i-2,0))
  w=np.arange(6)+j-i
  p=np.polynomial.Polynomial.fit(w,y[j:j+6],5,domain=[-3,3],window=[-3,3])
  a=0;b=1
  for _ in range(51):
   m=.5*(a+b)
   if p(m)<0:a=m
   else:b=m
  t.append((i+.5*(a+b))*h)
 return np.array(t)
def readings(k):
 x,i,p,c=load(k)
 z=np.argmax(p[0]);w=x[:,z]-x[:,(-z)%5]
 return high(w,c['h']),i
pairs=[('main','reverse','off'),('half','halfminus','off'),('quarter','quarterminus','off'),('double','doubleminus','off'),('large','largeminus','largeoff'),('fine','fineminus','fineoff'),('ultra','ultraminus','ultraoff'),('T','Tminus','Toff'),('Tfine','Tfineminus','Tfineoff')]
if __name__=='__main__':
 o={}
 source,info,_,c=load('source')
 field=source[:,:5].mean(axis=1)
 integrated=np.cumsum(np.r_[0.,-.5*(field[1:]+field[:-1])*c['h']])
 for k,m,f in pairs:
  if any(not Path(key+'.npz').exists() for key in (k,m,f)):continue
  b,i=readings(k);a,_=readings(m);t,_=readings(f)
  n=min(len(b),len(a),len(t));assert n==len(t[t<=48])or n>len(t[t<=48])
  b=b[:n]-t[:n];a=a[:n]-t[:n];t=t[:n];even=(a+b)/2;odd=(b-a)/2
  pred=i[1]*np.maximum(0.,t-24)/(4*np.pi*24)
  use=(t>=36)&(t<=48)
  local=np.interp(t,c['h']*np.arange(len(field)),integrated)
  mat=np.stack([t,b,a,even,odd,pred,local],axis=1)
  o[k]=mat.tolist()
  print(k,n,sum(use),*['%.8g'%v for v in [i[2]/i[0]-1,min(b[use]),min(a[use]),min(even[use]),max(even[use]),np.median(even[use]/pred[use]),min(even[use]/pred[use]),max(even[use]/pred[use]),np.median(even[use]/local[use]),max(abs(even[t<=12]))]])
  if k=='main':
   for x in mat[use]:print('  ',*['%.9g'%v for v in x])
 for k,m,f in pairs[1:]:
  if k not in o:continue
  x=np.array(o[k]);idx=(x[:,0]>=36)&(x[:,0]<=48)
  v=x[idx];u=np.array(o['main']);u=u[(u[:,0]>=36)&(u[:,0]<=48)]
  print('check',k,v[:,3]/v[:,5], 'main',u[:,3]/u[:,5])
 Path('follow.json').write_text(json.dumps(o,indent=2))
