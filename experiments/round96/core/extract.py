from pathlib import Path
import json
Path('large.json').write_text(json.dumps([[list(map(float,line.split())) for line in Path(f'../../round90/persistence/packet{i}.txt').read_text().splitlines()] for i in [4,7]])+'\n')
