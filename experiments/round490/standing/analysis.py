from score import *
def block(y,a,b):
    z=y[(y[:,0]>=a)&(y[:,0]<b)]
    assert len(z)==(b-a)//10
    return z
def stats(z):
    q=z[:,7:12].sum(axis=0)
    lo=z[:,12:17].sum(axis=0)
    return tuple([z[:,1].max(),z[:,4].mean()/E,z[:,5].mean()/E,z[:,6].mean()/E,q[0]/q.sum(),q[2:4].sum()/q.sum(),lo[0]/q[0],lo[2:4].sum()/q[2:4].sum()])
for name in ['stand','ell001','ell01','ell05','rotate','native','odd','strong','w','y2','rotatehalf','neutral','neutralhalf','neutral01','neutral05','neutralR','neutralfine','neutralLong','neutralHalfLong','neutralE','neutralFineLong','neutralHalfStep']:
    f=Path('data/'+name+'.txt')
    if not f.exists():continue
    y=read(f);t=int(y[-1,0])
    if t<20000:continue
    print(name)
    for start in [0,10000,20000,30000,40000]:
        if start+10000>t:continue
        z=block(y,start,start+10000)
        sl=np.polyfit(z[:,0],np.log(z[:,1]),1)[0]
        print(start,'slope %.5g'%sl,' '.join('%.5g'%v for v in stats(z)))
for k in ['stand','rotate']:
    base=read('data/'+k+'.txt')
    for test in ['base','h','dt','far']:
        cand=k if test=='base' else (k if k=='rotate' else '')+test
        f=Path('data/'+cand+'.txt')
        if not f.exists():continue
        y=read(f)
        if y[-1,0]<20000:continue
        print(cand,'last2000 t20k',' '.join('%.6g'%v for v in stats(block(y,18000,20000))))
for a,b,ratio in [('stand','strong',1e-3),('rotate','rotatehalf',2),('neutral','neutralhalf',2)]:
    if not Path('data/'+b+'.txt').exists():continue
    ya=read('data/'+a+'.txt');yb=read('data/'+b+'.txt')
    for t in [20000,30000,40000,50000]:
        if min(ya[-1,0],yb[-1,0])<t:continue
        qa=block(ya,t-2000,t);qb=block(yb,t-2000,t)
        print('ratio',a,b,t,'%.6g'%(qa[:,1].max()/(qb[:,1].max()*ratio)))
