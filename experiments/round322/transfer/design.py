from solve import *
from scipy.special import roots_hermitenorm
def spectrum(tag):
 u,v=eig(tag,np.array([0]),np.array([0]),1,1)
 return alpha*K0*u.reshape(5,5,5),v.reshape(5,5,5)
def trace(tag,order=80):
 z,w=roots_hermitenorm(order)
 g=w*z*z/math.sqrt(2*np.pi)
 a,p=spectrum(tag);a=a.ravel();p=p.ravel()
 o,q=spectrum('00000');o=o[:,0].ravel();q=5*q[:,0].ravel()
 f=a[:,None,None]+o[:,None]+(c*z/18)**2
 wt=p[:,None,None]*q[:,None]*g
 return np.array([(wt*np.cos(t*np.sqrt(f))).sum() for t in times])
if __name__=='__main__':
 curves={tag:trace(tag) for tag in tags}
 ref=r['ref']
 alt={tag:float(np.max(abs(v-curves[ref]))) for tag,v in curves.items() if tag!=ref}
 print('nearest',min((v,k) for k,v in alt.items()),'error',max(np.max(abs(trace(k,120)-curves[k])) for k in tags))
 Path('design.json').write_text(json.dumps(dict(alt=alt,threshold=min(alt.values())/2),indent=1))
