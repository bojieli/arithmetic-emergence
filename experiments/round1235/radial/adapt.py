from scan import *
from pathlib import Path
txt=Path('spectra.py').read_text().split('coeff=np.array(')[0]
coef=[design(m,.2,.76) for m in masses]
Path('adapted.py').write_text(txt+'coeff=np.array('+repr(np.array(coef).tolist())+')\n')
