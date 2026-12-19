from intensity import *
from develop import samples
import json
def fields(n,k,lmax=6):
    return np.stack([np.stack(scalar(angular(n,k,j),lmax)) for j in J],axis=-1)
class Unknown(Once):
    def __init__(self):
        super().__init__(empirical)
        p,m=fields(540,'mirror'),fields(544,'minus')
        self.z=fields(540,'cut')[0]
        self.template=(p-m)[0]/2
        self.d=fields(547,'opp')[1]
    def analyze(self,s,d):
        dist=[np.linalg.norm(filter_t(s-self.z[:,:,i],(-.9,-.7))) for i in range(5)]
        return np.argmin(dist),min(dist)/np.partition(dist,1)[1]
if __name__=='__main__':
    c=Unknown()
    for (n,(_,_,L,R)) in zip([554,558],samples()):
        w=fields(n,'blind')
        for j in range(5):
            s,d=w[:,:,:,j]
            i,ratio=c.analyze(s,d)
            l,r,b,y=c.run(s,d,i)
            print(n,j,i,ratio,abs(l-L),abs(r-R))
