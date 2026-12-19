from score import *
sys.path.insert(0,'../../round1017/shape')
from run import phase,features
def stats(x):return np.round([np.mean(x),np.std(x),np.ptp(x)],8)
def split(rad):
    a,b,u,v=inputs(rad,'wide')
    t=np.arange(len(b))
    age=t+integ(b,initial=0)
    lag=age-t
    y=phase(a)[:len(b)]
    iso=features(a)[:len(b),2]
    om=np.gradient(y)
    z=(phase(u)-phase(v))/2
    err=(z/om-lag)*1e6
    p=features(u)[:,2];m=features(v)[:,2]
    bb=actual(rad,'wide')[1]
    odd=(bb[0]-bb[1])*5e5
    print(rad,'phase slope and norm mean std range',stats(om),stats(iso),'rms err mismatch',rms(err-odd[1]),'late',odd[1,2096:2177].mean())
    return om,z,lag,odd
z={rad:split(rad)for rad in ['W','M','P','412','414','96','200']}
for base,alt in [('96','200'),('200','96')]:
    om,p,lag,odd=z[base];dOm,dp,_,dd=z[alt]
    alt_age=(p/dOm-lag)*1e6
    pred=odd[1]+1e6*p*(1/dOm-1/om)
    print('replace',base,'by',alt,'slope shift RMS',rms(pred-odd[1]),'new err RMS',rms(pred),'overlap slope vs shift',(pred-odd[1])@(dd[1]-odd[1])/np.linalg.norm(pred-odd[1])/np.linalg.norm(dd[1]-odd[1]),'remain RMS',rms(pred-dd[1]),'c',np.dot(odd[0],pred)/np.dot(odd[0],odd[0]))
for key in ['96','200']:
    om,p,lag,odd=z[key]
    other=z['200' if key=='96' else '96']
    w=.414
    dynamic=(p/w-lag)*1e6
    calibration=odd[1]-dynamic
    print(key,'dynamic RMS, calibration RMS, c components',rms(dynamic),rms(calibration),*[np.dot(odd[0],v)/np.dot(odd[0],odd[0])for v in [dynamic,calibration]])
    if key=='96':
        delta=odd[1]-other[-1][1]
        dyn=(p-other[1])*1e6/w
        print('difference total/dynamic/lookup RMS and shares',rms(delta),rms(dyn),rms(delta-dyn),np.dot(delta,dyn)/np.dot(delta,delta),np.dot(delta,delta-dyn)/np.dot(delta,delta))
