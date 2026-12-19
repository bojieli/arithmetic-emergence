from pathlib import Path
s=Path('../../round858/memory/nonlinear.cpp').read_text()
s=s.replace('#include "foldbase.cpp"','#include "../../round858/memory/foldbase.cpp"').replace('min(L-2,int((1.16*(T-t)+150)/h))','L-2')
Path('long.cpp').write_text(s)
