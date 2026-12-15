#!/usr/bin/env bash
# Reproduce all DataLad walkthrough commands from book-data-management.tex
# inside a standalone dataset at /tmp/datalad_test/my_datalad_repo so the
# captured output can be pasted cleanly into the chapter listings.
#
# Usage:
#   ./scripts/run_datalad_walkthrough.sh
#   ./scripts/run_datalad_walkthrough.sh | tee /tmp/datalad_walkthrough.out

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
MODIFY_SCRIPT="${REPO_ROOT}/src/bettercode/modify_data.py"
WORKDIR="$(cd /tmp && pwd -P)/datalad_test"

export DATA_URL="https://raw.githubusercontent.com/IanEisenberg/Self_Regulation_Ontology/refs/heads/master/Data/Complete_02-16-2019"
export GIT_PAGER=cat
export DATALAD_UI_PROGRESSBAR=none

# Ensure a clean starting directory (git-annex marks annexed objects read-only)
if [[ -d "${WORKDIR}/my_datalad_repo" ]]; then
    chmod -R u+w "${WORKDIR}/my_datalad_repo" 2>/dev/null || true
    rm -rf "${WORKDIR}/my_datalad_repo"
fi
mkdir -p "${WORKDIR}"
cd "${WORKDIR}"

section() {
    printf '\n========================================================================\n'
    printf '%s\n' "$1"
    printf '========================================================================\n\n'
}

section "LISTING 1: Creating a local DataLad dataset"
echo '$ datalad create my_datalad_repo'
datalad create my_datalad_repo
echo '$ cd my_datalad_repo'
cd my_datalad_repo
echo '$ mkdir data'
mkdir data

section "LISTING 2: Downloading data with datalad download-url"
echo '$ datalad download-url -d . -O data/ ${DATA_URL}/demographics.csv'
datalad download-url -d . -O data/ "${DATA_URL}/demographics.csv"
echo
echo '$ datalad download-url -d . -O data/ ${DATA_URL}/meaningful_variables_clean.csv'
datalad download-url -d . -O data/ "${DATA_URL}/meaningful_variables_clean.csv"

section "LISTING 3: Inspecting git log"
echo '$ git log'
git --no-pager log

section "LISTING 4: Unlocking a file"
echo '$ datalad unlock data/demographics.csv'
datalad unlock data/demographics.csv

section "LISTING 5: Modifying the file"
echo "\$ uv run --project ${REPO_ROOT} python ${MODIFY_SCRIPT} data/demographics.csv"
uv run --project "${REPO_ROOT}" python "${MODIFY_SCRIPT}" data/demographics.csv

section "LISTING 6: Checking status after modification"
echo '$ datalad status'
datalad status

section "LISTING 7: Saving the modified file"
echo '$ datalad save -d . -m "Modified demographics.csv" data/demographics.csv'
datalad save -d . -m "Modified demographics.csv" data/demographics.csv

section "LISTING 8: Checking status after save"
echo '$ datalad status'
datalad status

section "LISTING 9: Using datalad run (and git log -1)"
# Reset back one commit so data/demographics.csv still contains the Motivation
# columns before demonstrating `datalad run` (otherwise modify_data.py is a no-op
# and `datalad run` has no modification to save).
echo '# revert the manual commit above so the file is back in its original state'
echo '$ git reset --hard HEAD~1'
git reset --hard HEAD~1
echo
echo "\$ datalad run -i data/demographics.csv -o data/demographics.csv -- uv run --project ${REPO_ROOT} python ${MODIFY_SCRIPT} data/demographics.csv"
datalad run -i data/demographics.csv -o data/demographics.csv -- \
    uv run --project "${REPO_ROOT}" python "${MODIFY_SCRIPT}" data/demographics.csv
echo
echo '# show the most recent commit'
echo '$ git log -1'
git --no-pager log -1
