from pathlib import Path
s=Path('parent.cpp').read_text()
s=s.replace('for(int t=0;t<5*d*time+2;t++){','''auto send=[&](){double a[5];for(int j=0;j<5;j++)a[j]=q[j]/amp;if(fwrite(a,8,5,stdout)!=5)exit(1);};
 send();
 for(int t=0;t<5*d*time;t++){''')
k=s.index('  for(int tau:')
s=s[:k]+'''  if((t+1)%(5*d/8)==0)send();
'''+s[s.index(' }\n}',k):]
s=s.replace('{1,4,16,32,64}','{8,16,32,64,128}')
Path('model.cpp').write_text(s)
