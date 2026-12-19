from plot import *
z=json.loads(Path('results.json').read_text())
f=json.loads(Path('forecast.json').read_text())
T=f['T'];P=T[-1]//2
text(65,62,'How long does the cancellation last?',ink,45,700)
text(65,116,'Three launches suppress the same output at the selected time. The wave then grows again.',mid,26)
for x,c,v in [(80,teal,'−0.20 rad'),(470,blue,'−0.75 rad'),(860,warm,'−1.50 rad')]:key(x,190,c,v)
text(75,253,'Output amplitude near the target',ink,27,700)
text(905,253,'After twice the target time',ink,27,700)
X=lambda t:125+688*((t-P)/30000+.5)
Y=lambda x:763-205000*x
for y in (0,.0005,.001,.0015,.002):
    line(125,Y(y),813,Y(y),grid if y!=.001 else ink,2,'' if y!=.001 else '6 6')
    text(106,Y(y)+6,f'{100*y:g}%',mid,20,400,'end')
for x0 in [-15000,-7500,0,7500,15000]:
    text(X(P+x0),810,f'{x0:,}',mid,21,400,'middle')
text(470,874,'Periods from selected time',ink,24,700,'middle')
for j,c in enumerate([teal,blue,warm]):
    k=j*4;r=z[k]
    pre=[(X(t),Y(abs(complex(*v)))) for t,v in zip(T,f['F'][k]) if abs(t-P)<=15000 and abs(complex(*v))<.0021]
    curve(pre,c,3)
    for t,v in zip(T,r['obs']):
        if abs(t-P)<=15000 and abs(complex(*v))<.0021 and (t-P)%(200*(5-j*2))==0:
            dot(X(t),Y(abs(complex(*v))),c,5)
    y=399+130*j
    line(937,y,937+r['end_abs']*1000,y,c,20)
    text(954+r['end_abs']*1000,y+7,f"{r['end_abs']*100:.1f}%",c,23,700)
    text(939,y-36,f"Width {r['obswidth'][2]:,.0f} periods",mid,22)
text(925,765,'The width measures time below 0.1%.',mid,22)
text(925,807,'Lines show forecasts. Dots show samples.',mid,22)
line(65,930,1475,930)
text(65,984,'Amplitudes are relative to the constructive forecast at the target time. Colors denote the planned summed phases.',mid,23)
text(65,1043,'R319   /   resolution 32   /   target 1,642,863 periods   /   second harmonic in the original dynamics',teal,23,700)
save('window')
