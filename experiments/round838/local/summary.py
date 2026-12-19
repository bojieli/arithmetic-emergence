import csv,numpy as np
def rows(f):return list(csv.DictReader(open(f+'.csv')))
rates=rows('rates');events=rows('events');bounds=rows('bounds')
print('dense min fit, overlap, step range; largest absolute Hilbert phase differences at each endpoint')
print(*[func(float(z[k]) for z in rates) for func,k in [(min,'minfit'),(min,'minoverlap'),(min,'minstep'),(max,'maxstep')]],*[max(float(z['denseDrift']) for z in rates if z['end']==s) for s in ['200','240']])
print('zero gradient profile k end velocity ratio rateError agePeak ageFinal retention')
for z in rates:
 if z['g']=='0':print(z['profile'],z['k'],z['end'],*(f"{float(z[k]):.7f}"for k in 'v ratio rateError agePeak ageFinal retention'.split()))
for end in ['200','240']:
 print('end cap method N slips precisionFailures countErrors worstDrift worstTrace')
 for cap in ['1','5','7','10']:
    for method in ['mass','plane','all']:
        r=[z for z in events if z['end']==end and z['cap']==cap and z['method']==method]
        w=max(r,key=lambda z:float(z['maxdrift']))
        print(end,cap,method,*[sum(int(z[k])for z in r)for k in ['N','nslip','nfail','nwrong']],round(float(w['maxdrift']),6),w['law'],w['tag'],w['m'])
 print('end g nslip nwrong peak')
 for cap in range(1,11):
    r=[z for z in bounds if z['end']==end and int(z['cap'])==cap]
    print(end,cap,sum(float(z['peak'])>=np.pi for z in r),sum(int(z['wrong'])for z in r),round(max(float(z['peak']) for z in r),6))
print('cap 5 at both endpoints, count errors or slips')
for z in events:
 if z['cap']=='5' and (int(z['nwrong'])+int(z['nslip'])):print(*z.values())
