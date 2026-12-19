from pathlib import Path
base=Path('../../round1643/incident')
for f in ('jobs.py','launch.py','fetch.py','coupling.cu'):
 s=(base/f).read_text().replace('ae1643','ae1645').replace('ae1642','ae1643').replace('288.','576.')
 Path(f).write_text(s)
