from pathlib import Path
import hashlib
for line in Path('archive.sha256').read_text().splitlines():
    sha,name=line.split()
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==sha
