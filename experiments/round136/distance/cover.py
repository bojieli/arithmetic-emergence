from pathlib import Path
s=Path('sweep.py').read_text()
s=s[:s.index('jobs=')]+'''jobs=[(8,1,a,b,1,1,.25,420,.15,9)for a,b in [(2,b)for b in range(5)]+[(-1,2)]]
'''+s[s.index('with tempfile.TemporaryDirectory()'):]
exec(s.replace('10*d*atoi(argv[10])','70*d').replace('10*j[0]*j[-1]','70*j[0]').replace('distance.json','cover.json'))
