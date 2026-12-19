from design import *
import csv
maps=np.load('maps.npz')
for q in 'lmp':
    H=maps[q]
    y=kernel(q);k=abs(np.fft.rfft(y-y.mean(),len(y)*8)).argmax()
    omega=2*np.pi*k/(len(y)*8)
    c=np.cos(omega*D)
    b=(1+c)/(1-c)
    print(q,'period, minimum positive gain, minimum signed L1, ideal sinusoid RMS age error for unit peak incident .0031655',2*np.pi/omega,c,b,3165.5/(omega*np.sqrt(2)))
    assert abs(sum(abs(H[1]))-b)<1.e-8
    t=np.arange(2500.)
    for phase in [0,.7,1.7]:
        x=np.sin(omega*t+phase)
        assert abs(np.convolve(x,H[1],mode='valid')).max()<1.e-10
    print('frequency gains, periods 1000 730 680 500 200 100 50',np.round(H@np.cos(np.outer(w,2*np.pi/np.array([1000,730,680,500,200,100,50]))),3))
a=np.load('../../round1002/restore/post.npy').reshape(2,2,3,366)
for i,q in enumerate('mp'):
    for j,hold in enumerate(['stripped','loaded']):
        y=a[i,j]
        v=np.lib.stride_tricks.sliding_window_view(y,301,axis=1)@maps[q].T
        assert np.max(abs(v[:,:,0]-y[:,150:216]))<1e-7
        print(q,hold,'R1002 post[150:216] RMS by methods',np.mean(v*v,axis=(0,1))**.5)
def avg(fam,hold,dt,lo):
    rows=[r for r in csv.DictReader(open('scores.csv'))if r['family']==str(fam)and r['hold']==hold and float(r['dt'])==dt and int(r['lo'])==lo]
    def vals(key):return np.array([float(r[key])for r in rows]).reshape(-1,6)
    rms=lambda x:np.sqrt((x*x).mean(0))
    return np.array([rms(vals('odd')),rms(np.hypot(vals('odd'),vals('even'))),rms(np.hypot(vals('frameodd'),vals('frameeven'))),rms(vals('idealcost'))])
for family in [999,1008]:
 for hold in ['loaded','stripped']:
    for lo in [1946,155,1800]:
        print(family,hold,lo,'odd signed, signed frame, ideal frame')
        print(np.round(avg(family,hold,.0625,lo),1))
