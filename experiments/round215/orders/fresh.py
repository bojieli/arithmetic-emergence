from pathlib import Path
s=Path('acquire.cpp').read_text()
for L in (14,18):
 t=s.replace('1728*M',f'{L*L*10}*M').replace('(x+12)%12*12+(y+12)%12)*12+(w+12)%12',f'(x+{L})%{L}*{L}+(y+{L})%{L})*10+(w+10)%10').replace('144*M',f'{L*10}*M').replace('12*M)%12',f'10*M)%{L}').replace('/M%12','/M%10').replace('w>=12','w>=10').replace('(z+120)%M','(z+252)%M').replace('(twist==3?(x*x)%5:twist*x)','(twist*x)')
 Path(f'fresh{L}.cpp').write_text(t)
