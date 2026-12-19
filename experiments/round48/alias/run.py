"""Analyze archived double-precision field trajectories with no outside libraries."""
from pathlib import Path
import json,math
from gpu import configs
from extra import configs as more
def summarize():
    A={}
    for name,work in [('samples',configs()),('extra',more())]:
        for line in Path(name+'.txt').read_text().splitlines():
            row=tuple(map(float,line.split()))
            assert len(row)==24 and all(map(math.isfinite,row))
            A.setdefault(row[:11],[]).append(row)
        for key in work:assert [x[11] for x in A[key]]==list(range(0,1201,5))
    assert len(A)==26
    S=[]
    for key,D in A.items():
        p,m,L,s,T,v,eps,d,side,amp,loose=key
        r=D[-1]
        first=lambda f:next((x[11] for x in D if f(x)),None)
        get=lambda col: [x[col] for x in D if x[11]%240==0]
        out=dict(p=p,v=v,eps=eps,d=d,amp=amp,loose=loose,energy_max_relative_excursion=max(abs(x[12]/D[0][12]-1) for x in D),
                 tag=get(14),main=get(15),leak=get(16),side=get(17),first_leak_gt_1e_4=first(lambda x:x[16]>1e-4),
                 first_leak_gt_1=first(lambda x:x[16]>1),final_fraction=r[16]/r[14] if eps or amp else None,
                 final_core=r[22]/r[14] if eps or amp else None,peak_leak=max(x[16] for x in D))
        if not amp and not loose:
            assert out['peak_leak']==0
            if eps:
                ref=A[(5,*key[1:])]
                delta=max(abs(x[j]-y[j]) for x,y in zip(D,ref) for j in (12,13,14,15,18,20,22,23))
                assert delta<1e-10
                out['vs_p5_max_abs']=delta
        S.append(out)
        print('%2d %.1f %.4g %2d %.0e %d %s %s %.3g %.4g %.3g'%(p,v,eps,d,amp,loose,out['first_leak_gt_1e_4'],out['first_leak_gt_1'],r[16],out['final_fraction'] or 0,out['energy_max_relative_excursion']))
    Path('results.json').write_text(json.dumps(dict(times=list(range(0,1201,240)),runs=S),allow_nan=False,indent=2)+'\n')
if __name__=='__main__':summarize()
