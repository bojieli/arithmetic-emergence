import csv,numpy as np
rows=list(csv.DictReader(open('observations.csv')))
def get(h,dt,law,T,mask,key):
    v=[r for r in rows if float(r['h'])==h and float(r['dt'])==dt and r['law']==law and float(r['spacing'])==T and r['mask']==mask and r['test']==key]
    assert len(v)==1
    return float(v[0]['estimate'])
m=0
for h in [.2,.1]:
    for dt in [.0025,.00125]:
        for T in [.01,.02,.04]:
            for law,(A,B) in zip(('unit','trace','split'),[(1,0),(.75,0),(.75,.125)]):
                for tag in ('uniform','one'):
                    c,d=[get(h,dt,law,T,tag,'kick'+str(i))for i in range(2)]
                    freq=2*np.pi*np.arange(3)/5
                    v=c+2*d*np.cos(freq)
                    err=max(abs(v-(A+2*B*np.cos(freq))))
                    m=max(m,err)
                    if dt==.00125 and T==.02:print(h,law,tag,'estimated',c,d,'squared speeds',v,'speeds',np.sqrt(v))
                    assert err<.005
print('max squared-speed error',m)
