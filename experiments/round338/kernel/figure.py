from plot import *
v=json.loads(Path('results.json').read_text())
c=json.loads(Path('corrected.json').read_text())
text(80,81,'Can a fourth harmonic identify the force law?',ink,48,700)
text(80,139,'Two different nonlinear forces generate almost identical ratios in both measurements at 4q.',mid,29)
text(80,225,'1. Ratio of contributions through 1+3 and 2+2',ink,32,700)
for i in range(5):
    x=430+i*228
    text(x,295,str(i),mid,23,400,'middle')
    line(x,310,x,560)
for j,(name,title,color) in enumerate([('edges','Edge square',blue),('laplacian','Laplacian of square',violet),('full','Potential force',teal),('mixed','Mixed force',warm)]):
    y=350+j*61
    text(80,y+7,title,color,25,700)
    rows=[x for x in v['ratios'] if x['name']==name]
    line(430,y,430+228*rows[0]['target'],y,color,4)
    for k,d in enumerate(rows):
        dot(430+228*d['obs'][0],y+(k-3.5)*5,color,6)
    text(1340,y+8,f"{rows[0]['target']:.3f}",color,25,700)
text(80,615,'Dots show real parts for two grids, two amplitudes and two phase orders. Labels give limiting values.',mid,24)
text(80,703,'2. Mixed force divided by potential force at 3q',ink,32,700)
for i in range(5):
    x=180+285*i
    line(x,800,x,885)
    text(x,927,f'{-.6+i*.1:.1f}',mid,24,400,'middle')
X=lambda z:180+2850*(z+.6)
line(180,842,1320,842,mid)
for i,(z,t,col) in enumerate([(-13/28,'Corrected  −13/28',teal),(-13/56,'Original  −13/56',warm)]):
    line(X(z),790,X(z),890,col,3,'8 4')
    text(X(z),771,t,col,25,700,'middle')
for j,row in enumerate(c):dot(X(row['measured'][0]),815+18*j,ink,8)
text(80,991,'The third harmonic distinguishes the two forces. All four tests rejected our written target.',ink,26,700)
text(80,1037,'A factor of two was wrong in the denominator. The separately frozen numerical predictions agree.',mid,24)
save('kernel')
