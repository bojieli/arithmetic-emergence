from pathlib import Path
s=Path('../../round1268/band/band.cu').read_text().replace('[102]','[160]').replace('[52]','[160]').replace('[96]','[24]').replace('B=96','B=24')
s=s.replace('0,2,4,6,7,9,10,12','6,7,9,10').replace('h/8','h/4').replace('h%8','h%4')
s=s[:s.index('   double w=mode')]+'   double w=k==K-mode;\n'+s[s.index('   weight[k]'):]
s=s.replace('mode==0?0:pow','pow')
Path('ladder.cu').write_text(s)
