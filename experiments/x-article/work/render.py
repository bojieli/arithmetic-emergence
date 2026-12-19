from pathlib import Path
import subprocess,shutil
for src,asset in zip(('cover','01','02','trace','03','04'),('00-cover','01-four-spaces','02-counting','03-weak-echo','04-cancellation','05-two-tones')):
    p=Path('work')/(src+'.svg')
    assert '<script' not in p.read_text()
    shutil.copyfile(p,Path('source')/(asset+'.svg'))
    subprocess.run(['rsvg-convert',str(p),'-o','assets/'+asset+'.png'],check=True)
    subprocess.run(['magick','assets/'+asset+'.png','-resize','640x','work/'+src+'-check.png'],check=True)
