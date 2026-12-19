from pathlib import Path
s=Path('base.py').read_text()
s=s.replace('[(1,2,8),(2,2,8),(4,2,8),(8,2,8),(8,2,16),(8,4,8)]','[(16,2,16),(16,2,8),(16,2,32)]')
s=s.replace('    w,k,k0=kinematic','    if not family and (j not in (0,3,4) or sub==32):continue\n    w,k,k0=kinematic')
s=s.replace(' return dict(params=p,cases=cases,quadrature=delta)',' cases.sort(key=lambda x:(x["sub"]==32,1-x["family"],x["sub"]==8,x["j"]))\n return dict(params=p,cases=cases,quadrature=delta)')
Path('design.py').write_text(s)
