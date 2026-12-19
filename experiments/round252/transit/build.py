from pathlib import Path
s=Path('parent.cu').read_text()
s=s.replace('NS=N+18*A','NS=N+20*A').replace('start+k/A-9','start+k/A-10').replace('id+4*A','id+5*A').replace('id/A+4','id/A+5')
s=s.replace('F+=mu*dz;','if(k<2)F+=K*(b+a*rsqrt(1.+a*a))*dz;').replace('E+=.5*weight*(dz*dz+.5*(dx*dx+dy*dy));','E+=.25*weight*(dx*dx+dy*dy);if(k<2)E+=.5*K*dz*dz;')
s=s.replace('rx+=H*(2*q.x-r.x-s.x);ry+=H*(2*q.y-r.y-s.y);','''rx+=H*(2*q.x-r.x-s.x);ry+=H*(2*q.y-r.y-s.y);
  for(int j=-5;j<=5;j+=10){
   double a=S[neighbor(id+5*A,x,y,id/A+5,axis,j)];
   double dz=z-a;
   F+=H*(b+a*rsqrt(1.+a*a))*dz;E+=.5*H*dz*dz;
  }''')
Path('model.cu').write_text(s)
