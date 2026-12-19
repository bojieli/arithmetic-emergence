from pathlib import Path
s=Path('../../round58/finite/test.cu').read_text()
s=s.replace('cos(TAU*angle/5)','cos(tick==0?TAU*angle/5:TAU*a*(x%5)/5+TAU*phase/4)')
s=s.replace('3,7,27,52,102,122,182,242','182,197,212,227,242,257,272,287,302').replace('sizeof(Center)*9','sizeof(Center)*10').replace('Center cen[9]','Center cen[10]').replace('pos<=8','pos<=9').replace('t<=242','t<=302').replace('t<242','t<302').replace('8ULL*m*n*8','8ULL*m*n*9')
s=s.replace('int K=m*n*8','int K=m*n*9')
s=s.replace('for(int j=-31;j<125;j++){','for(int j=-26;j<100;j++){')
i=s.index('   int a=j>=0');s=s[:i]+'''   int a=j>=0?j/20:(j>=-20?(j+20)/4:-1),b=j>=0?j/4%5:(j>=-25&&j<-20?j+25:-1),phase=j>=0?j%4:(j>=-20?(j+20)%4:0);
'''+s[s.index('   if(blank)',i):]
s=s[:s.index('   if(j<0)')]+'''   for(int i=0;i<9;i++){
    printf("%d %d %d %d %d",blank,a,b,phase,times[i]-2);
    for(int site=0;site<m*n;site++){
     double x=.2*remainder(double(site%m),double(m)),w=site/m;
     double dw=.2*remainder(w-cen[i+1].w,double(n));
     if(x*x+dw*dw<=25)printf(" %.17g",field[i*m*n+site]);
    }
    puts("");
   }
   fflush(stdout);
  }
 }
}
'''
Path('test.cu').write_text(s)
