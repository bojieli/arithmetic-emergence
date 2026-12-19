from pathlib import Path
s=Path('native.cpp').read_text()
s=s.replace('C=125','C=25').replace('((x+5)%5*5+(y+5)%5)*5','((x+5)%5)*5')
s=s.replace('assert(in);','assert(in);if(c%5==4)in.seekg(20*1601*sizeof(double),ios::cur);')
s=s.replace('for(int y=0;y<5;y++)','for(int y=0;y<1;y++)').replace('a<25;a++','a<5;a++')
Path('symcorr.cpp').write_text(s)
s=Path('nativetime.py').read_text().replace('nat_{f}', 'nat_purey{f}').replace('240','320').replace('./native','./symcorr').replace('420000','300000').replace("['mixed','pure']","['pure']").replace('ThreadPoolExecutor(6)','ThreadPoolExecutor(1)')
Path('symcorr.py').write_text(s)
