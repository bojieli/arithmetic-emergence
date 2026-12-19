import sys
sys.path.insert(0,'../../round554/projection')
from invert import *
def dipole(reader,k='opposite'):
    vec=[]
    if reader==empirical:
        assert k=='opposite'
        for j in J:
            f=np.load(f'../../round547/compact/data/w_b_260_{j}_opp_2_0.05_1100.npz')
            vec.append(f['fixed_64_1'][:,:2]/f['fixed_64_0'][:,:2])
        y=[float(v['centered']) for v in csv.DictReader(open('../../round547/compact/timing.csv')) if int(v['R'])==88]
    else:
        for j in range(5):
            prefix='../../round550/tide/mixed' if k=='i1' else '../../round547/tide/'+k
            z=np.load(f'{prefix}_{j}.npz')['s'][400:1081,:2]
            vec.append(z[:,:,1]/z[:,:,0])
        y=projected(k)[1]
    return np.stack(vec,axis=-1),np.array(y)
class Dual(Calibration):
    def __init__(self,reader):
        super().__init__(reader)
        d,y=dipole(reader)
        self.odd=harmonic(d)
        self.D=y.mean()-self.c.mean()
    def estimate(self,s,d,y):
        u=self.est(s,y)
        v=np.conj(np.vdot(self.odd,harmonic(d))/np.vdot(self.odd,self.odd))
        for k,t,w in [('shape',u['shape'],v),('timing',u['timing'],0)]:
            bias=self.bias(t)+self.D*abs(w)**2
            print(k,'L',t-w,'R',t+w,'bias',bias,'mean',self.c.mean()+bias)
if __name__=='__main__':
    f=np.load('../compact/blind.npz')
    assert f['s'].shape==f['d'].shape==(681,2,5) and abs(f['y'].mean())<1e-6
    for reader in [empirical,projected]:
        print(reader.__name__)
        Dual(reader).estimate(f['s'],f['d'],f['y'])
