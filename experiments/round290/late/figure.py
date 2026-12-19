from plot import *
z=json.loads(Path('results.json').read_text())['rows']
text(65,65,'How long until the predicted interaction builds up?',ink,43,700)
text(65,116,'The detector isolates a term with two factors of the long wave and one from each short wave.',mid,26)
text(65,185,'Measured responses and fixed-background forecasts',ink,31,700)
key(75,233,teal,'Free launch');key(395,233,violet,'Extra harmonics at launch')
line(865,232,920,232,ink,4,'9 6');text(940,240,'Forecast',ink,23,700);dot(1220,232,ink);text(1240,240,'Direct',ink,23,700)
X=lambda t:180+1260*t/1642863
Y=lambda v:705-v*395
for v in [0,.25,.5,.75,1]:
    y=Y(v);line(X(0),y,X(1642863),y);text(150,y+8,'%d%%'%(v*100),mid,23,400,'end')
for t in [0,400000,800000,1200000,1642863]:
    x=X(t);text(x,747,f'{t:,}',mid,23,400,'middle')
text(793,792,'Elapsed periods of four updates',ink,23,700,'middle')
scale=z[0]['prepared'][-1]
for i,col in [(4,violet),(0,teal)]:
    r=z[i]
    curve([(X(t),Y(v/scale)) for t,v in zip(r['periods'],r['forecast'])],col,4,'11 7')
    for t,v in zip(r['periods'],r['observed']):
        if t>=48000:dot(X(t),Y(v/scale),col,6)
line(X(131072),Y(0)-10,X(131072),480,mid,2,'5 5')
text(189,403,'Period 131,072',ink,24,700)
text(189,441,'Free launch reaches 0.65% of the',mid,23)
text(189,470,'prepared forecast at this time.',mid,23)
text(1390,530,'At the endpoint',ink,25,700,'end')
text(1390,567,'the ratio reaches 100.7%.',teal,24,700,'end')
line(65,829,1475,829)
text(65,887,'The absolute change is small.',ink,29,700)
text(65,935,'The 100% grid line is the prepared forecast at the endpoint, about 1.78 billionths of initial free energy.',mid,24)
text(65,980,'The detector combines 12 launches per time point. Each simulation evolves all harmonics of a diagonal ring.',mid,24)
text(65,1041,'R290   /   20,895 sites   /   resolution 32   /   soft input amplitude 10⁻⁷   /   no additive source',teal,23,700)
save('late')
