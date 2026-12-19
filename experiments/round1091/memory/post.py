from pathlib import Path
import os
p=Path('score.py').read_text().split('for mode in (')[0]
os.chdir('final');exec(p.replace('==90','==4'))
for key,x in sorted(D.items()):
 print(key,'energy ratio min,max',min(x[::10,4])/x[0,4],max(x[::10,4])/x[0,4])
