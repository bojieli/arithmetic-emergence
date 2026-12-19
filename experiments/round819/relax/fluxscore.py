from score import *
evaluate('fluxpaths.txt','flux.txt')
a=np.genfromtxt('flux.txt',names=True)
print('scale accepted increases anyincrease gap distinct Wrms allMax allpass')
for m in np.unique(a['mode']):
 r=a[(a['mode']==m)&(a['sweeps']==100)]
 print(int(m),*[np.median(r[x]) for x in ['accepted','increases']],np.sum(r['increases']>0),*[np.median(r[x]) for x in ['gap','distinct','Wrms','allMax']],np.sum(r['allMax']<.01))
 if m==99:assert not np.any(r['increases'])
