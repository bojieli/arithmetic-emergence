"""Build the release archive from sources and compact observations. All binary intermediates are regenerated."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
names=sorted(p for p in Path('.').iterdir()if p.is_file()and p.suffix in {'.md','.sh','.cpp','.inc','.py','.txt','.json','.sha256','.gz'}or p.name=='clock.log')
with ZipFile('quiet.zip','w',compression=ZIP_DEFLATED,compresslevel=6)as z:
 for p in names:z.write(p,'quiet/'+p.name)
Path('release.list').write_text(''.join(p.name+'\n' for p in names))
