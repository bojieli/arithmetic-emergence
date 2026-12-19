set -eu
cd "$(dirname "$0")"
ssh cloudml "OPENBLAS_NUM_THREADS=1 python3 - $(cat ../../round386/box/host1 ../../round386/box/host2 ../clocks/host? ../../round391/matched/host? |tr '\n' ' ')" <score.py >cloudml.txt
ssh cloudml2 "OPENBLAS_NUM_THREADS=1 python3 - $(cat ../../round386/box/host0) $(cat ../../round387/conversion/host)/gpu*" <score.py >cloudml2.txt
