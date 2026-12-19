from stationary import *
src=Path('stationary.py').read_text().split('def trial(job):')[1].split("if __name__")[0]
exec('def trial(job):'+src.replace("'weak' if w>.4 else 'mixed'","str(w)"))
for p in sorted(glob.glob('../../round486/mixed/rawm0.41*.npz')):
 trial((p,1000,4))
