import sys
sys.path.insert(0,'../../round561/projection')
from once import *
def load(k):
    q=np.load(k+'_0.npz')
    w=q['s'][400:1081,:2]
    return (w[:,:,2]/w[:,:,0])[:,:,None],q['net'][1:2],(w[:,:,1]/w[:,:,0])[:,:,None]
class Transfer(Once):
    def __init__(self):
        self.z,self.c,_=load('cut')
        p,P,_=load('mirror')
        m,M,_=load('minus')
        _,I,_=load('ii')
        _,O,self.d=load('opp')
        self.template=(p-m)/2
        self.qj=(P+M)/2-self.c
        self.byj=I-self.c-self.qj
        self.Dj=O-self.c
        self.L=(P-M)/2
if __name__=='__main__':
    f=np.load('../compact/blind.npz')
    assert f['s'].shape==f['d'].shape==(681,2,5)
    for k,c in [('cpu280',Transfer()),('cpu260',Once(projected)),('axial260',Once(empirical))]:
        for i in range(5):
            for mode,kw in [('full',{}),('real',dict(real=True)),('inner',dict(r=0)),('outer',dict(r=1))]:
                print(k,i,mode,*c.run(f['s'][:,:,i],f['d'][:,:,i],**kw))
