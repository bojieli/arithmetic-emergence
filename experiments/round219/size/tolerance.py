from series import *
from statistics import median
coef=json.load(open('coeff.json'));obs,trials=json.load(open('ratios.json'))
def tolerance(rec,pr):
 L,h,u,v=rec[:4]
 m=pr[0]
 coeff=coef[str(L)];R=pr[2]
 margin=.45*min(abs(rat(coeff,m)-rat(coeff,i))for i in range(1,17)if i!=m)-abs(R-rat(coeff,m))
 a=abs(u-coeff[0][0]*h)
 return min(margin*a/(1+abs(R)+margin),a-1e-14)
for h in [.01,.1]:
 ts=[tolerance(rec,p)for rec,p,key in zip(json.load(open('records.json')),trials[len(obs):],json.load(open('keys.json')))if rec[1]==h and key[0]in ['fixed','random','extra']]
 print(h,'N, min, median',len(ts),min(ts),median(ts))
