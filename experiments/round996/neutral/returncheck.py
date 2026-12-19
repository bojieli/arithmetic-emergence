from forecast import *
z=np.arange(961)
print('R998 means over 880:960 and slopes, mean age rates scalar only')
def rep(x):
 s=slice(880,961)
 a=cum(x,z,initial=0)
 return np.r_[1e6*np.mean(x[s]),1e6*np.mean(a[s]),1e6*np.polyfit(z[s],a[s],1)[0],1e6*a[-1]]
def monitor(y):
 m=y.mean(axis=2)
 p=y[:,5].reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 print('position 0',rep(m[:,5]))
 print('±offset 1,2,4,8,16 symmetrized age',np.array([rep(.5*(m[:,5-j]+m[:,5+j]))[1] for j in range(1,6)]))
 print('W2 late RMS',1e6*np.mean(abs(p[880:])**2)**.5)
 g=-(8*(m[:,7]-m[:,3])-(m[:,8]-m[:,2]))/24*c
 v=cum(g,z,initial=0)
 x=cum(v,z,initial=0)
 print('impulse 350,550,750,960; position at 450/960',v[[350,550,750,960]],x[[450,960]])
if __name__=='__main__':
 a,b=[np.fromfile(f'998{law}.dat').reshape(961,13,125) for law in ['plus','minus']]
 for name,y in [('plus',a),('minus',b),('odd',.5*(a-b)),('even',.5*(a+b))]:
    print(name);monitor(y)
