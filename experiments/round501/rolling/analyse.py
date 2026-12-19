import glob,numpy as np
from scipy.interpolate import CubicSpline
windows=[(10,50),(50,90),(100,200),(200,300)]
def compare(t,signal,res):
    output=[]
    for a,b in windows:
        i,j=[round(x/.2) for x in (a,b)]
        output.append((res[j]-res[i])/(signal[j]-signal[i]))
    return np.array(output)
def line(tag,x):
    print(tag,*['%.5g'%v for v in x])
for family in ['pure','mixed','weak']:
    for f in sorted(glob.glob(family+'_*_0.npz')):
        d=np.load(f);t=d['t']
        vals=[]
        for key in ['Z','z']:
            Z=d[key]; signal=t**2/2*(Z[:,1]/Z[:,0]).imag
            num=(Z[:,2]/Z[:,0]).imag
            vals.extend(compare(t,signal,num-signal))
        line(f,vals+[max(d['err'][500:1501]/d['nr'][500:1501])])
    pref=family+'_1_0.025_pde_'
    d=np.load(pref+'0.npz')
    T=d['t']
    for H in [.001,.0005,.00025,.000125]:
        pair=[np.load(pref+str(sign*H)+'.npz') for sign in [1,-1]]
        t=pair[0]['t']
        phase=lambda u:np.unwrap(np.angle(u[:,0]))
        ref=CubicSpline(T,phase(d['Z']))
        pm=np.array([phase(y['Z']) for y in pair])
        ans=np.array([ref(t+sign*.5*H*t**2) for sign in [1,-1]])
        odd=(ans[0]-ans[1])/2
        diff=pm-ans
        err=(diff[0]-diff[1])/2
        even=diff.mean(0)
        line(family+' '+str(H),np.r_[compare(t,odd,err),compare(t,odd,even),err[450],err[-1]])
