from score import *
for q in ['96','200','412']:
 p=np.load('probe'+q+'.npz')['pred']
 c=coeff(p)
 print(q,c,rms(p[1])*1e6)
 for r in (['96','414']if q=='96'else[q]):
    for wave in (['wide','zero']if r in ('414','412')else['wide']):
        b,X=actual(r,wave)
        h,z=X.transpose(1,0,2)*1e6
        e=z-c*h
        print(r,wave,'actual RMS late',round(rms(e),3),round(abs(e[:,2096:2177].mean(1)).mean(),3))
