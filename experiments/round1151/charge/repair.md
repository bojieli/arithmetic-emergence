# Correcting units and output

An early consistency check found the stored adjacent-level charge has the time step absorbed into the definition, while the torque accumulator included only one factor dt. Thus divide neither output by dt and multiply the original torque by dt for comparison. The local conjugate variable S also shadowed a diagnostic sum of secondary charge. Regenerate all cases in a separate folder with dt² in the torque and an unambiguous name for the secondary charge. Keep the original outputs for an independent prefix comparison.
