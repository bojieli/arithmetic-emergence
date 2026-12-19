import numpy as np, sys
a=np.genfromtxt(sys.argv[1] if len(sys.argv)>1 else 'scores.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
for rule in ('orig','rev'):
 for dt in [.1,.05]:
    b=a[(a['rule']==rule)&(a['dt']==dt)]
    print(rule,dt,'count',len(b))
    for k in ('energy_err','pin_err','charge_err','echo','hidden','echoS','hiddenS','S0','Slate','Sdiff','S1diff','S2diff','peak0','peaklate','peakdiff','ipr0','iprlate','iprdiff','spatialdiff','both'):
        v=b[k]
        print('%13s % .6g % .6g % .6g (%d positive)'%(k,v.min(),np.median(v),v.max(),(v>0).sum()))
