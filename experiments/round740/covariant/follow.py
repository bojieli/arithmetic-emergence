from score import *
import sys
sys.path.insert(0,'../../round735/local')
env={}
exec(Path('../../round727/flying/score.py').read_text().split('def read(z):')[0],env)
def local(z,f):
    return np.lib.stride_tricks.sliding_window_view(z,31,axis=0)@env['filt'] if f else z[15:66]
def peak(u):
    i=500
    for _ in range(80):
        step=np.argmax(abs(u[0,i-1:i+2]))-1
        if step==0:break
        i+=step
    points=[]
    for y in u:
        j=np.arange(-6,7)
        w=y[i+j]
        a,b,_=np.polyfit(j,np.log(abs(w)**2),2)
        r=-b/(2*a)
        if a>=0 or abs(r)>6:return None
        points.append((i+r-500)*.32)
        i+=int(np.rint(r))
    return np.array(points)
def center(u):
    return np.unwrap(np.angle((abs(u)**2)@np.exp(2j*np.pi*(np.arange(1000)-500)/1000)))*320/(2*np.pi)
def phase(u,pos):
    q=2*np.pi*np.fft.fftfreq(1000,.32)
    return np.unwrap(np.angle(np.mean(np.fft.fft(u,axis=1)*np.exp(1j*np.outer(pos+160,q)),axis=1)))
with open('follow.csv','w') as f:
    out=csv.writer(f);out.writerow('k kind filter target speed max_drift ratio_common ratio_matched'.split())
    for k in [1,2]:
        rest,ref=read(str(k)+'_rest')
        for kind in ['boost','naive','noscalar']:
            _,d=read(str(k)+'_'+kind)
            for filt in [False,True]:
                z=local(d[:,:,0]+1j*d[:,:,1],filt)
                r=local(ref[:,:,0]+1j*ref[:,:,1],filt)
                zp=np.unwrap(np.angle(r[:,500]))
                for dest,pos in [('path',t[15:66]*v),('centroid',center(z)),('peak',peak(z))]:
                    if pos is None:print(k,kind,filt,dest,'peak fit failed');continue
                    phase_b=phase(z,pos)
                    f0=phase_b[49]-phase_b[1]
                    matched=CubicSpline(t[15:66],zp,extrapolate=False)(t[[16,64]]*rho)
                    # Early matched age falls before the first filtered reference window.
                    if not filt:
                        matched=CubicSpline(rest[:,0],np.unwrap(np.angle(project(rest[:,1:4]))))(t[[16,64]]*rho)
                    else:
                        tr=np.r_[-rest[:0:-1,0],rest[:,0]]
                        zr=np.r_[np.conj(project(rest[:0:-1,1:4])),project(rest[:,1:4])]
                        tau=t[[16,64]]*rho
                        arr=CubicSpline(tr,zr)(tau[:,None]+1.024*np.arange(-15,16))
                        matched=np.angle(arr@env["filt"])
                        raw=CubicSpline(rest[:,0],np.unwrap(np.angle(project(rest[:,1:4]))))(tau)
                        matched+=2*np.pi*np.rint((raw-matched)/(2*np.pi))
                    out.writerow([k,kind,filt,dest,(pos[49]-pos[1])/(48*1.024),max(abs(pos-v*t[15:66])),f0/(zp[49]-zp[1]),rho*f0/np.diff(matched)[0]])
