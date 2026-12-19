from pathlib import Path
import json,subprocess,tempfile,math
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parent
rates={(1,0):.03155318,(1,1):0,(2,1):.02536488}
def fit(trace,left,right,k):
    pairs=[(t[0],math.log(max(t[k],1.e-250))) for t in trace if left<=t[0]<=right]
    mid=sum(x for x,y in pairs)/len(pairs)
    return sum((x-mid)*y for x,y in pairs)/sum((x-mid)**2 for x,y in pairs)
def case(config):
    r,s,eps,M,nh,d,R,T=config
    txt=subprocess.check_output([exe],input=' '.join(map(str,config))+'\n',text=True)
    arr=[list(map(float,line.split())) for line in txt.splitlines()]
    assert len(arr)==T//2+1 and all(math.isfinite(v) for t in arr for v in t)
    energy,charge=[max(abs(t[k]/arr[0][k]-1) for t in arr) for k in (6,7)]
    onset=next((t[0] for t in arr if t[4]>.01),None)
    result=dict(config=config,reference=rates[r,s],slopes=[fit(arr,100,220,1),fit(arr,140,240,1),fit(arr,100,220,3)] if eps else [],onset=onset,
                peak_fraction=max(t[4] for t in arr),edge=max(t[5] for t in arr),energy=energy,charge=charge,trace=arr)
    print(config,[round(z,9) for z in result['slopes']],onset,result['peak_fraction'],result['edge'],energy,charge,flush=True)
    return result
if __name__=='__main__':
    plans=[[r,s,1.e-5,16,8,40,12,520] for r,s in rates]
    for r,s in rates:
        plans.extend([[r,s,0,16,8,40,12,520],[r,s,1.e-4,16,8,40,12,520],
                      [r,s,1.e-5,16,8,80,12,520],[r,s,1.e-5,16,16,80,12,520],
                      [r,s,1.e-5,16,8,80,16,520],[r,s,1.e-5,32,8,80,12,520]])
    plans.extend([[r,s,1.e-5,64,8,96,12,520] for r,s in [(1,0),(2,1)]])
    with tempfile.TemporaryDirectory() as folder, ThreadPoolExecutor(max_workers=6) as pool:
        exe=str(Path(folder)/'sim')
        subprocess.run(['c++','-std=c++17','-O3','-ffast-math',str(root/'field.cpp'),'-o',exe],check=True)
        results=list(pool.map(case,plans))
    (root/'results.json').write_text(json.dumps(results,indent=1)+'\n')
