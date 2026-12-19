import sys
from pathlib import Path
sys.path.insert(0,'../../round1126/axial')
from track import check
for p in ['compact/matched5','../../round1126/axial/compact/axial5']:
    print(p)
    check(.5,Path('../../round1123/timestep/compact/rest'),Path(p))
