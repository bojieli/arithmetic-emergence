import sys
sys.path.insert(0,'../../round996/neutral')
from forecast import *
def measure(root,tag):
    a,b=[np.fromfile(root+'998'+s+'.dat').reshape(961,13,125) for s in ['plus','minus']]
    pos,v,y=trajectory(True)
    def calc(z,path):
        m=z.mean(2); t=np.arange(961)
        j=interp(m[:,:11],path*pos)
        u=(1+j)*np.sqrt(1-(path*v)**2)-1
        impulse=-c*cum((8*(m[:,7]-m[:,3])-(m[:,8]-m[:,2]))/24,initial=0)
        age=cum(u,initial=0)
        r=z[:,5]-m[:,5,None]
        w2=r.reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
        rms=lambda s:np.sqrt(np.mean(abs(s)**2))*1e6
        return np.array([1e6*age[880:].mean(),1e6*np.polyfit(t[880:],age[880:],1)[0],1e6*age[-1],impulse[350],impulse[960],rms(r[800:]),rms(w2[880:]),rms(np.diff(r[800:],n=2,axis=0)),rms(r[390:511])])
    print(tag)
    for j in [0,1]:
        m,n=calc(a,j),calc(b,-j)
        print('path',j)
        print('plus ',m)
        print('minus',n)
        print('odd',.5*(m[:5]-n[:5]))
        print('even',.5*(m[:5]+n[:5]))
    return a,b
np.set_printoptions(precision=9,linewidth=200)
print('age mean, slope, endpoint, impulse 350/960, charged RMS at 800+, k2 880+, charged second diff 800+, charged 390–510')
for root,tag in [('../../round996/neutral/','series'),('../../round1003/screen/','screened'),('','projected')]:
 a,b=measure(root,tag)
for tag,x in [('plus',a),('minus',b)]:
    m=x.mean(2)
    print(tag,'residual instantaneous late age vs position, std diff2 scalar')
    print(np.mean(cum(m,axis=0,initial=0)[880:],axis=0)*1e6,np.std(np.diff(m[800:,5],n=2))*1e6)
