from pathlib import Path
s=Path('../../round134/audit/modes.cpp').read_text()
s=s[:s.index('struct Projection')]+s[s.index('int main()'):]
s=s.replace('wave=.22*spin','wave=.10*spin').replace('U c(W),prev(W),psi(25);','U psi(25);')
s=s[:s.index('   auto [A,da]')]+'''   auto [A,da]=profile(x+30,2.5); auto [D,dd]=profile(x-30,2.5);
   double om=hypot(omega,speed*wave),vel=speed*speed*wave/om;
   double Y=x+vel*30/speed,chirp=outmode?-om*om*om/(30*speed*omega*omega):0;
   double f=abs(Y)<18?pow(cos(tau*Y/72),2):0,df=abs(Y)<18?-tau/72*sin(tau*Y/36):0;
   Z wave0=polar(clock,wave*Y+.5*chirp*Y*Y);
   for(int m=0;m<25;m++){
    u[w*25+m].r=wave0*psi[m]*f;
    past[w*25+m].r=wave0*psi[m]*Z(-vel*df,-(om+vel*chirp*Y)*f)/H;
   }
'''+s[s.index('   if(a>=0)'):]
s=s[:s.index('   if(outmode)')]+Path('read.inc').read_text()+s[s.index('   R neutral(V)'):]
s=s.replace('n<=40*d','n<=170*d').replace('+c[i/25]*psi[i%25]','').replace('dr+(c[i/25]*psi[i%25]-t2*c[l/25]*psi[l%25])','dr')
s=s[:s.index('   for(int w=0;w<W;w++){\n    Z F=')]+'''   swap(past,u);
  }
 }
}
'''
Path('modes.cpp').write_text(s)
