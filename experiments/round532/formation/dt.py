from pathlib import Path
import sys
sys.argv=['projection.py','half','221','224']
s=Path('projection.py').read_text()
s=s.replace("exec(src)\n\"\"\"","src=src.replace(\"'.2','2'\",\"'.1','2'\").replace('cloud','smaller')\nexec(src)\n\"\"\"")
s=s.replace("Path('run.py').read_text()", "Path('run.py').read_text().replace('ThreadPoolExecutor(3)','ThreadPoolExecutor(2)')")
assert 'smaller' in s
exec(s)
