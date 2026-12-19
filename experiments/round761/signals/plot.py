import numpy as np
from pathlib import Path
import json
series=[]
for label,folder,tag,col in [('Tapered tail','756/echo','tour','#19787d'),('Outgoing shell','757/direction','1_tour','#3063c4'),('Inward shell','757/direction','-1_tour','#b05525'),('Zero initial mean','759/zero','tour','#9d3c82'),('Linear control','760/linear','tour','#677581')]:
 paths=[Path(f'../../round{folder}/{tag}_{d}_.08.csv') for d in (200,240)]
 if not all(p.is_file() for p in paths):continue
 series.append(dict(label=label,c=col,ys=[np.loadtxt(p,delimiter=',')[:,1:].mean(1).round(7).tolist() for p in paths]))
assert len(series)>=4
html=Path('template.html').read_text().replace('DATA_HERE',json.dumps(series))
Path('signals.html').write_text(html)
print([s['label'] for s in series])
