# R1184 · Energy cost of rapid canonical rotation

Reuse the R1179 C5 grid, time interval, field and velocity. Use canonical pairs with energy Ω(q²+p²)/2 and stiffness B+Pz where P subtracts label mean. Initialize z=.15 cos θ with iid uniform phases seeded 1184. Test z=q at initial radius .15, z=√Ω q at radius .15/√Ω, and z=.15 q/r at radius 1/√Ω, where r²=q²+p². The last rule applies only for energy above .25, with initial energy .5. Integrate the actual Cartesian equations. Abort if phase energy leaves the plateau or any stiffness falls below .1.

For Ω=32,64,128,256,512 measure maximum sampled displacement and velocity differences to constant B and R1179's softened limit over 4097 samples. Expect convergence to constant B in the first and third cases and to the softened limit in the second. Require fitted error powers above .7 for the predicted limits. Check absolute energy drift, minimum oscillator energy and stiffness, and maximum individual oscillator energy exchange. Repeat Ω=512 at tighter tolerance.

## Follow-up after the three initial results

Test a smooth readout z=.15 q / √(q²+p²+2/Ω²) at the same phase launch energy .5. Its radial response decays with increasing Ω without an exactly flat plateau. Expect the same error powers above .7. Record minimum energy and repeat at tighter tolerance.
