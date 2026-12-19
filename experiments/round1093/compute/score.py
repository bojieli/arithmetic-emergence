from runner import *
import csv
from scipy.special import ndtr
from scipy.stats import spearmanr
Y=sign.prod(1)
def load(s):
    return np.concatenate([np.load(f'{k}_{s}.npy')for k in range(6)])[:,:,:,0,16:]
def fit(x,s=.002):
    a=x.reshape(-1,x.shape[-1])
    center=a.mean(0)
    a=a-center
    w=np.linalg.solve(a.T@a/len(a)+s*s*np.eye(a.shape[1]),a.T@np.tile(Y,len(a)//4)/len(a))
    return center,w
def test(x,det,s=.002):
    center,w=det
    if np.linalg.norm(w)<1e-9:return np.zeros(x.shape[0])+.5
    return ndtr((x-center)@w*Y/(s*np.linalg.norm(w))).mean(-1)
def score(x,s=.002,n=24):
    return test(x[n:],fit(x[:n],s),s)
if __name__=='__main__':
    main,linear,missing,fine=map(load,['main','linear','missing','fine'])
    shared=fit(main[np.arange(48)%8<4,:24])
    families=np.load('media.npz')['families']
    with open('scenarios.csv','w')as f,open('scores.csv','w')as g:
        wc=csv.writer(f);wc.writerow(['id','scene','acc'])
        writer=csv.writer(g)
        writer.writerow('id family acc shared linear missing fine coarse6 maxFineDiff lowNoise halfNoise doubleNoise worst xorNorm linearNorm missingNorm'.split())
        cross=lambda x:np.linalg.norm(np.mean(x*Y[None,:,None],axis=1),axis=1).mean()
        for j,x in enumerate(main):
            a=score(x)
            for k,u in enumerate(a):wc.writerow([j,k+24,u])
            ff=test(fine[j],fit(x[:24]))
            row=[j,families[j//8],a.mean(),test(x[24:],shared).mean(),score(linear[j],n=6).mean(),score(missing[j],n=6).mean(),ff.mean(),a[:6].mean(),abs(ff-a[:6]).max(),*[score(x,s).mean()for s in [.0005,.001,.004]],min(a),cross(x[24:]),cross(linear[j]),cross(missing[j])]
            writer.writerow(row)
    r=np.genfromtxt('scores.csv',names=True,delimiter=',',dtype=None,encoding='utf-8')
    gap=np.genfromtxt('speed.csv',names=True,delimiter=',',dtype=None,encoding='utf-8')
    print('group gaplo gaphi acc min max count shared linear missing maxDiff low half double xor')
    for j,name in enumerate(families):
        m=r[j*8:j*8+8];g=gap[j*8:j*8+8]
        print(name,*np.round([g['gaplo'].min(),g['gaphi'].max(),m['acc'].mean(),m['acc'].min(),m['acc'].max(),sum(m['acc']>=.9),m['shared'].mean(),m['linear'].mean(),m['missing'].mean(),m['maxFineDiff'].max(),*[m[f].mean()for f in ['lowNoise','halfNoise','doubleNoise','xorNorm']]],6))
    for j,z in enumerate(r):
        print(j,z['family'],*np.round([gap[j]['gaplo'],gap[j]['gaphi'],z['acc'],z['shared'],z['halfNoise'],z['doubleNoise'],z['worst']],5))
    print('null maxima',max(r['linearNorm']),max(r['missingNorm']))
    for c in ['acc','shared','xorNorm']:
        print('Spearman primitive',c,spearmanr(r[c][8:40],(gap['gaplo']+gap['gaphi'])[8:40]).statistic)
