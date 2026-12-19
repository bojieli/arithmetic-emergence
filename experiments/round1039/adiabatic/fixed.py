from score import *
from family import load,M
from scipy.interpolate import CubicSpline
def mode(q):
    r,A,w=load(q)
    m=min(np.linalg.eigvals(M(1)).real)**.5
    d=A[0,0,[0]+list(range(1,13))*2].mean()-1
    p=float([s.split()[2]for s in Path('family.txt').read_text().splitlines() if s.split()[0]==q][0])
    return (2*(w/m-1)-d)/(1.5*p)
t=np.arange(2185)
for rad in ['W','M','P','412','414','96','200']:
    q='414'if rad in ('96','200')else rad
    d=np.load('freq_'+q+'_6400_0.0013.npz')
    co=[coeff(calc(np.sin(np.pi*np.clip((t-420)/wid,0,1))**6,d))for wid in [256,512,1024]]
    print(rad,'breathing',mode(q),'sin6 probe coefficients',co)
    for wave in (['wide','smooth']if rad=='M' else ['wide'] if rad in ('96','200')else ['wide','zero'] if q in ('412','414')else ['wide','smooth','zero']):
        b,X=actual(rad,wave)
        h,z=X.transpose(1,0,2)*1e6
        def test(c):
            e=z-c*h
            return [round(rms(e),2),round(abs(e[:,2096:2177].mean(1)).mean(),2)]
        print(wave,'breath',test(mode(q)),'512',test(co[1]),'best',test(coeff(np.stack([h,z]))))
