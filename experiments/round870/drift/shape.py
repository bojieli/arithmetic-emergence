from pathlib import Path
import sys,subprocess
rdir=Path('../../round858/memory')
src=(rdir/'fold.cpp').read_text().replace('"foldbase.cpp"','"../../round858/memory/foldbase.cpp"')
for tag,d in [('early',-120),('late',210)]:
 text=src.replace('t-270',f't-{270+d}').replace('t-390',f't-{390+d}').replace('t-r>=450',f't-r>={450+d}').replace('t+r<=270',f't+r<={270+d}')
 Path(tag+'.cpp').write_text(text)
 subprocess.run(f'clang++ -std=c++17 -O3 -mcpu=native -ffast-math -Wno-return-type {tag}.cpp -o {tag}',shell=True,check=True)
