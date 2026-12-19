from controls import *
def compare(source,q,d,site,fn):
    root=Path('../../round'+dict(m='920/swap',p='928/matrix')[source])
    _,cal=table(site,'project','ellipse')
    ids=np.arange(1081);windows=[(720,900),(900,1072)]
    v=[]
    for key in ['l',q]:
        tag=('w' if key=='l' else key)+source
        a=np.load(root/f'uniform_{tag}{d}_.04_1080_2.npy')[:,site]
        assert a.shape==(1081,125)
        v.append(scored(ids,emit(a,key,cal,fn),cal['l'][1][:,0],windows))
    gap=v[1]-v[0]
    tag=q+source if source=='p' else 'mixed'
    y=np.load(root/f'forecast_{tag}_{d}_1.0_0.125.npz')['x'][:,0]
    pred=np.array([np.polyfit(ids[l:h+1],(y[1]-y[0])[l:h+1],1)[0]*1e6 for l,h in windows])
    result=np.c_[gap[:,0],gap-pred[:,None]]
    print(site,fn.__module__,tag,d,'raw less-return corrected-less-return',np.round(result,5))
    return result
def pairs():
    for site in [1,0]:
        for fn in [coeff,V.coeff]:
            data=[]
            for s,q in [('m','m'),('p','m'),('p','p')]:
                for d in [240,300]:
                    try:data.append((q,compare(s,q,d,site,fn)))
                    except FileNotFoundError as exc:print('pending',exc)
            for label in ['m','p','mp']:
                vals=[z for q,z in data if q in label]
                if vals:
                    a,b,c=np.mean(np.array(vals)**2,(0,1))**.5
                    print(site,fn.__module__,label,'cases',len(vals),'RMS',a,b,c,'combined pass',label=='mp' and len(vals)==6 and c<min(b/2,10))
if __name__=='__main__':
    import sys
    if sys.argv[1]=='triple':
        try:triple_test()
        except FileNotFoundError as exc:print('pending',exc)
    elif sys.argv[1]=='pairs':pairs()
    else:raise ValueError(sys.argv[1])
