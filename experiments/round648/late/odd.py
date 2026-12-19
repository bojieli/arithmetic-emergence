from pathlib import Path
s=Path('../../round641/native/pencil.py').read_text().rsplit('if __name__',1)[0]
s=s[:s.index(' intro=')]+'''
 intro=[(0,.39459),(0,.406)]
'''+s[s.index(' for mode,om in intro:'):]
s=s.replace('1j*om+(2.4e-5 if odd else 5e-6)','1j*om+1e-5').replace("name=f'{label}_{h}_{dt}_{odd}_{om}'","name=f'odd{om}'").replace("x=xx[0]/r[0],","x=xx,")
exec(s)
solve_case((0,.05,1,180,1))
