from crossing import *
import csv
def read(f):return list(csv.DictReader(open(f+'.csv')))
r=read('events');d=read('tracks')
for k in keys:
    a=[z for z in d if z['k']==k]
    print(k,'min power,min,max step,min turns',min(float(z['minPower'])for z in a),min(float(z['minStep'])for z in a),max(float(z['maxStep'])for z in a),min(float(z['cycles'])for z in a))
    print('kick lo division kind mode denseH denseErr sparseMedH err5/50/95 pass valid')
    for lo in ['3','2']:
        for division in ['1','4','8']:
            for kind in ['angle','line','paired']:
                a=[z for z in r if (z['k'],z['lo'],z['division'],z['kind'])==(k,lo,division,kind)]
                b=a[0]
                for mode in ['local','independent','thin']:
                    sparse=[z for z in a if z['mode']==mode and z['rep']!='-1']
                    if not sparse:continue
                    f=np.array([float(z['err'])for z in sparse])
                    if not np.any(np.isfinite(f)): print(k,lo,division,kind,mode,"no valid masks");continue
                    print(k,lo,division,kind,mode,round(float(b['H']),5),round(float(b['err'])*100,4),round(np.nanmedian([float(z['H'])for z in sparse]),4),np.round(np.nanpercentile(f,[5,50,95])*100,2),sum(abs(f)<.02),sum(np.isfinite(f)))
