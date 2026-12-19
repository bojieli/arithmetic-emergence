import hashlib,sys
from pathlib import Path
for path in sys.argv[1:]:
 for line in Path(path).read_text().splitlines():
  digest,name=line.split()
  if hashlib.sha256(Path(name).read_bytes()).hexdigest()!=digest:raise ValueError(name)
 print('verified',path)
