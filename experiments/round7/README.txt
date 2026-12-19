Open findings.html for a short guide to the evidence and remaining gaps. Keep methods.html in the same folder for the links.
Open article.html in a browser for the illustrated article, or use article.pdf.
x-article.txt has placement notes for figures/ in reading order. The X text includes Unicode equivalents of all display equations. Reinsert links from article.md when publishing.
methods.html collects the reports from rounds 7–59 and selected verified studies from rounds 60 through 96. Earlier supporting studies are in sibling directories.

To reproduce, preserve the sibling folders. Run python3 verify.py in each numbered folder from round7 through round96. These need Python 3 and a C++17 compiler. Results are compared with saved JSON. Floating point and formatting differences can affect byte equality across platforms. Each verification.txt records the local rerun. The methods include analytic arguments and tests sharing code. Reproducibility does not imply independent physical evidence.
The fixed discrete nonlinear Schrödinger model is in round10. Rounds 11 and 12 test the same model and controls. Round 13 changes the dynamics and tests separate gravitational models.
build.py regenerates the article package using pandoc, rsvg-convert and Google Chrome at its macOS installation path. It uses the saved figures.

The comparison with published work is in prior-work.html. Rounds 14–96 include new model assumptions and tests of earlier results.

Rounds 46 and 47 include archived GPU output. Verification replays the measurements through the analysis routines and runs the indicated CPU controls. Full device simulation requires CUDA. Each report gives the separate hardware reproduction procedure.

The GPU studies replay saved data locally. R76 probe starts from spatial integrals, R77 secular from the exact axial subset and mean logs. Reacquiring full arrays requires a CUDA host. Other round directories outside the selected studies are not required for these checks.
