from online import *
from quadfn import agefn
root=Path('../../round1008/joint')
def records(q,hold):
    a=np.load(root/f'{hold}_{q}_0.0625.npz')
    h=np.load(root/'drive.npz')
    r=ref(a['0.0'])
    for s in (1,-1):
        z=a[str(float(s))]
        vals=[]
        for name in ['dense','random','coherent','5']:
            ix=indices(len(z),name,1023)
            A=local(z[ix],r)[0]
            b=online(q,z[ix],r)[:,0]
            vals.append(agefn(A,b,s*E*h['b'][ix],s*E*h['h'][ix],ix))
        yield np.array(vals)
def rms(a):return np.mean(a*a,axis=0)**.5
def summary(label,series):
    print(label,'n',len(series),'columns raw elapsed, online elapsed, oracle elapsed, supplied-time integral error, inferred point increment error, raw point error')
    print('rows RMS late, final, active, late-minus-post, path maximum',rms(series).round(3))
    print('max late, final',abs(series[:,:2]).max(0).round(3),'pass counts late and final within 100',np.sum(abs(series[:,:2])<100,axis=0))
if __name__=='__main__':
    for hold in ['loaded','stripped','chirp']:
        qs='lmp' if hold=='chirp' else 'lp'
        if hold!='chirp':
            arr=np.stack([row for q in qs for row in records(q,hold)])
            noise=np.stack([np.load(f'quad_{hold}_{q}_{s}.npy')for q in qs for s in [1,-1]])
            for i,n in enumerate([0,1.e-6,1.e-5,1.e-4]):
                summary(hold+' fractional '+str(n),np.concatenate(noise[:,i]))
        else:
            arr=np.stack([np.load(f'quad_chirp_{q}_{s}.npy')for q in qs for s in [1,-1]])
        print(hold,'dense per sign late and final',arr[:,0,:2,:3].round(4))
        for j,k in enumerate(['dense','random','coherent','5']):summary(hold+' '+k,arr[:,j])
