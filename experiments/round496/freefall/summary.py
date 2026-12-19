import csv
def table():
 rows=list(csv.DictReader(open('retarded.csv')))
 for r in rows:
    if r['width']!='40' or r['start'] not in ('900','450') or (r['start']=='450' and r['T']!='600'):continue
    if r['side']=='1' and r['p']!='ab':continue
    if r['T']=='600' and (r['h']!='1.5' or r['D']!='180'):continue
    print(*[r[k] for k in ('p','D','j','kind','h','dt','T','side')],*['%.5g'%float(r[k]) for k in ['mind','measured','scalar','retarded','kinetic','corrected','ratio','gradient']])
if __name__=='__main__':table()
