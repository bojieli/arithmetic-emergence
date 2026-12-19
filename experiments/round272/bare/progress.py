from pathlib import Path
from tempfile import TemporaryDirectory
import shutil,os
import run,review
parts=[]
for p in sorted(Path('.').glob('part*.txt')):
 lines=p.read_text().splitlines();parts+=lines[:len(lines)//228*228]
with TemporaryDirectory() as d:
 for name in ('schedule.json','forecast.txt'):shutil.copy(name,d)
 os.chdir(d);Path('raw.txt').write_text('\n'.join(parts)+'\n')
 rows=run.calculate(True)
 review.summarize(rows)
