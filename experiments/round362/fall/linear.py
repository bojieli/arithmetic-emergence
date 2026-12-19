from fall import axis,cell,predicted,product,np
th=np.arange(131072)*2*np.pi/131072
s,b=axis('L7')
l0=sum(4*w*np.sin(k*th/2)**2 for k,w in zip(s,b))
l1=sum(2*w*k*np.sin(k*th) for k,w in zip(s,b))
l2=sum(2*w*k*k*np.cos(k*th) for k,w in zip(s,b))
data={}
for line in open('field.txt'):
 h=line.split()
 if h[0]!='L7':continue
 r,j,d=h[1:4]
 w,g,k,pad=map(float,h[4:8])
 if k==1024 and pad==720:data[int(r),int(j),d,w,g]=float(h[11])
wst=0.
for law,r in product(['L7','L3','L2','L1','unit'],[1,2]):
 s,b=axis(law)
 avg=np.mean([predicted(law,r,j,'X') for j in range(5)])
 gap=sum(w*k*k for k,w in zip(s,b) if k%5)
 neutral=sum(b*s*s)
 print('law r neutral mean primitiveContribution',law,r,neutral,avg,gap)
 assert abs(neutral-avg-gap)<1.e-10
for w in [4,10,40,80,160]:
 # Exact transform of discrete Gaussian, by Poisson summation; omitted images negligible
 weight=np.exp(-2*w*w*(np.where(th>np.pi,th-2*np.pi,th))**2)
 weight/=sum(weight)
 rows=[]
 for r,j in product([1,2],range(5)):
  msq=cell(r)[0][j]
  l=l0+msq
  v=weight@((l2-l1*l1/l)*.5*(1-np.sinc(np.sqrt(l)*320/np.pi)**2))
  rows.append([v,data[r,j,'W',w,5.e-6],data[r,j,'X',w,5.e-6]])
  if w==160:
   y=(4*rows[-1][1]-data[r,j,'W',w,1.e-5])/3
   wst=max(abs(y-v),wst)
 v,gw,gx=np.array(rows).T
 print('width scalarRange maxErrW maxErrX maxXminusW',w,v.min(),v.max(),max(abs(v-gw)),max(abs(v-gx)),max(abs(gx-gw)))
print('maxErrWidth160GradientExtrapolated',wst)
assert wst<2e-5
