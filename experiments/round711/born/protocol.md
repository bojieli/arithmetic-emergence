# R711 · Is a fast scalar relay sufficient?

R710 GPU peak and convergence summaries inspected. Retrospective no-fit waveform predictions. At matched h and dt run an independent CPU 1D leapfrog solver. Use m_k²=(2−2cos(2πk/5))/8. Linear unit packets S and R are k1 and k2 slow modes at source and receiver. Solve the Born cascade

    q_tt−q_xx = −m₁² S²/2
    H_tt−.49 H_xx+m₂² H = −2m₂² q R.

Predict even signal A²B H in R710, compare over all t in [D,D+20] at D100,180,280 for complete, half-source and half-receiver controls and odd/null channels. Record relative waveform norm error, cosine, predicted vs observed peaks and first crossing. Apply signed waveform Richardson combinations using the known leading powers A² and B, not fitting phase or shape. Inspect h refinement vs amplitude changes. Include common slow cone.

As a separate sufficiency test, allow the isolated receiver field U to evolve nonlinearly, then solve the forced response W with injection A²q uniform in all internal labels. The force generating W is f(U+A²q+W)−f(U). No source massive mode or partner feedback enters this detector experiment. End before direct slow arrival. Compare on R710 at h=.1, using the same amplitude reductions. This tests scalar-only transfer versus the leading perturbative approximation. Supplementary CPU amplitude tests if needed.
