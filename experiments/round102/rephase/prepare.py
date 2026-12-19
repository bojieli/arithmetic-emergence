from pathlib import Path
from sensor import alter
src=Path('../../round97/translation')
alter(src)
Path('cases.json').write_text((src/'cases.json').read_text())
