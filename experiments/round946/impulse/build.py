from pathlib import Path
src=Path('../../round911/transfer/scatter.cpp').read_text().split('void translate(')[0]
src+=Path('body.cpp').read_text()
Path('impulse.cpp').write_text(src)
