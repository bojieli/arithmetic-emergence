import csv,numpy as np
rows=list(csv.DictReader(open('events.csv')))
for end in ['200','240']:
    print('end cappedGap detector N slips .25fails countErrors maxdrift maxabsEndErr')
    for g in ['1','5','7','10','18']:
        for method in ['sphere','plane','ellipse']:
            r=[z for z in rows if z['cap']==g and z['end']==end and z['method']==method]
            print(end,g,method,*[sum(int(z[k])for z in r)for k in 'N nslip nfail nwrong'.split()],round(max(float(z['maxdrift']) for z in r),5),round(max(abs(float(z[k]))for z in r for k in ['minend','maxend']),5))
print('tag end ref raw maxdrift meanend sdend nfail nwrong')
for z in rows:
    if z['method']=='sphere' and z['cap']=='5':
        print(z['tag'],z['end'],*(round(float(z[k]),5)for k in 'ref raw maxdrift meanend sdend nfail nwrong'.split()))
