from pathlib import Path
for f in ['jobs.py','launch.py','fetch.py','coupling.cu','analyze.py','validate.py']:
 src=(Path('../../round1617/moment')/f).read_text()
 Path(f).write_text(src.replace('ae1617','ae1637').replace('ae1614','ae1625').replace('576','288'))
