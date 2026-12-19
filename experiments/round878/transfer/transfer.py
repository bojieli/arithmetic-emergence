import sys,csv
from pathlib import Path
sys.path.insert(0,'../../round871/events')
import confirm as c
from assess import S,L
import numpy as np
base=Path('../../round867/profiles')
def get(k,g):
    if k=='W': return orig('.48',g)
    p=base/k/S.prefix('.48',g)
    a=np.loadtxt(str(p)+'.txt')
    b=S.open_bank(str(p)+'.bank.npy')
    assert b.shape==(241,125,721)
    assert np.max(abs(S.vol.sample(b,a[:,1])-a[:,2:127]))<1e-7
    return a,b
orig=c.get
def omega(k):
    if k=='W':
        return S.U/np.sqrt(c.H0)
    d=np.loadtxt('../../round813/transfer/'+k+'/balanced_0_.02_0_240.txt')
    assert np.array_equal(d[:,0],np.arange(241))
    q=L.ticks(d[:,2:127])[:,1]
    w=np.polyfit(d[40:201,0],q[40:201],1)[0]
    h=S.regress(S.series(d[:,1],d[:,2:127]),40)['w']
    print('rest',k,'positionMax',max(abs(d[:,1])),'learned',w,'Hilbert',h,'H0',(S.U/w)**2)
    return w
def main():
    c.keys=['W','mixed','pure'];c.get=get
    refs={k:(S.U/omega(k))**2 for k in c.keys}
    c.main()
    rows=list(csv.DictReader(open('confirm.csv')))
    axis=list(csv.DictReader(open('../../round871/events/confirm.csv')))
    assert [z for z in axis if z['k']=='.48']==[dict(z,k='.48') for z in rows if z['k']=='W']
    print('W scores identical')
    scores=[]
    for k,ref in refs.items():
        obs=[c.local(get(k,g)[1],np.arange(241)) for g in ['0','.0003','-.0003']]
        assert not sum(r for _,r in obs)
        for how in ['paired','passage']:
            dense=c.estimate([p for p,_ in obs],2,10,8,how)
            print('dense',k,how,dense,'err own',-dense['A']/(ref+2*dense['s']**2)-1)
        for cap in ['5','7']:
            for how in ['paired','passage','independent']:
                sub=[z for z in rows if (z['k'],z['cap'],z['how'])==(k,cap,how)]
                a,s,h,eW=np.array([[float(z[t]) for t in ['A','s','H','err']] for z in sub]).T
                e=-a/(ref+2*s*s)-1
                eh=h/ref-1
                lo,med,hi=np.nanpercentile(e*100,[5,50,95])
                scores.append(dict(profile=k,gap=cap,how=how,n=len(sub),valid=sum(np.isfinite(e)),Href=ref,Hmedian=np.nanmedian(h),smedian=np.nanmedian(s),Amedian=np.nanmedian(a),lo=lo,med=med,hi=hi,passA=sum(abs(e)<.02),passH=sum(abs(eh)<.02),medW=np.nanmedian(eW)*100,passW=sum(abs(eW)<.02)))
    c.write('summary.csv',scores)
if __name__=='__main__':main()
