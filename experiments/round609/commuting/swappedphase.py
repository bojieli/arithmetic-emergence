from pathlib import Path
import equilibrium as E
E.b=sorted(E.h1)[1]
s=Path('refined.py').read_text().replace("f'{label}_uniform_5_500.npz'","f'{label}_swap_4_500.npz'").replace('if N>5:X=', 'if N>4:X=')
exec(s)
