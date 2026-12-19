from analyze import *
ref={tuple(j):z for j,z in json.loads(Path('../../round140/imprint/power.json').read_text())}
for k,r in enumerate(D[:13]):
 a,b,g,L,amp,p=jobs[k]
 old=ref[8,1,a,b,1,1,g,120,.15,1]
 dist=max(abs(x[4]-y[4])for x,y in zip(r,old))
 contrast=max(abs(abs(I(x,i))/x[i+2]-y[i])for x,y in zip(r,old)for i in [10,15,20])
 energy=max(abs(x[i+2]-y[i+2])for x,y in zip(r,old)for i in [10,15,20])
 n=0
 for x,y in zip(r,old):
  for i in [10,15,20]:
   z=3*round(y[i+1]/delta)%5 if y[i]>1e-12 and y[i+2]>=1e-6 and y[i+3]>1e-6 else 5
   n+=z!=answer(x,i,True)
 print('archive',k,dist,contrast,energy,n)
for k in range(1,6):
 r=D[k];t=events(r)[2]
 print('late',k,min(r[-1][6:8]),min(x[14]for x in r[341:]),sum(d!=5 and max(x[14:25:5])<=1e-6 for d,x in zip(t[341:],r[341:])),max(abs(x[4])for x in r))
for off in (10,25):
 print('omissions',off,max(abs(I(x,i))/x[i+2]for k in [0,*range(6,13)]for x in D[k]for i in range(off,off+15,5)))
 print('weakest',off,min(max(min(abs(I(x,i))/x[i+2]for i in range(off,off+15,5))for x in r[260:341])for r in D[1:6]))
for k in (3,14,15,16):
 print('phase',k,'ref',Counter(events(D[k],10,True)[2]),'raw',Counter(events(D[k])[2]))
for k in range(1,6):
 j=next(t for t,z in enumerate(events(D[k])[2])if z!=5)
 print('read',k,j,D[k][j][6:8],D[k][500][6:8],allres[k]['drift'])
for k in [0,*range(6,13)]:
 for t,x in enumerate(D[k]):
  for i in range(25,40,5):
   if abs(I(x,i))/x[i+2]>1e-12:print('fixed',k,t,i,abs(I(x,i))/x[i+2],x[i+2],answer(x,i))
