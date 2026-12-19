from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
 from score import *
import subprocess,tempfile
with tempfile.TemporaryDirectory() as d:
 exe=d+'/clock'
 subprocess.run(['c++','-O3','-std=c++17','clock.cpp','-o',exe],check=True)
 subprocess.run([exe],check=True)
xx=array('d',Path('clock.bin').read_bytes())
for m in [31,4]:
 t={xx[j+1]:list(xx[j:j+7])for j in range(0,len(xx),7)if xx[j]==m}
 slopes=[(rr[m,11][i][4]-rr[m,0][i][4])/.001 for i in active]
 print(m,'linear shift slope',fmt(quant([t[i][2]for i in active])),'observed',fmt(quant(slopes)))
 print('jitter limits',fmt(quant([.005/t[i][5]for i in active])),fmt(quant([.09/t[i][6]for i in active])))
 print('linear mag slope',fmt(quant([abs(t[i][3])for i in active])))
