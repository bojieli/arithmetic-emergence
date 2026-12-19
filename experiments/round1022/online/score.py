from online import *
import csv
def measure(group,data,b,seed,peak):
    for key in ['dense','random','coherent','5','10']:
        if key not in data:
            assert key=='10'; continue
        ix=indices(len(b),key,seed)
        v=data[key]
        assert len(v)==len(ix)
        e=(v-b[ix,None])/peak*100
        rms=lambda x:np.mean(x*x,axis=0)**.5
        active=(ix>=200)&(ix<=1600)
        cols=[rms(e),np.percentile(abs(e),99,axis=0),rms(e)*peak/rms(b[ix]),rms(e[active]),abs(e).max(0),rms(e[ix>=1850])]
        for j,row in enumerate(zip(*cols)):yield (*group,key,j,*row)
def produce():
    t=np.arange(2185)
    wav=drive(t)[1]*E
    free=np.load('empty.npy')
    print('nominal free discrepancies RMS p99 max percent peak',np.mean(((wav-free)/E*100)**2)**.5,*np.percentile(abs((wav-free)/E*100),[99,100]))
    for q in 'lmp':
        for s in [1,-1]:
            z=np.load(f'chirp_{q}_{s}.npz')
            for name,v in [('chirp',wav),('free',free)]:
                yield from measure((name,'loaded',q,s),z,v*s,1022,E)
    root=Path('../../round1008/joint')
    for q in 'lp':
        for hold in ['loaded','stripped']:
            full=np.load(root/f'{hold}_{q}_0.0625.npz')
            half=np.load(root/f'half_{hold}_{q}_0.0625.npz')
            a=full['0.0']
            for s in [1.,-1.,.5,-.5]:
                z=(full if abs(s)==1 else half)[str(s)]
                ans=sets(q,a,z,1023)
                b=np.load(root/'drive.npz')['b'][t]*E*s
                yield from measure(('R1008' if abs(s)==1 else 'half',hold,q,s),ans,b,1023,E*abs(s))
if __name__=='__main__':
    rows=list(produce())
    with open('all.csv','w') as f:
        w=csv.writer(f);w.writerow('case hold q sign schedule method nrms p99 rel active max late'.split());w.writerows(rows)
    print('method order fit, current, mean, index, rate')
    print('per-case worst RMS fit current mean index rate | worst fit p99, relative RMS, active RMS, max error, residual after 1850, all percentages')
    for family,h in sorted(set(r[:2]for r in rows)):
        for key in ['dense','random','coherent','5','10']:
            z=np.array([r[6:]for r in rows if r[:2]==(family,h)and r[4]==key])
            if not len(z):continue
            z=z.reshape(-1,5,6)
            print(family,h,key,z[:,:,0].max(0).round(4),z[:,0,1:].max(0).round(4))
