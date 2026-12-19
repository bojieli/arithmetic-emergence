from pathlib import Path
s=Path('collision.py').read_text().replace('for sign in [1,-1]:','for sign in [1]:').replace('z0=sign*.00010+1j*(.00905-.4*delta)','z0=.000001+1j*(2*(.0090496-.1336*delta)-refs[round(delta,8)])')
refs={round(float(t[2]),8):complex(t[4]).imag for line in open("edges.txt") if line.startswith("collision") for t in [line.split()] if complex(t[4]).real<0}
s=s[:s.index(" jobs=[")]+"""
 jobs=[(d,.5) for d in refs]
 with ProcessPoolExecutor(2) as pool:list(pool.map(run,jobs))
"""
exec(s)
