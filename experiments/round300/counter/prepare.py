from pathlib import Path
s=Path('base.py').read_text()
s=s[:s.index('families=')]+'''families=[[(1.0625,-1.0625),(1.,-1.),(1.0625,1.0625),(1.,1.),(0.,0.)]]*2
'''+s[s.index('def cell'):]
s=s.replace('[(1,2,8),(2,2,8),(4,2,8),(8,2,8),(8,2,16),(8,4,8)]','[(16,2,32),(16,2,16),(8,2,32),(8,2,16),(16,2,64),(32,2,32),(16,4,16)]')
s=s.replace('    w,k,k0=kinematic','    if j==4 or (D==4 and v*u>=0):continue\n    w,k,k0=kinematic')
s=s.replace('    cases.append(dict(family=family','    cases.append(dict(static={d:goals[family,4,d]["value"] for d in ((24,30) if family==0 else (18,28))},family=family')
s=s.replace(' return dict(params=p,cases=cases,quadrature=delta)',''' ranks=[(16,2,32),(16,2,16),(8,2,32),(8,2,16),(16,2,64),(32,2,32),(16,4,16)]
 cases.sort(key=lambda x:(ranks.index((x['L'],x['D'],x['sub'])),x['j'],x['family']))
 return dict(params=p,cases=cases,quadrature=delta)''')
Path('design.py').write_text(s)
