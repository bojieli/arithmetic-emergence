# Oblique three-dimensional holdout

**Correction, Dec 15.** Map slots 0 and 2 were applied with x and z exchanged relative to R725. This experiment used transverse correlations on two axes. Its measured waveforms remain valid for that medium. It cannot validate the specifically aligned R725 ensemble. See [R739](../../round739/aligned/protocol.md) for the corrected dispersion test.

At N192 the two oblique runs were .01927 and .01871 away from the uniform .88941 medium, normalized by initial RMS. Both improved under refinement. The 1D and arithmetic-stiffness references missed by .885 and .507. All specified finest-grid criteria pass. Scores (`results.log`). Each of two new seeds is reused across sizes with arrays of different shapes, so mesh comparisons are not independent random trials. The launch on cloudml3 was still queued behind other work and moved to cloudml before starting. Raw output lives on cloudml and cloudml2.

The protocol described fresh draws by mesh. The implementation restarts the same stream for each mesh at each seed, so the draws share some random inputs. The two seeds are separate holdouts.
