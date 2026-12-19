from pathlib import Path
s=Path('rank.py').read_text().split('if rows:')[0].replace('width=11.39 if float(w)<.4 else 17.52','width=9.90151573774035')
exec(s)
wr=csv.DictWriter(open('C.csv','w'),fieldnames=rows[0].keys());wr.writeheader();wr.writerows(rows)
