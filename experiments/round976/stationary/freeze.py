import sys
from symmetric import *
def forecast(q,m=mesh):
    a,b,c=evaluate(q,m)
    return [(4*x-y)/3 for x,y in zip(a,b)]
def run(mode,qs):
    vals=[]
    for q in qs:
        odd,even,gain,readout=forecast(q)
        print(q,'rows windows columns overlap raw corr mean then slope')
        for label,y in zip(['odd','even','gain','readout'],[odd,even,gain,readout]):print(label,stats(y).round(5))
        if mode=='measure':
            o,e=actual(q)
            print('observed odd',stats(o).round(4),'even',stats(e).round(4))
            print('obs-model odd',stats(o-odd).round(4),'even',stats(e-even).round(4))
            vals.append([stats(e),stats(e-even)])
        if mode=='grid':
            for i in range(1,5):print('coarse',i,stats(forecast(q,f'1.0_0.0625_{i}')[1]).round(5))
    if vals:print('RMS obs vs zero then obs vs model',np.mean(np.square(vals),axis=(0,2))**.5)
if __name__=='__main__':run(*sys.argv[1:])
