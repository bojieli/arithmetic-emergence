import sys,numpy as np
sys.path.insert(0,'../../round1000/time')
from evaluate import run
def site(folder,q,h,j,vol):
    odd,even=run(folder,q,h,j,vol)
    s,m=odd[0]+even[0],even[0]-odd[0]
    pred=.5e6*(np.sqrt(1-s*s)+np.sqrt(1-m*m)-2)
    return np.r_[odd[2],even[2]-pred,even[2],odd[0],odd[3],even[3]-pred,odd[4:]]
for j,vol in [(1,False),(0,False),(2,False),(1,True)]:
    for q in 'plm':
        for h,a,b in [('.02','.','../../round985/finewalk'),('.04','../../round969/walk','../../round990/offset')]:
            if h=='.04' and (vol or q!='p'):continue
            try:
                x,y=[site(f,q,h,j,vol) for f in [a,b]]
            except FileNotFoundError as e:print(e.filename,'pending');continue
            print(q,j,vol,h,'B-A odd even_res even v projected_odd projected_even_res lab_residuals',y-x,'pass',abs(y[:2]-x[:2])<2)
