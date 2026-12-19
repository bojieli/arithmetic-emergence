from pathlib import Path
s=Path('../../round1001/gauge/energy.cpp').read_text()
s=s.replace(' double gain=0;', ' double offset=atof(argv[4]);double gain=0;').replace('hypot((j-m)*h,rho)','hypot((j-m)*h-offset,rho)').replace('for(int mode=0;mode<9;mode++){','for(int mode:{8,3}){')
s=s.replace('fwrite(b+k,8,1,stdout);','')
i=s.index('     double oddx=');j=s.index('   prev.swap',i)
s=s[:i]+'''    }
   }
'''+s[j:]
s=s.replace('  for(int k=0;k<N;k++)res[15]+=out[k]*out[k]/acc[k];','').replace('  for(int k=0;k<N;k++)out[k]/=acc[k];','').replace('  fwrite(out.data(),8,N,stdout);','')
Path('scan.cpp').write_text(s)
