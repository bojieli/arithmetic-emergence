from score import *
for k in (1,2):
    rest,_=read(f'{k}_rest')
    boost,_=read(f'{k}_boost')
    lab=rest[:,0]
    ref=CubicSpline(lab,rest[:,1:4])(lab*rho)
    mov=boost[:,4:7]
    phase=lambda u:np.unwrap(np.angle(project(u)))
    np.savetxt(f'ref_{k}.txt',np.column_stack([lab,lab*rho,ref,phase(ref),mov,phase(mov),rest[:,1:4],phase(rest[:,1:4])]),fmt='%.16g',header='t_lab tau rest_tau_re rest_tau_im rest_tau_s rest_tau_phase boost_re boost_im boost_s boost_phase rest_lab_re rest_lab_im rest_lab_s rest_lab_phase')
