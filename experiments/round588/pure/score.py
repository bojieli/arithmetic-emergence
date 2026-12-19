from pathlib import Path
import csv,numpy as np
def read(folder,mode):
    with np.load(next(Path(folder).glob(f'pure_{mode}_*2100_1.5_0.05_70*.npz'))) as a:return dict(a)
def measure(folder,c,start,track):
    t=np.arange(start,2051)
    r,m=[read(folder,mode) for mode in ('rest','kick')]
    phase='phase' if track=='peak' else 'pc'
    slope=lambda d,k:np.polyfit(t,d[k][t],1)[0]
    v=slope(m,track); w=abs(slope(r,phase))
    logres=np.log(abs(slope(m,phase))/w)-.5*np.log1p(-(v/c)**2)
    return np.array([v,w,logres*1.e6])
def benchmark(start,track):
    return next(float(s.split()[-1]) for s in Path('../../round571/sensitivity/common.txt').read_text().splitlines() if s.startswith(f'pure {start} {track} '))
def score(folders):
    for start in (200,400):
        for track in ('peak','centroid'):
            lo,base,hi=[measure(folders[c],c,start,track) for c in (.98,1.,1.02)]
            diff=(hi[2]-lo[2])/2
            pred=benchmark(start,track)
            yield dict(start=start,track=track,loV=lo[0],hiV=hi[0],restLogSlope=np.log(hi[1]/lo[1])/.04,loPPM=lo[2]-base[2],hiPPM=hi[2]-base[2],halfPPM=diff,predPPM=pred,errorPPM=diff-pred,passes=abs(diff-pred)<20)
if __name__=='__main__':
    rows=list(score({.98:'0.98',1.:'../../round518/breath/r503_4',1.02:'1.02'}))
    with open('scores.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    for row in rows:print(*row.values())
