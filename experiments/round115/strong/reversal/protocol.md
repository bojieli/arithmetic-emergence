# Why does the volume mean reverse sign?

After observing a positive integrated added source and a negative mean near tick 800 in e320_95_1, measure the exact forcing split on that same trajectory, at every update through tick 1,600. This is a post hoc mechanism check. Hold launch and dynamics fixed, remove expensive shape diagnostics from this repeat and retain the mean displacement, mean squared displacement, positive source, averaged onsite forces before and after counter projection, peak and actual checker amplitude at every tick. Compare to the archived observations on shared ticks. Use width 6 on the same grid as a control. Both are γ=.001 and amplitude 70. If feasible test a second sign or width.
 
Let B be the checker value at even sites, X=mean(u), U=Pu and f the onsite force. Split the total mean forcing into f′(B)X plus

1. γ mean(b′M) from the imposed interaction,
2. ½[f(B+X)+f(−B+X)]−f′(B)X from uniform neutral displacement,
3. mean f(U) − ½[f(B+X)+f(−B+X)] from neutral spatial nonuniformity,
4. mean f(u) − mean f(U) from counter fluctuations.

Use the measured B at every step as the homogeneous coefficient in the linear recurrence. Accumulate these four contributions separately with zero initial slices. Reconstruction should agree with the observed displacement to 1e−6. The second term is restoring for 0<|X|<|B| because f'''<0 there. Expect the total accumulated second plus third terms to oppose and exceed the direct term in magnitude by the first negative trough. Test that forecast at the first negative minimum in the previously observed interval from tick 700 to 1,100, or report it inapplicable if there is no negative excursion. The trajectories used for each term include all interactions. This is an identity along the observed path, not a prediction based on an independent neutral-only simulation.
