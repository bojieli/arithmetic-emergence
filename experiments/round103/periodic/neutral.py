from pathlib import Path
src=Path('original')
s=(src/'matter.cu').read_text().replace('struct Modes{double v[6];','struct Modes{double v[11];')
s=s.replace('const double*p,Modes*out){','const double*p,const double*B,int t,Modes*out){')
s=s.replace('  auto z=harmonic2(u,a)',Path('neutral.inc').read_text()+'  auto z=harmonic2(u,a)')
s=s.replace('for(int j=0;j<6;j++){\n  double v=reduce(s.v[j]);','for(int j=0;j<11;j++){\n  double v=reduce(s.v[j]);')
s=s.replace('256>>>(c,u,p,bands);','256>>>(c,u,p,B,t,bands);')
s=s.replace('for(int j=0;j<6;j++)if(j<2||inside)','for(int j=0;j<11;j++)if(j<2||(j>=6&&j<9)||inside)')
s=s.replace('    for(double a:sum.v)cout<<" "<<.008*a;','    for(int j=0;j<6;j++)cout<<" "<<.008*sum.v[j];')
s=s.replace('    last=center;', '''    cout<<"momentum "<<t;
    for(int j=6;j<11;j++)cout<<" "<<.008*sum.v[j];
    cout<<"\\n";
    last=center;''')
assert 'c,u,p,B,t,bands' in s and 'momentum ' in s and 'j>=6' in s
Path('matter.cu').write_text(s)
Path('launch.py').write_text((src/'launch.py').read_text().replace('extended.sha256','neutral.sha256'))
