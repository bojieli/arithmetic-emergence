import subprocess as sp,tempfile
from pathlib import Path
s=Path('../../round147/spectrum/transfer.cpp').read_text()
s=s[:s.index('  if(n%4')]+'''  if(n==0||n==1176){
    C v{};
    for(int j=-36;j<=36;j++)v+=u[N/2+j]*kernels[1][36+j];
    cout<<n<<" "<<z[1]<<" "<<real(v)<<" "<<imag(v)<<" "<<c<<endl;
  }
'''+s[s.index('  double kick='):]
s=s.replace('n<=1600','n<=1176')
Path('forecast.cpp').write_text(s)
with tempfile.TemporaryDirectory()as tmp:
 exe=tmp+'/f'
 sp.run(['c++','-O3','-std=c++17','forecast.cpp','-o',exe],check=True)
 Path('forecast.txt').write_bytes(sp.check_output([exe]))
s=s.replace('    C v{};', '''    for(int j=-36;j<=36;j++)cout<<real(u[N/2+j])<<" "<<imag(u[N/2+j])<<" ";
    cout<<endl;
    continue;
    C v{};''').replace('    continue;','')
s=s.replace('cout<<n<<','if(false)cout<<n<<')
Path('templates.cpp').write_text(s)
with tempfile.TemporaryDirectory()as tmp:
 exe=tmp+'/templates'
 sp.run(['c++','-O3','-std=c++17','templates.cpp','-o',exe],check=True)
 Path('templates.txt').write_bytes(sp.check_output([exe]))
