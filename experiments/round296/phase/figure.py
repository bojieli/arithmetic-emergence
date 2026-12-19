from plot import *
z=json.loads(Path('results.json').read_text());p=json.loads(Path('schedule.json').read_text())
w={(r['i'],r['j'],r['k']):r for r in z}
text(64,65,'Does the spatial mean shift the waves’ phases?',ink,43,700)
text(64,117,'We changed the mean acceleration alone and measured the three incoming waves directly.',mid,26)
key(75,186,teal,'Original');key(370,186,warm,'Reversed');key(670,186,violet,'Canceled')
line(1000,184,1046,184,ink,4,'8 5');text(1060,193,'Forecast',ink,23,700);dot(1280,184,ink);text(1300,193,'Direct',ink,23,700)
time=p[0]['periods'];cols=[teal,violet,warm]
for shift,k,top,unit,title in [(0,4,7,1e6,'Mean displacement  × 10⁶'),(745,3,70,1e3,'Summed excess phase in milliradians')]:
    X=lambda t:shift+147+t/time[-1]*553
    Y=lambda v:554-v*unit/top*231
    text(shift+425,270,title,ink,27,700,'middle')
    for q in [-1,-.5,0,.5,1]:
        y=Y(q*top/unit)
        line(X(0),y,X(time[-1]),y);text(X(0)-24,y+8,f'{q*top:g}',mid,22,400,'end')
    for i,col in enumerate(cols):
        r=w[i,3,k]
        curve([(X(t),Y(r['pred']*(t/time[-1])**(2 if k==4 else 3))) for t in time],col,4,'8 5')
        for j,(t,v) in enumerate(zip(time,r['obs'])):
            if t>140000 and j%2:dot(X(t),Y(v),col,7)
    for t in [0,800000,1642863]:
        text(X(t),836,f'{t:,}',mid,22,400,'middle')
    text(X(time[-1]/2),882,'Elapsed periods',ink,23,700,'middle')
line(64,923,1476,923)
text(64,980,'Only the original setting uses the unmodified law. Reversal and cancellation require a global average.',mid,24)
text(64,1041,'R296   /   20,895 sites   /   soft amplitude 10⁻⁷   /   summed phase counts the long wave twice',teal,23,700)
save('phase')
