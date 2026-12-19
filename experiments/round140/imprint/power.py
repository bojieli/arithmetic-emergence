from pathlib import Path
s=Path('smooth.py').read_text()
s=s[:s.rindex('exec(s)')]
exec(s)
s=s[:s.index('jobs=')]+'''s=s.replace('double A=.25*','double A=1.5*').replace(',D=.25*',',D=1.5*')
jobs=[(8,1,a,b,1,1,.001,120,.15,1)for a in range(-1,5)for b in range(-1,5)]
jobs+=[(8,1,-1,-1,0,1,.001,120,.15,1)]
jobs+=[(8,1,2,b,1,1,0,120,.15,1)for b in range(5)]
'''+s[s.index('with tempfile.'):]
exec(s.replace("out/'smooth.json'","out/'power.json'"))
