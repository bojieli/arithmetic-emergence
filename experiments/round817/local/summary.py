import csv,numpy as np
def rows(name):return list(csv.DictReader(open(name+'.csv')))
rates=rows('rates')
fields='v ratio acErr empErr drift raw age final terminal'.split()
print('law tag m end',*fields,'passed')
for r in rates:
    if r['m']!='0':print(r['law'],r['tag'],r['m'],r['end'],*(f"{float(r[k]):.6f}" for k in fields),r['passed'])
def key(r):return (r['law'],r['tag'],r['m'],r['end'])
d={key(r):r for r in rates}
def trans(r):return r['tag'] not in ['old','0']
s=rows('shifts')
print('law tag m end peak position, phase, end phase, centroidgap, trackerCheck, Δv Δratio')
for r in s:
    a=d[key(r)]
    b=d[r['law'],'old' if r['tag']=='0' else '0',r['m'],r['end']]
    print(' '.join(key(r)),*(f"{float(r[k]):.6f}" for k in 'x phase terminal centroidgap trackerCheck'.split()),*(f"{float(a[k])-float(b[k]):.7f}"for k in ['v','ratio']))
for l in ['tour','balanced']:
    for j in ['200','240']:
        r=[z for z in rates if z['law']==l and z['end']==j and trans(z)]
        print(l,j,'stats',len(r),min(float(z['fit'])for z in r),min(float(z['overlap'])for z in r),max(float(z['drift'])for z in r),max(float(z['age'])for z in r))
        for g in ['1','5','7','10']:
            for m in ['mass','all','plane']:
                t=[z for z in rows('events') if z['law']==l and z['end']==j and trans(z) and z['cap']==g and z['method']==m]
                print(l,j,g,m,*[sum(int(z[k])for z in t)for k in ['N','nslip','nfail','nwrong']],round(max(float(z['maxdrift'])for z in t),5))
        for g in ['5','7','8','9','10']:
            t=[z for z in rows('bounds')if z['law']==l and z['end']==j and trans(z) and z['cap']==g]
            print(l,j,g,'bound',sum(float(z['peak'])>=np.pi for z in t),sum(int(z['wrong'])for z in t),max(float(z['peak'])for z in t))
