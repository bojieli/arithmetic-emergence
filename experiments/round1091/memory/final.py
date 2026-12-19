from pathlib import Path
s=Path('evolve.cu').read_text().replace('int d,bit,h,L;double dt,W,A','int d,bit,L;double h,dt,W,A').replace('%63s%d%d%d%lf','%63s%d%d%lf%lf').replace(',.25*dt*pow',',(d==1?0.:.25)*dt*pow')
Path('refine.cu').write_text(s)
for j in range(4):
 d=1 if j<2 else 4
 v='2 .1 44000' if d==1 else '.5 .05 3200'
 Path(f'last{j}').write_text(f'peak {d} {1-2*(j%2)} {v} 70 0.0092081510158456\n')
