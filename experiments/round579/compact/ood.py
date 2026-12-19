from identify import *
from separation import calculate
import json
def generate():
 M={D:model(path) for D,path in paths.items()}
 thresholds={}
 for mode,i,j,_,_,sep,half in calculate():
    for D in (i,j):thresholds[mode,D]=min(half,thresholds.get((mode,D),np.inf))
 cases=[('R563/D260','../../round563/compact/blind.npz',[260]*5),('R566/D260','../../round566/compact/blind.npz',[260]*5),('R572/D290','../../round572/compact/blind.npz',[290]*5),('R566/D300','../../round566/compact/far/blind.npz',[300]*5)]
 if Path('sealed.json').exists():
    cases.append(('R579','blind.npz',[x['distance'] for x in json.load(open('sealed.json'))['cases']]))
 with open('compatibility.csv','w') as f:
    w=csv.writer(f);w.writerow('id case mode actual chosen fit runner residualGap halfGap modeledHalfSeparation accepted correct'.split())
    for trial,path,d in cases:
        data=np.load(path)['raw']
        for i,(x,D) in enumerate(zip(np.moveaxis(data,-1,0),d)):
            for mode in modes():
                fits={k:discrepancy(H,x,mode)[0] for k,H in M.items()}
                a,b,c=sorted(fits,key=fits.get);g=fits[b]-fits[a]
                radius=thresholds[mode,a] if thresholds[mode,a]>1e-15 else 0.
                w.writerow([trial,i,mode,D,a,fits[a],fits[b],g,g/2,radius,int(fits[a]<radius),int(a==D)])
                if mode=='direct':print(trial,i,D,a,*np.round([1e6*fits[a],1e6*g/2,1e6*radius],4),fits[a]<radius)
if __name__=='__main__':generate()
