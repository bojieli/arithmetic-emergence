import sys
sys.path.insert(0,'../../round996/neutral')
from forecast import *
from scipy.integrate import cumulative_simpson
T=960; mask=np.arange(880,961)
for name in ('plus','minus'):
 a,b=[np.fromfile(f'{root}998{name}.dat').reshape(-1,13,125) for root in ['','../../round996/neutral/']]
 raw=[x[:,5] for x in (a,b)]
 A=[cum(x.mean(1),initial=0)*1e6 for x in raw]
 print(name,'rest age Δ',np.mean((A[0]-A[1])[mask]))
 for k,x in enumerate(raw):
    y=cumulative_simpson(x.mean(1),initial=0)*1e6
    print(k,'Simpson correction',np.mean((y-A[k])[mask]))
 pa,pb=raw
 for l,r in [(180,300),(390,510),(600,720),(800,960)]:
    def decomp(x):return (np.mean(x,1)*1e6,1e6*(x-x.mean(1,keepdims=True)))
    (x,u),(y,v)=map(decomp,(pa[l:r+1],pb[l:r+1]))
    rms=lambda s:np.sqrt(np.mean(abs(s)**2))
    print(l,r,'neutral difference RMS, nonuniform screened/static/difference RMS',rms(x-y),rms(u),rms(v),rms(u-v))
