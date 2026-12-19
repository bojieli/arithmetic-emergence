set -eu
cd "$(dirname "$0")"
mkdir -p "$1"
cp $(awk '{print $2}' prospective.sha256 frozen.sha256 primary-data.sha256 primary-result.sha256) prospective.sha256 frozen.sha256 primary-data.sha256 primary-result.sha256 score_primary.py primary-verified.txt primary.md "$1"
