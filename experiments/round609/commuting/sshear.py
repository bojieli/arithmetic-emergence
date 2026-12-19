from pathlib import Path
import equilibrium as E
E.b=sorted(E.h1)[1]
exec(Path('shear.py').read_text().replace('label}_uniform','label}_swap').replace('for N in [3,4,5]','for N in [4]'))
