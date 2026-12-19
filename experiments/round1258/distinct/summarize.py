from score import *
rows=[]
for profile in ['norm','source','original']:
 f=Path('scores.csv' if profile!='original' else '../../round1254/echo/scores.csv')
 y=list(csv.DictReader(f.open()))
 for h in [.25,.5]:
  for lag in [0,360,720]:
   for method in ['positive','raw']:
    z=[a for a in y if float(a['h'])==h and int(a['lag'])==lag and a['method']==method and a.get('profile','original')==profile]
    v=[a for a in z if a['sign'] in ['pos','neg'] and a['start']=='0']
    odd=[a for a in z if a['sign']=='odd' and a['start']=='1200']
    pk=lambda name,M:max(abs(float(a[name])) for a in v if int(a['mode']) in M)
    rec=dict(profile=profile,h=h,lag=lag,method=method,rate=pk('peak',[0,1]),gap=pk('peak',[2]),age=pk('age',[0,1]),gapage=pk('age',[2]),end=pk('final',[0,1,2]))
    for name in ['rms','peak32','age']:
     for a in odd:rec['odd_'+name+a['mode']]=a[name]
    rows.append(rec)
    if method=='positive':
     print(profile,h,lag,*['%.6g'%float(v) for v in list(rec.values())[4:]])
save('summary',rows)
