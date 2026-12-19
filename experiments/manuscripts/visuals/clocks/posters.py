"""Quantitative static companions. Read local archived data without running a simulation."""
import sys,os,csv,subprocess,json
from pathlib import Path
import numpy as np
import draw as d
from draw import txt,line,circle,box,navy,teal,rust,ivory,grid,soft
base=Path(__file__).resolve().parent
root=base.parents[2]
os.chdir(root/'round1073/direct')
sys.path.insert(0,'../../round1072/tracker')
from jitter import get,record
comparison=[]
for q in 'lmp':
    t,y,h,x,v,A,rawx,use,ramp,f=get(947,q)
    a=np.load(f'../../round{"863/third" if q=="p" else "860/memory"}/isolated_{q}200_.04_1080_2.npy')[:,1]
    z=np.load(f'high_{q}200_.04_960_2.npy')
    assert np.array_equal(t[use],np.arange(180,961))
    peak=np.max(abs(A[use]))*1e6
    errors=[]
    for i in (1,3):
        age,H,_=record(a,z[:,i],np.zeros(len(t)),t)
        signal=age-t+.046*H[:,2]
        if i==1:np.testing.assert_allclose(signal,y+.046*h,atol=1e-12,rtol=0)
        errors.append(np.sqrt(np.mean((signal[use]-A[use])**2))*1e6)
    comparison.append([peak,*errors,*(np.array(errors)/peak*100)])
np.testing.assert_allclose(np.array(comparison)[:,3:],[[1.101,.172],[1.214,.283],[1.212,.200]],rtol=0,atol=.00051)
records=list(csv.DictReader((root/'round1079/scan/main.csv').open()))
forecast=[]
for width in [80,100,140,160]:
    z=np.load(root/f'round1080/forecast/mixed_{width}_1.npz')
    age=z['z'][:,0]+.046*z['z'][:,1]
    predicted=age[880:].mean()-age[450]-float(z['bound'])/2
    [line0]=[r for r in (root/'round1080/forecast/predictions.log').read_text().splitlines() if r.startswith(f'split mixed {width} 1 ')]
    assert abs(predicted-float(line0.split()[-4]))<1e-6
    [r]=[r for r in records if (r['q'],int(r['d']),float(r['dt']))==('m',width,.02)]
    val=float(r['second'])
    np.testing.assert_allclose(val,float(r['secondraw'])+.046*float(r['secondH']),atol=1e-6,rtol=0)
    forecast.append([width,predicted,val,predicted-val])
rms=np.sqrt(np.mean(np.square(np.array(forecast)[:,3])))
print(comparison,forecast,rms)
(base/'posters.json').write_text(json.dumps({'R1073_peak_before_after_microtime_and_percent':comparison,'R1080_R1079_width_prediction_measurement_error_microtime':forecast,'M_RMS':rms},indent=2)+'\n')
def save(name):
    buf=(''.join(d.items)+'</svg>').encode()
    (base/f'{name}.png').write_bytes(subprocess.check_output(['rsvg-convert'],input=buf))
def legend(x,y,color,label):
    box(x,y-22,29,22,color,3)
    txt(x+42,y,label,29,color,True)
d.start('Steadier tracking reduces clock error','Numerical return  ·  RMS error as a share of peak predicted age shift')
legend(46,207,rust,'Original center')
legend(363,207,teal,'Past-only trend')
txt(1034,207,'Peak shift (µtime)',29,navy,True,'end')
X=lambda z:185+440*z
for z in [0,.5,1.0]:
    line(X(z),239,X(z),593,grid,2,'5 7' if z else 'none')
    txt(X(z),627,f'{z:g}%',27,navy,False,'middle')
for j,(label,(peak,bef,aft,p,q)) in enumerate(zip(['W','M','P'],comparison)):
    cy=293+j*120
    txt(82,cy+14,label,43,navy,True,'middle')
    for v,col,dy in [(p,rust,-20),(q,teal,20)]:
        box(185,cy+dy-14,X(v)-185,28,col,3)
        box(X(v)+4,cy+dy-17,128,35,ivory)
        txt(X(v)+13,cy+dy+10,f'{v:.3f}%',29,col,True)
    txt(1027,cy+12,f'{peak:,.0f}',35,navy,True,'end')
line(45,651,1035,651,navy)
txt(45,700,'All three clocks fall below 0.3% with steadier tracking.',31,navy,True)
txt(45,746,'Same 0.046 correction and time window (180–960) for both.',29)
save('comparison')
d.start('Predicting the second-half excess','Mixed clock M  ·  Age above the incident-plane limit, in µtime')
legend(46,207,teal,'Frozen forecast')
legend(362,207,navy,'Simulation')
txt(1034,207,'Forecast − actual',29,rust,True,'end')
X=lambda z:173+8.45*z
for z in (0,20,40,60):
    line(X(z),234,X(z),597,grid,2,'5 7' if z else 'none')
    txt(X(z),631,str(z),26,navy,False,'middle')
txt(83,252,'Width',26,navy,True,'middle')
for i,(width,pred,val,err) in enumerate(forecast):
    cy=295+i*87
    txt(85,cy+11,str(width),33,navy,True,'middle')
    for v,col,dy in [(pred,teal,-16),(val,navy,16)]:
        box(173,cy+dy-11,X(v)-173,22,col,3)
        box(X(v)+4,cy+dy-15,99,30,ivory)
        txt(X(v)+11,cy+dy+9,f'{v:.2f}',26,col,True)
    txt(998,cy+11,f'{err:+.2f}',32,rust,True,'end')
line(45,651,1035,651,navy)
txt(45,700,f'RMS forecast error across four widths is {rms:.2f} µtime.',32,navy,True)
txt(45,746,'Gains start at 450 and average over endpoints 880–960.',29)
save('forecast')
