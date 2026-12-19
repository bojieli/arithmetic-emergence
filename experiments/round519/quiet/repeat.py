from design import *
from four import multi,other,sign
import glob
from fit import fit
def diagnostics(name):
 style,w,D,v,h,dt,L,T=name[:-4].split('_')
 z=np.load(name)
 r=np.load('_'.join(['rest',w,D,'0',h,dt,L,T])+'.npz')
 t=z['t'];rel=t[-1]-2100
 a=z['cent']-z['e150']
 dip=z['peak']-z['e150']
 b=t>rel+100
 q=fit(a[::2],int(rel+100),int(t[-1]))
 dr=313 if float(w)<.4 else 394
 p=np.exp(2j*np.pi*t[b]/dr)
 print(style,w,v,dt,L,'centroid fit T amplitude R2',*(round(x,4) for x in [q[0],q[1],q[-1]]),'rms peak vs energy',round(np.std(dip[b]),4),'peak amplitude at Tprobe',round(abs(dip[b]@p)*2/len(p),4))
if __name__=='__main__':
 for d,s in [(quiet,[1]*4),(control,[1]*4),(multi,sign),(other,sign)]:
    p=np.r_[periods4,312.54,393.78]
    print(d,'even',weight(d,p),'odd',abs(np.array(s)@np.exp(2j*np.pi*np.array(d)[:,None]/p))/len(d))
 for name in sorted(glob.glob('*_80_*npz')):
    if not name.startswith('rest'):diagnostics(name)
