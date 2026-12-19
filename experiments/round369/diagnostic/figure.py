from plot import *
import statistics as st
v=json.loads(Path('results.json').read_text())['rows']
rows=[x['ratios'] for x in v if x['R']==20 and x['k'] and x['group'] not in ('control','free')]
text(67,82,'Which observations help estimate the clock rate?',ink,48,700)
text(67,145,'Twenty moving preparations at R = 20 are held out. The fitted estimate uses stationary R = 16 records only.',mid,26)
text(67,239,'Absolute error in the moving-to-rest rate ratio, percentage points',ink,32,700)
X=lambda x:478+94*x
for i in range(11):
    line(X(i),293,X(i),885)
    text(X(i),279,i,mid,22,400,'middle')
for j,(key0,title,c) in enumerate([('speed','Speed alone',blue),('direct','Free dispersion',mid),('scalar','Local scalar field',warm),('shape','Scalar and curvature',violet),('conditioned','Stationary calibration',teal)]):
    y=357+112*j
    vals=sorted(100*abs(x[key0]-x['freq']) for x in rows);m=st.median(vals)
    line(X(0),y,X(10),y,grid)
    text(67,y+8,title,c,27,700)
    text(435,y+8,f'{m:.2f}',c,24,700,'end')
    for i,value in enumerate(vals):dot(X(value),y+9*(i%5-2),c,6)
    line(X(m),y-38,X(m),y+38,ink,4)
text(67,937,'Each dot is a moving case. The black marks and numbers give median errors.',mid,26)
text(67,997,'Calibration uses the observed fields during the measurement window. It cannot forecast the motion from launch.',ink,24,700)
save('diagnostic')
