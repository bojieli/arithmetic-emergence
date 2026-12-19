from pathlib import Path
s=Path('run.py').read_text().split('def task')[0]
s=s.replace('def coeff(r,eps,speed,frac):','def coeff(r,eps,jwind,frac):\n    speed=0.')
s=s[:s.index('    lo=0.')]+'''    q=2*pi*jwind*eps/600
    v=mode(q)[1];speed=v/c;boost=1/sqrt(1-speed**2)
'''+s[s.index('    w,u,Dw'):]
Path('kinematics.py').write_text(s)
