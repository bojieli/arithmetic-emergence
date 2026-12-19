from pathlib import Path
s=Path('radial.cpp').read_text().replace('s[9]+=chi*acc*acc;', 's[9]+=(chi-R*d)*acc*acc;').replace('it*dt>=30000','it*dt>=30000').replace('60+60*l','80+40*l').replace('s[7]-=d*u;', 's[7]-=d*u;')
# u=r(X-1), p=u_t, T in radial coordinates reduces to r u_r on u.
# Replace A,U in additional controls by independent endpoint corrections.
s=s.replace('s[7]-=d*u;', '''s[7]-=d*u;''')
Path('modified.cpp').write_text(s)
