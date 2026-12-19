from pathlib import Path
s=Path('run.py').read_text().replace('(73,10.5,2.92)','(73,10.5,2.92),(47,9,.7),(69,14,-1.27)').replace("'./pulse'","'./drive'").replace('scores.csv','local.csv').replace('enumerate(cases)','enumerate(cases[14:],14)')
exec(s)
