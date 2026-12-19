"""Preserve R1229 total-density columns as well as the neutral-subtracted diagnostics."""
from pathlib import Path
src=Path('launch.py').read_text()
src=src.replace('def cases():', '''s=s.replace('dens[i]=e;', 'contrast[i]=e;').replace('auto read=[&]', 'vector<double> contrast(n);auto read=[&]').replace('loc+=dens[l];', 'loc+=contrast[l];')
def cases():''').replace("np.savez_compressed(name(q),q=z,ref=ref)","assert np.allclose(np.load(name(q))['q'],z,rtol=0,atol=1e-9)")
src=src.replace("print(q,'archive max'", "np.savez_compressed(name(q),q=z,ref=ref)\n        print(q,'archive max'")
exec(src)
