from merged import *
def projected(y):
    z=y.reshape(-1,25,5)@(np.exp(4j*np.pi*np.arange(5)/5)/5)
    return np.unwrap(np.angle(z@z[0].conj()))
def anchored(ids):
    return [np.array([projected(y[i,0]) for k in 'lm' for y in [samples('isolated',k),raw(j,k)[0]]]) for j,i in enumerate(ids)]
def main():
    f,r=data();targets=contrast(slopes(t,f[:,1])),contrast(slopes(t,r))
    rng=np.random.default_rng(916)
    for name in ['odd','even','five','block2']:
        data0=[]
        for j in range(30 if name.startswith('block') else 1):
            ids=grid(name,rng)
            p=anchored(ids)
            data0.append((ids,p))
        for mode in ['map']:
            for n in [4,8,12,16]:
                s=[scoremap(ids,p,targets,n,mode)for ids,p in data0]
                print(name,mode,n,sum(u['timeOK']for u in s),np.round(np.median([[q[k]for k in ['time','timeR','phase','phaseR','timeR36']]for q in s],axis=0),4))
if __name__=='__main__':main()
