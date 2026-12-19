from integrate import *
def pooled():
    idx=np.arange(1081)
    windows=[(720,900),(900,1072)]
    for site in [0,1]:
        _,cal=table(site,'project','ellipse')
        for fn in [coeff,V.coeff]:
            out=[]
            for d in [200,240,300]:
                v=[]
                for q in 'lm':
                    a=np.load(f'../../round902/roundtrip/uniform_{"ww" if q=="l" else "mw"}{d}_.04_1080_2.npy')[:,site]
                    v.append(emit(a,q,cal,fn))
                c=cal['l'][1][:,0]
                gap=scored(idx,v[1],c,windows)-scored(idx,v[0],c,windows)
                forecast=np.load(f'../../round911/transfer/forecast_mixed_{d}_1.0_0.125.npz')['x'][:,0]
                p=np.array([np.polyfit(idx[l:h+1],(forecast[1]-forecast[0])[l:h+1],1)[0]*1e6 for l,h in windows])
                result=np.c_[gap[:,0],gap-p[:,None]]
                out.append(result)
                print(site,fn.__module__,d,'raw less-return corrected-less-return',np.round(result,3))
            print('RMS',np.mean(np.array(out)**2,axis=(0,1))**.5)
def triple_test():
    ids=np.arange(1081);windows=[(740,900),(900,1072)]
    for site in [0,1]:
        _,cal=table(site,'project','ellipse')
        for fn in [coeff,V.coeff]:
            v=[]
            for tag in ['pair','inverse']:
                u=[]
                for q in 'lmp':
                    x=record('938/triple/'+tag,q,site,1080)
                    u.append(scored(ids,emit(x,q,cal,fn),cal['l'][1][:,0],windows))
                v.append(u)
            x=np.array(v);s=x[:,1:]-x[:,:1];o=(s[0]-s[1])/2
            print('R938',site,fn.__module__,o,'rms',*[V.rms(z) for z in [x,s,o]])
if __name__=='__main__':
    pooled()
    try:triple_test()
    except FileNotFoundError as e:print('R938 unavailable',e)
