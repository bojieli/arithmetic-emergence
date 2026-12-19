import numpy as np,sys
def score(n,source):
    old=np.genfromtxt(f'../../round830/planar/panel{n}.txt',names=True,dtype=None,encoding='utf8')
    data=np.genfromtxt(source,names=True,dtype=None,encoding='utf8')
    fields='accepts positive work gross k gap label common eq visits line mismatch branch W'.split()
    print(*fields)
    def wins(a,other,gap2='label',k='k'):
        b=a['gap']<other['gap']-1e-10;c=a['label']<other[gap2]-1e-10
        return [sum(a['k']<other[k]-1e-10),sum(b),sum(c),sum(b&c)]
    for m in np.unique(data['method']):
        z=data[data['method']==m]
        for arm in ['all','trace','strict']:
            a=z[z['arm']==arm]
            if not len(a):continue
            ref=old[(old['arm']=='trace')&(old['sweeps']==10)][:len(a)]
            assert np.max(abs(a['initial']-old[(old['arm']=='trace')&(old['sweeps']==0)]['trace'][:len(a)]))<1e-8
            print(m,arm,*[f'{np.median(a[p]):.7g}'for p in fields])
            print('  total accepted positive, wins vs R830: k gap label joint',sum(a['accepts']),sum(a['positive']),*wins(a,ref,'medianGap','trace'))
            if arm!='all':
                b=z[z['arm']=='all']
                print('  wins vs all: k gap label joint',*wins(a,b),'W improved',sum(a['W']<b['W']),'equal==1',sum(a['eq']==1))
if __name__=='__main__':score(int(sys.argv[1]),sys.argv[2])
