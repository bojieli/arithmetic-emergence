from pathlib import Path
s=Path('../../round1674/synthesis/remote.py').read_text().split('def sample')[0]
s=s.replace('  if new:F,G','  if new==2:F,G=[k*incident(T+1204,radius,width,2000,2) for k in (1,10)]\n  elif new:F,G').replace('.47915742374995507*(1-15*u*u) if null else 1','0.2759827722589696*(1-34*u*u+323/3*u**4) if null==2 else (.47915742374995507*(1-15*u*u) if null else 1)')
Path('remote.py').write_text(s+Path('sample.txt').read_text())
