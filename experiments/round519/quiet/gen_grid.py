from pathlib import Path
s=Path('perturb.cpp').read_text().replace('fwrite(y,8,10,stdout);','''fwrite(y,8,10,stdout);
       for(int j=0;j<5;j++){
          y[j]=(1.5*now[L+25+j]-.15*now[L+50+j]+now[L+75+j]/90)/(h*h);
          y[j+5]=(-13.*now[25+j]/12+2.*now[50+j]/3-now[75+j]/12)/(h*h*h);
       }
       for(int j=0;j<10;j++)record[j]=y[j];
''').replace('double f=hist','double record[10],f=hist').replace('fwrite(&M,8,1,stdout);','fwrite(&M,8,1,stdout);fwrite(record,8,10,stdout);')
Path('grid.cpp').write_text(s)
