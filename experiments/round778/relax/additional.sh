set -eu
./radial 1 .05 20000 800 2 N.bin 400 0 >untapered.raw 2>untapered.snap
./radial 1 .05 20000 800 2 B.bin 400 0 >taperonly.raw 2>taperonly.snap
