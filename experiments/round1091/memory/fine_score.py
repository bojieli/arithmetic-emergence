from pathlib import Path
import os,csv
p=Path('score.py').read_text().split('for mode in (')[0]
os.chdir('fine')
exec(p.replace("==90","==22"))
a=list(csv.DictReader(open('scores.csv')))
a+=[z for z in csv.DictReader(open('../final/scores.csv')) if z['d']=='4']
for z in sorted(a,key=lambda z:(z['mode'],z['d'],z['b'])):
 if z['window']=='30000' and z['floor']=='fixed':print(*[z[k] for k in ['mode','d','b','correct','opposite','median_j','p05_j','E100']])
