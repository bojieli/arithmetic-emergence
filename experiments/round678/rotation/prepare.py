from bank import *
from selectpairs import pairs
from run import m
from scipy.optimize import brentq
def make(c):
    Y=c@A;Y/=np.linalg.norm(Y)/np.sqrt(125)
    r=np.arange(801)
    field=np.stack((Y.real,m*Y.imag))[:,:,None]*np.exp(-.5*(r/70)**2)
    def energy(a):
        x,v=a*field
        b=x*(2+x)
        d=4*np.pi*r*r*(.5*(v*v+(x*r/70**2)**2)+b*(M@b)/8).mean(0)
        return (4*d[1::2].sum()+2*d[2:-1:2].sum())/3
    a=brentq(lambda q:energy(q)-14,.000001,.2)
    assert abs(energy(a)-14)<1.e-9
    noise=1e-5*np.random.default_rng(649).normal(size=(2,125,1))*np.array([1.,.4])[:,None,None]*np.exp(-r*r/288)*r
    return field*a*r+noise
if __name__=='__main__':
    C,Z=map(np.concatenate,zip(*bank()))
    with open('predictions.csv','w') as f:
        write=csv.writer(f,lineterminator='\n').writerow
        write(['case','index','quartic','overlap','gradient','drive','bare','second',*[f'{q}{j}' for j in range(5) for q in ('re','im')]])
        for i,(p,q) in enumerate(pairs(Z),1):
            v=Z[q]-Z[p]
            assert v[0]>.09 and v[1]>.09 and abs(v[2])<.035 and v[3]<-.0015 and v[4]<-.03 and v[5]<-2
            for name,k in zip('ab',[p,q]):
                tag=f'pair{i}{name}'
                c=C[k]
                assert np.max(abs(Z[k]-calculate(c)))<1.e-9
                X=make(c)
                with open(tag+'_1e-05.bin','wb') as out:
                    idx.tofile(out);w.tofile(out);X.tofile(out)
                write([tag,k,*Z[k],*c.copy().view(float)])
