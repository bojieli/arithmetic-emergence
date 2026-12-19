from plot import *
v=json.loads(Path('results.json').read_text())['summary']
d=v['driven']
text(72,78,'Can three waves gain energy at the same time?',ink,48,700)
text(72,137,'In a driven lattice they can. Reversing one weak input changes the sign of all three measured gains.',mid,26)
text(72,225,'Free energy change in parts per million of the starting short-wave energy',ink,31,700)
for j in range(-4,5):
    X=876+130*j
    line(X,310,X,600,mid if j==0 else grid,3 if j==0 else 2)
    text(X,285,f'{j*.2:.1f}',mid,23,400,'middle')
for j,(name,key0) in enumerate([('First short-wave group','lower'),('Second short-wave group','upper'),('Long seed wave','q')]):
    y=359+j*96
    text(72,y+9,name,ink,22,700)
    for trial,col in [('plus',teal),('minus',warm)]:
        val=d[trial][key0]*1e6
        xp=876+650*val
        line(876,y,xp,y,col,21)
        text(xp+(13 if val>=0 else -13),y+8,f'{val:+.3f}',col,23,700,'start' if val>=0 else 'end')
key(325,665,warm,'Reversed seed')
key(925,665,teal,'Original seed')
text(72,750,'Why do the changes have the same sign?',ink,35,700)
text(72,815,'Within each pair, the two short waves and the seed advance by almost one full turn in total per cycle.',mid,26)
text(72,862,'The repeating drive lets their effects accumulate. A constant rule suppresses the interaction even after',mid,26)
text(72,907,'choosing nearby waves whose total phase again advances by one turn.',mid,26)
text(72,984,f"Across the five aligned pairs, the seed-sensitive gain of the short waves is {d['gain']:.2f} times the seed gain.",ink,27,700)
text(72,1036,'The bars use actual changes before subtracting opposite runs. The energy of the external drive is unspecified.',mid,23)
save('alias')
