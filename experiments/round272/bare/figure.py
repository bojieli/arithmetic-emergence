from plot import *
r=json.loads(Path('results.json').read_text())
threshold=max([1e-10]+[20*max(map(abs,x['obs']))/x['initial'] for x in r if x['group']=='free'])
text(65,67,'A short observation can miss a coherent interaction',ink,44,700)
text(65,122,'Peak signed change as a fraction of initial free energy over 131,072 periods',mid,27)
key(85,194,teal,'Three input waves');key(455,194,violet,'Extra harmonics at launch')
key(933,194,warm,'Third phase shifted by 1.5 rad')
X=lambda j:250+270*j
Y=lambda v:832-54*(math.log10(v)+15)
for j in range(-15,-3):
    y=Y(10**j)
    line(169,y,1462,y);text(142,y+8,'10'+str(j).translate(str.maketrans('-0123456789','⁻⁰¹²³⁴⁵⁶⁷⁸⁹')),mid,22,400,'end')
line(169,Y(threshold),1462,Y(threshold),ink,2,'6 6')
text(1440,Y(threshold)+30,'Resolution floor',ink,22,700,'end')
for j in range(5):
    text(X(j),877,str(r[8*j]['n']),mid,23,700,'middle')
    for i,c in enumerate([teal,violet,warm]):
        u=r[8*j+i+1];x=X(j)+50*(i-1)
        y=Y(u['relative']);z=Y(max(map(abs,u['obs']))/u['initial'])
        line(x-19,y,x+19,y,c,5);dot(x,z,c,8)
text(797,925,'Resolution parameter n',ink,24,700,'middle')
line(65,955,1475,955)
text(70,1001,'Dots show simulated peaks. Horizontal marks show forecasts. Results below the floor are unresolved.',mid,24)
text(70,1048,'R272   /   12 sign choices per condition   /   soft input amplitude 2 × 10⁻⁶   /   different ring per resolution',teal,22,700)
save('bare')
