import json,subprocess as sp,tempfile
from pathlib import Path
with tempfile.TemporaryDirectory()as d:
 sp.run(['c++','-std=c++17','-O3','cover.cpp','-o',d+'/sim'],check=True)
 W=json.loads(Path('launch.json').read_text())[1]
 with open('raw.txt','w')as f:sp.run([d+'/sim'],input=' '.join(map(str,W)),text=True,stdout=f,check=True)
