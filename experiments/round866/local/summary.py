import csv,numpy as np
def load(f):return list(csv.DictReader(open(f+'.csv')))
e=load('errors');m=load('masks')
for end in ['200','240']:
 for tr in ['axis','K55','R24']:
    print(end,tr,'k g maxpos maxphase maxendpoint slips endpointSlips countError')
    for k,g in [('0','0'),('.25','0')]+[(k,g)for k in ['.40','.48']for g in ['0','.0003','-.0003']]+[('*','*')]:
        a=[z for z in e if z['end']==end and z['tr']==tr and (k=='*' or(z['k']==k and z['g']==g))]
        print(k,g,*(f'{max(abs(float(q[key])) for q in a):.5f}'for key in ['pos','peak','err']),*(sum(int(q[key]) for q in a) for key in ['slip','endSlip','wrong']))
print('k lo median and 5/95 percentiles (%) accel, phase, plain; passA passC both rate')
for k in ['.40','.48']:
 for lo in ['40','60']:
    a=[q for q in m if q['k']==k and q['lo']==lo]
    x=np.array([[float(q[key])for key in ['accErr','phaseErr','plainErr','rateErr']]for q in a])
    print(k,lo,np.round(100*np.percentile(x,[50,5,95],axis=0),3),np.sum(abs(x[:,0])<.02),np.sum(abs(x[:,1])<.05),np.sum((abs(x[:,1])<.05)&(abs(x[:,0])<.02)),np.sum(abs(x[:,3])<.003))
for src in ['responses','plane']:
    for q in load(src):
        print(src,q['tr'],q['k'],q['lo'],*(round(100*float(q[key]),4) for key in ['accErr','phaseErr']))
