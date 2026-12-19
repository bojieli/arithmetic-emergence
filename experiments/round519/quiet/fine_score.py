from pathlib import Path
import glob
exec(Path('fourth_score.py').read_text().split('for f in sorted')[0])
for f in sorted(glob.glob('fine/g_*.npz')+glob.glob('g_700d100*.npz')):
 r=score(f)
 print(f,*[f'{r[key]:.7g}' for key in ['lag','obs','end','mean','worst','offset','sep','peak','energy']])
