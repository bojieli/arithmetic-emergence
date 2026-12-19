import numpy as np
def read(f):return np.genfromtxt(f,delimiter=',',names=True,dtype=None,usecols=(0,1,2,10,11,12) if 'traces' in f else None,encoding='utf8')
for file,law in [('flat','orig'),('flat','rev'),('linear','linear')]:
    a=read(file+'_traces.csv')
    s=read(file+'_scores.csv')
    for dt in (.1,.05):
        b=a[(a['rule']==law)&(a['dt']==dt)]
        c=s[(s['rule']==law)&(s['dt']==dt)]
        print(law,dt,'max E err',max(c['energy_err']),'median S,IPR changes',np.median(c['Sdiff']),np.median(c['iprdiff']))
        for k in range(3):
            v=b['harmonic'+str(k)].reshape(8,84)/.001
            print('sector',k,'initial median',np.median(v[:,0]),'late median',np.median(v[:,60:81].mean(1)),'maximum excursion',abs(v[:,:81]-v[:,0:1]).max())
