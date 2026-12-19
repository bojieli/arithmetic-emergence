from pathlib import Path
import sys
where=sys.argv.pop(1)
rdir=Path('../../round858/memory')
cmd=(rdir/'fold.py').read_text().replace("Path('long.py')","(rdir/'long.py')").replace("'./fold'","'./'+where").replace("fn=f'fold_","fn=f'"+where+"_")
exec(cmd)
