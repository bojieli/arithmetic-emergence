from run import *
import csv
for k in ['21','12']:
    rows=list(csv.DictReader(open(k+'/scores.csv')))
    for h in (1,.5):
        for method in ['positive','raw']:
            for sign in ['pos','neg','odd','even']:
                vals=[r for r in rows if r['h']==str(h) and r['sign']==sign and r['method']==method and r['start']=='0' and r['lag']=='360']
                if not vals:continue
                worst=max(vals,key=lambda r:abs(float(r['peak'])))
                print(k,h,method,sign,'peaks',*[round(float(r['peak']),3) for r in vals],'worst endpoints',worst['l'],worst['r'],'max age',round(max(float(r['age']) for r in vals),5),'first',min(float(r['first']) for r in vals))
