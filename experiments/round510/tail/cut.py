from pathlib import Path
s=Path('run.py').read_text()
s=s[:s.index('def jobs')]+'''def jobs():
 for h,kind in [(2,'cut40'),(2,'cut70'),(2,'cut125'),(1,'cut70')]:
    if h==1:yield('aa',0,0,'rest',1,.1,1100)
    for j in (0,1,2,-2,-1):yield('ab',220,j,kind,h,.1,1100)
'''+s[s.index('def run(job)'):]
s=s.replace("(140 if kind=='far' else 100)","int(kind[3:])")
Path('scan.py').write_text(s)
