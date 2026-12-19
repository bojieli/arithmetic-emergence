from pathlib import Path
s=Path('parent.cpp').read_text()
s=s.replace('  if(abs(t+1-5*d*time)<=2)printf("%s %d %.9g %d %d %.17g','  for(int tau:{20,28,32,36,56})if(abs(t+1-5*d*tau)<=2)printf("%s %d %.9g %d %d %d %.17g').replace('int(nl),t+1-5*d*time','int(nl),tau,t+1-5*d*tau')
s=s.replace('1,2,4,8,16,32,64','1,4,16,32,64').replace('.001,.01,-.001,-.01','.01,-.01')
Path('response.cpp').write_text(s)
