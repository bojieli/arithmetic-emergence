from tempfile import TemporaryDirectory
from subprocess import check_output,run
from pathlib import Path
with TemporaryDirectory()as d:
 run(['c++','-std=c++17','-ffp-contract=off','-O3','check.cpp','-o',d+'/verify'],check=True)
 data=check_output([d+'/verify'],text=True)
 print(data)
 Path('checks.txt').write_text(data)
