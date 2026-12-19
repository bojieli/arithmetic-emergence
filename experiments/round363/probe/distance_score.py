from compare import *
j=[]
for d in (24,32,40):
 b,I=readings(f'D{d}_1');t,_=readings(f'D{d}_0')
 n=min(len(b),len(t));t=t[:n];v=(t>=d+12)&(t<=d+24)
 lag=b[:n]-t; coeff=lag[v]/(t[v]-d);ratio=coeff*4*np.pi*d/I[1]
 print(d,v.sum(),min(lag[v]),max(lag[v]),np.median(coeff),np.median(ratio),min(ratio),max(ratio))
 j.append(np.median(coeff))
print('log slope',np.polyfit(np.log([24,32,40]),np.log(j),1)[0])
