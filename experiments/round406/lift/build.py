s=open('evolve.cpp').read().replace('B=25','B=125').replace('1100/h','300/h').replace('800/dt','200/dt')
s=s.replace('int i=j/5,z=j%5;', 'int i=(j/5)%5,z=j%5,y=j/25;').replace('b[(j+5)%25]-b[(j+20)%25]-b[5*i+(z+i)%5]-b[5*i+(z+5-i)%5]', 'b[y*25+(j+5)%25]-b[y*25+(j+20)%25]-b[((y+1)%5)*25+5*i+(z+i)%5]-b[((y+4)%5)*25+5*i+(z+5-i)%5]')
s=s[:s.index('   double e=0,err')]+'''   double sum=0;
   for(int i=1;i<N;i++)for(int j=0;j<25;j++){
    double avg=0;for(int y=0;y<5;y++)avg+=u[i*B+25*y+j]/5;
    for(int y=0;y<5;y++)sum+=pow(u[i*B+25*y+j]-avg,2);
   }
   printf("%g %.14g\\n",t*dt,sqrt(sum*h/125));
'''+s[s.index('  }\n  for(int k=B;'):]
open('inst.cpp','w').write(s)
