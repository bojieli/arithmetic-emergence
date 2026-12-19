from bridge import *
# At L=125, h=.02, all optical branches are gapped from spatial excitations.
def allcurves(tab,h=.02):
    low=tab.min()*4*np.sin(np.pi/len(tab))**2/h**2
    assert low>mass.max()
    def speed(v):
        mu=(v[:,0]@M@v[:,0])
        return np.sqrt(np.linalg.eigvalsh(operator(tab,h,mu,v)))
    speeds=np.concatenate([speed(v)for v in Vblocks])
    return np.array([speeds[0],speeds.min(),speeds.max(),np.max(abs(speeds/speeds[0]-1)),np.sqrt(np.mean((speeds/speeds[0]-1)**2))])
print('label c0 min max maxRel rmsRel')
print('tour',*allcurves(tour),flush=True)
paths=np.loadtxt('bridges125.txt',int)
out=[]
for j,path in enumerate(paths[:8]):
    v=allcurves(T[path])
    out.append(v)
    print(j,*v,flush=True)
print('median',*np.median(out,axis=0))
