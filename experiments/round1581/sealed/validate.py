from pathlib import Path
import tempfile,csv
src=Path('score.py').read_text()
with tempfile.TemporaryDirectory() as d:
 src=src.replace("folder=Path('forecasts')",f"folder=Path('{d}')").replace('67.5,247.5,157.5,337.5','11.25,191.25,123.75,303.75').replace("root=Path('.')","root=Path('../../round1533/offaxis')").replace('round1582/complement','round1534/offaxis')
 g={}
 exec(src[:src.index("print(len(paired)")],g)
 def key(r):return tuple(float(r[k]) for k in ['h','dt','direction','eps','angle'])+(r['band'],)
 ref={key(r):r for r in csv.DictReader(open('../../round1580/harmonics/summary.csv'))}
 errors=[abs(float(ref[key(r)][k])-r[k]) for r in g['paired'] if key(r) in ref for k in ('average','coverage','oldMean','oldCoverage','missedLarge','retainedCensored')]
 print(len(errors),'comparisons',max(errors))
 assert len(errors)>=24 and max(errors)<1e-8
