from score895 import *
def run():
    out=[]
    for tag in ['full','three','half']:
        files=[f'../../round840/source/{s}_{q}200_.04_720_2' for q,s in [('l','full'),('ww',tag),('m','full'),('mw',tag)]]
        arr=[np.load(f+'.npy')for f in files]
        text=np.array([np.loadtxt(f+'.txt').reshape(721,2,3,10)[:,0,1,6] for f in files])
        tracked=np.array([detector(a[:,1],'charged')for a in arr])
        err=max(abs(tracked-text).ravel())
        if tag=='full':err=max(err,max(abs(tracked-streams('uniform','txt')).ravel()))
        print(tag,'verify',err)
        assert err<1e-8
        w,a,m,b=text
        age=lambda x,y:CubicSpline(x,t,extrapolate=False)(y)
        target=1e6*(age(m,b)-age(w,a))
        scale=1e6/(phases(ref.t)[0,-1]/1080)
        for method in ['charged','oriented']:
            p=np.array([detector(a[:,0],method) for a in arr])
            for n in [0,1,-3]:
                z,v=analyze(p,n)
                obs=z*scale
                row=compare_rows('uniform',obs,target,n)
                replay=streams('replay',method)
                comp=compare_rows('replay',analyze(replay,n)[0]*scale,obs,n)
                out.append(dict(tag=tag,method=method,n=n,**row))
                print(tag,method,n,'rates',np.round([row['y'+str(i)]for i in range(4)],3),'R36',np.round([row['ref'+str(i)]for i in range(4)],3),'RMS',round(row['rms'],2),'maxerr',round(row['maxerr'],3),'alarm',np.round(v[np.array([380,480,560,720])+min(n,0)]*1e6,2))
                if tag=='full':
                    print('matched replay RMS',round(comp['rms'],2),'delta',np.round([comp[f'y{i}']-comp[f'ref{i}']for i in range(4)],3))
    store('rerun.csv',out)
if __name__=='__main__':run()
