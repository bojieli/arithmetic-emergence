from score import *
ph=list(csv.DictReader(open('phase.csv')))
for h in (1,.5):
    v=[r for r in ph if float(r['h'])==h and r['method']=='positive']
    print(h,'positive',min(float(r['amp']) for r in v),min(float(r['minstep']) for r in v),max(float(r['maxstep']) for r in v))
    print('raw times',[r['first'] for r in ph if float(r['h'])==h and r['method']=='raw' and r['m']=='a'])
rows=np.genfromtxt('scores.csv',delimiter=',',names=True,dtype=None,encoding=None)
for h in (1,.5):
 for lag in [0,360,720]:
    a=rows[(rows['h']==h)&(rows['lag']==lag)&(rows['method']=='positive')]
    p=a[(a['sign']=='odd')&(a['start']==1200)]
    print(h,lag,'odd late ppm32,age,rms',*[np.round(p[key],6) for key in ('peak32','age','rms')])
    for sign in ('pos','neg','odd','even'):
        for start in (0,1200):
            z=a[(a['sign']==sign)&(a['start']==start)]
            print(h,lag,sign,start,'peak age final pair_age pair_final',round(max(abs(z['peak'])),3),round(max(z['age'][:2]),6),round(max(abs(z['final'][:2])),6),round(z['age'][2],6),round(z['final'][2],6))
