from tempfile import TemporaryDirectory
from pathlib import Path
import subprocess
with TemporaryDirectory()as tmp:
 exe=tmp+'/verify'
 subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off','bounds.cpp','-o',exe],check=True)
 data=subprocess.check_output([exe],text=True)
 print(data)
 Path('bounds.txt').write_text(data)
