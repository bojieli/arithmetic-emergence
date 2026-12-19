from draw import *
import csv, math
rows=list(csv.DictReader((here.parents[2]/'round1203/tilt/pairs.csv').open()))
start(930,'How closely do two clocks agree?','Largest timing difference in parts per million')
for x,color,title in [(68,R,'Rigid shape'),(479,T,'Full rest history')]:
    dot(x,222,10,color)
    text(x+25,222,title,37,color,'bold','lm')
def height(y): return 735-110*math.log10(y)
for v in [1,10,100,1000]:
    y=height(v)
    line(168,y,968,y)
    text(143,y,f'{v:,}',30,gray,'normal','rm')
for mode,color in [('2',R),('1',T)]:
    pts=[]
    for i in range(5):
        n=2**(i+1)
        a,=[abs(float(r['peak'])) for r in rows if float(r['h'])==1/n and (r['mode'],r['edge'],r['div'],r['quality'])==(mode,'1','8','2')]
        x,y=215+171*i,height(a)
        if pts: line(*pts[-1],x,y,color,5)
        pts.append((x,y))
        dot(x,y,10,color)
        text(x,y-40,f'{a:,.0f}' if a>1000 else f'{a:.2f}',32,color)
        if mode=='1':text(x,797,'1/'+str(n),32,N)
text(557,873,'Grid spacing  →  finer resolution',33,gray,'normal')
save('preparation')
