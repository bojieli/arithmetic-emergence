"""Secondary rounding checks on already summed neutral detector values."""
from pilot import *
if __name__=='__main__':
    out=[]
    for i in (0,4,8,12):
        for n in (12,10,9,8,7,6,5):
            obs=analyze(i,d=1,precision=n,stable=True)
            row={k:obs[k] for k in ('i','config','origins','fail','blank','silent','early','good')}
            out.append(dict(decimals=n,**row))
            print(i,n,row['good'],row['fail'],row['blank'],row['silent'])
    Path('precision.json').write_text(json.dumps(out,indent=1)+'\n')
