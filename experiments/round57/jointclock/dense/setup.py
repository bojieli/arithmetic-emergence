from pathlib import Path
s=Path('../clock.cu').read_text()
s=s.replace('argc!=3','argc!=4').replace(' int axis=',' int age=atoi(argv[3]);int axis=').replace('frames=(T+300)/2+1','frames=T+age+1').replace('int j=(t+300)/2','int j=t+age').replace(' for(int t=-300;t<=T;t++)',' for(int t=-age;t<=T;t++)').replace('if(t%2==0)for','for').replace('centers+150,4','centers+age,R').replace('l<2?0:150','l<2?0:age').replace('.4*j-60','.2*(j-age)')
s=s.replace(' apply<<<nb,256>>>(graph,U,',' for(int R:{4,6,8}){\n apply<<<nb,256>>>(graph,U,').replace('  printf("%d %.6g','  printf("%d ",R);printf("%d %.6g')
s=s.rstrip()+'\n}\n'
Path('clock.cu').write_text(s)
t=Path('../launch.py').read_text().replace('(-1,0,1,2)','(-1,-2,0,1,2)').replace("0 if d<0 else .35}","0 if d<0 else .35} {283 if d==-2 else 300}").replace('/tmp/r57joint','/tmp/r57dense')
Path('launch.py').write_text(t)
