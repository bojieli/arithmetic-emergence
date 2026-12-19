from pathlib import Path
import os,sys,csv
subset=Path(sys.argv[1]);os.chdir(subset)
if subset.name=='extra':
 prog=Path('../score.py').read_text().replace('==90','==40').replace("'rms','random','norm','narrow','space','time','wide'","'rms','narrow'")
 verify=Path('../verify.py').read_text().split('\n',1)[1]
 exec(prog+'\n'+verify)
else:
 prog=Path('../score.py').read_text().replace('==90','==64').split('for mode in (')[0]
 exec(prog)
for key,g in itertools.groupby(sorted(csv.DictReader(open('scores.csv')),key=lambda x:(x['mode'],x['floor'],x['d'])),key=lambda x:(x['mode'],x['floor'])):
 vals=[x for x in g if int(x['window'])==30000]
 if key[1]!='fixed' and subset.name!='.':continue
 passes=[d for d in range(1,6) if sum(int(x['correct'])>=96 and int(x['opposite'])==0 for x in vals if int(x['d'])==d)==2]
 print(key,passes)
