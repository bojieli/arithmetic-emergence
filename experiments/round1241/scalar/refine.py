from pathlib import Path
s=Path('shell.py').read_text().replace("base=Path",'''s=s.replace("lround(.5/dt)", "lround(.125/dt)").replace("%.2f,","%.4f,")
base=Path''').replace("for h in (1,.5,.25):","for h in (.25,):").replace("'data'","'cadence'")
exec(s)
