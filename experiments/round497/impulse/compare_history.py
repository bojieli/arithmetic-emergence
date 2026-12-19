import csv
from pathlib import Path
src=list(csv.DictReader(open('history.csv')))
for key in ['track','e150','e100']:
 print('readout',key)
 for h in ['1','0.75']:
    for v in ['0.02','0.04']:
        for D in ['0','120','240','480']:
            for style in (['cal','wide'] if key=='track' else ['ec']):
                two=[r for r in src if r['style']==style and r['key']==key and r['v']==v and r['D']==D and r['h']==h and r['start']=='0' and r['end']==str(min(600,720-int(D)))]
                if len(two)!=2: continue
                print(style,h,v,D,'speed',*[round(float(r['vel']),6) for r in two],'ppm',*[round(float(r['err'])*1e6,3) for r in two],'pct',*[round(float(r['fraction'])*100,3) for r in two],'max',*[round(float(r['max'])*100,3) for r in two])
