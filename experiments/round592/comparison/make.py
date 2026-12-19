from pathlib import Path
s=Path('../../round567/neutral/1.02/evolve.cu').read_text()
s=s[:s.index(' double neutral=0;')]+''' auto mean=[&](int yy,int xx){
  double u=0;
  for(int b=0;b<5;b++)u+=fld(yy*25+xx*5+b);
  return u*.2;
 };
 auto ring=[&](int j){
  return mean(y,(a+j)%5)+mean(y,(a+5-j)%5)+mean((y+j)%5,a)+mean((y+5-j)%5,a);
 };
 acc-=(1+v)*(ring(1)-ring(2))*(1./16);
'''+s[s.index(' old[c]=init'):]
Path('evolve.cu').write_text(s)
v=Path('../../round567/neutral/validate.py').read_text()
v=v[:v.index('  spatial+=')]+v[v.index('  l,m,z='):]
v=v.replace('  expected=','''  b=a.mean(axis=2,keepdims=True)
  grad+=(1+x)*sum(np.roll(b,d,i)-np.roll(b,2*d,i) for d in (-1,1) for i in (0,1))/16
  expected=''')
Path('validate.py').write_text(v)
s=Path('../../round567/neutral/long.py').read_text()
s=s[:s.index(' for i in range(0,125,5)')]+''' if eps==1:
  Y=X.reshape(2,5,5,5,nr,nz)
  neutral=Y.mean(3)
  for i in range(5):
   for j in range(5):
    Y[:,i,j]+=(neutral[:,2*i%5,2*j%5]-neutral[:,i,j])[:,None]
  del neutral,Y
'''+s[s.index(" print(name,'ready'"):]
Path('long.py').write_text(s.replace('run(2100','run(1000'))
