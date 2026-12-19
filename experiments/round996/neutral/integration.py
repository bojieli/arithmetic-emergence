from analyze import *
from scipy.integrate import cumulative_simpson
for r in [969,990,985,998]:
    a,b=[np.fromfile(f'{r}{tag}.dat').reshape(-1,13,125)[:,5].mean(1) for tag in ['plus','minus']]
    T=len(a)
    tt=np.arange(T)
    win=period if r!=998 else np.arange(880,961)
    for tag,y in [('odd',.5*(a-b)),('even',.5*(a+b))]:
        z=cumulative_simpson(y,initial=0)-cum(y,initial=0)
        print(r,tag,'Simpson minus trapezoid: mean, slope, endpoint',*np.round(np.array([z[win].mean(),np.polyfit(win,z[win],1)[0],z[win[-1]]])*1e6,6))
