import csv
rows=list(csv.DictReader(open('../../round496/freefall/retarded.csv')))
for r in rows:
 if r['D']=='220' and r['j']=='0' and r['width']=='40' and r['h']=='2' and r['start']=='900' and r['kind']=='pair' and (r['p']=='ab' or r['side']=='0'):
    print(r['p'],r['side'],r['dt'],(float(r['retarded'])-float(r['scalar']))*1e6,float(r['corrected'])*1e6)
