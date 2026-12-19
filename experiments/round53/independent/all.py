"""Offline reconstruction of all scores from stored histories and frozen predictions."""
import run,score_energy,score_initial,analyze_volume,json
from pathlib import Path
if __name__=='__main__':
 for h in sorted(Path('.').glob('*.sha256')):run.verify(h.stem)
 out={name:run.score(name) for name in ['discovery','extension']}
 Path('results.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
 score_energy.compare()
 score_initial.evaluate()
 analyze_volume.evaluate()
