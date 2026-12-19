set -eu
shasum -a 256 *.py *.cpp *.sh protocol.md methods.md ../cpu*/template*_0.npz ../compact/dev.npz ../compact/archive.npz ../compact/prior563.json ../compact/archive.json ../../round579/distance/estimate.py >method.sha256
shasum -a 256 method.sha256
