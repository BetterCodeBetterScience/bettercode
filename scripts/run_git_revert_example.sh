#!/usr/bin/env bash
# Compare three ways of reverting a Git repository to a previously tagged commit
# after several interim commits (for book-essential-tools-and-techniques.tex):
#
#   1. `git reset --hard <hash>`
#   2. `git restore --source=<hash> --staged --worktree --no-overlay .` (+ commit)
#   3. `git checkout <hash> .` (+ commit)
#
# Commit timestamps are pinned so all three runs share identical hashes for the
# tagged commit and both interim commits.
#
# Usage:
#   ./scripts/run_git_revert_example.sh
#   ./scripts/run_git_revert_example.sh | tee /tmp/git_revert_comparison.out

set -euo pipefail

export GIT_PAGER=cat
WORKDIR="$(mktemp -d "${TMPDIR:-/tmp}/git_revert_demo.XXXXXX")"
trap 'rm -rf "${WORKDIR}"' EXIT

COMMIT_SUBJECT="cleanup: Revert attempted database backend switch"
COMMIT_DATE_INIT="2026-02-17T09:00:00-08:00"
COMMIT_DATE_WIP1="2026-02-17T10:15:00-08:00"
COMMIT_DATE_WIP2="2026-02-17T11:30:00-08:00"
COMMIT_DATE_REVERT="2026-02-17T13:00:00-08:00"

section() {
    printf '\n========================================================================\n'
    printf '%s\n' "$1"
    printf '========================================================================\n\n'
}

setup_repo() {
    local repo_dir="$1"
    mkdir -p "${repo_dir}"
    cd "${repo_dir}"

    git init -b main -q

    # Ensure author identity exists even in minimal environments
    if ! git config user.name >/dev/null 2>&1; then
        git config user.name "Russell Poldrack"
    fi
    if ! git config user.email >/dev/null 2>&1; then
        git config user.email "poldrack@gmail.com"
    fi

    # Initial clean project state (v0.2 / v0.2-pre-db-change)
    cat > db.py <<'EOF'
def connect():
    return "sqlite:///project.db"
EOF
    cat > app.py <<'EOF'
from db import connect

def run():
    return connect()
EOF
    git add db.py app.py
    GIT_AUTHOR_DATE="${COMMIT_DATE_INIT}" GIT_COMMITTER_DATE="${COMMIT_DATE_INIT}" \
        git commit -q -m "feat: Initial SQLite database backend"
    git tag v0.2
    git tag v0.2-pre-db-change

    # Interim commit 1: edit existing tracked file (db.py) & add new file (new_backend.py)
    cat > new_backend.py <<'EOF'
def connect_new():
    return "duckdb:///project.duckdb"
EOF
    cat > db.py <<'EOF'
from new_backend import connect_new

def connect():
    return connect_new()
EOF
    git add db.py new_backend.py
    GIT_AUTHOR_DATE="${COMMIT_DATE_WIP1}" GIT_COMMITTER_DATE="${COMMIT_DATE_WIP1}" \
        git commit -q -m "wip: Add experimental DuckDB backend"

    # Interim commit 2: edit existing tracked file (app.py)
    cat > app.py <<'EOF'
from db import connect

def run():
    print("Using experimental backend")
    return connect()
EOF
    git add app.py
    GIT_AUTHOR_DATE="${COMMIT_DATE_WIP2}" GIT_COMMITTER_DATE="${COMMIT_DATE_WIP2}" \
        git commit -q -m "wip: Update app to log experimental backend"

    # Untracked local file
    echo "local notes" > scratch_notes.txt
}

inspect_state() {
    echo '$ git ls-files'
    git ls-files
    echo
    echo '$ ls -1'
    ls -1
    echo
    echo '$ cat db.py'
    cat db.py
    echo
    echo '$ git log --oneline --decorate'
    git log --oneline --decorate
}

# ------------------------------------------------------------------------
# Starting state (after tagging and making two interim commits)
# ------------------------------------------------------------------------
setup_repo "${WORKDIR}/baseline"
section "STARTING STATE (after interim commits; look up tag hash)"
echo '$ git show --no-patch v0.2-pre-db-change'
git show --no-patch --decorate=short v0.2-pre-db-change | head -n 1
echo
inspect_state

# ------------------------------------------------------------------------
# 1. git reset --hard <hash>
# ------------------------------------------------------------------------
setup_repo "${WORKDIR}/method_reset"
TAG_HASH="$(git rev-parse --short=9 v0.2-pre-db-change)"

section "METHOD 1: git reset --hard <hash>"
echo "\$ git reset --hard ${TAG_HASH}"
git reset --hard "${TAG_HASH}"
echo
echo '$ git status --short'
git status --short
echo
inspect_state

# ------------------------------------------------------------------------
# 2. git restore --source=<hash> --staged --worktree --no-overlay . (+ commit)
# ------------------------------------------------------------------------
setup_repo "${WORKDIR}/method_restore"
TAG_HASH="$(git rev-parse --short=9 v0.2-pre-db-change)"

section "METHOD 2: git restore --source=<hash> --staged --worktree --no-overlay ."
echo "\$ git restore --source=${TAG_HASH} --staged --worktree --no-overlay ."
git restore --source="${TAG_HASH}" --staged --worktree --no-overlay .
echo
echo '$ git status --short'
git status --short
echo
echo "\$ git commit -m \"${COMMIT_SUBJECT}\""
GIT_AUTHOR_DATE="${COMMIT_DATE_REVERT}" GIT_COMMITTER_DATE="${COMMIT_DATE_REVERT}" \
    git commit -m "${COMMIT_SUBJECT}"
echo
inspect_state

# ------------------------------------------------------------------------
# 3. git checkout <hash> . (+ commit)
# ------------------------------------------------------------------------
setup_repo "${WORKDIR}/method_checkout"
TAG_HASH="$(git rev-parse --short=9 v0.2-pre-db-change)"

section "METHOD 3: git checkout <hash> ."
echo "\$ git checkout ${TAG_HASH} ."
git checkout "${TAG_HASH}" .
echo
echo '$ git status --short'
git status --short
echo
echo "\$ git commit -m \"${COMMIT_SUBJECT}\""
GIT_AUTHOR_DATE="${COMMIT_DATE_REVERT}" GIT_COMMITTER_DATE="${COMMIT_DATE_REVERT}" \
    git commit -m "${COMMIT_SUBJECT}"
echo
inspect_state

# ------------------------------------------------------------------------
# Verified comparison summary
# ------------------------------------------------------------------------
section "SUMMARY COMPARISON (verified from the three runs above)"
printf '%-34s | %-18s | %-18s | %-15s | %-22s\n' \
    "Method" "Edited files" "New committed file" "Untracked file" "Git history (commits)"
printf '%s\n' \
    "-----------------------------------+--------------------+--------------------+-----------------+-----------------------"

for entry in \
    "git reset --hard <hash>|${WORKDIR}/method_reset" \
    "git restore --no-overlay ...|${WORKDIR}/method_restore" \
    "git checkout <hash> .|${WORKDIR}/method_checkout"
do
    label="${entry%%|*}"
    dir="${entry#*|}"
    cd "${dir}"
    edited_ok="$(grep -q 'sqlite:///project.db' db.py && echo 'Reverted to tag' || echo 'Still modified')"
    new_file="$( [[ -e new_backend.py ]] && echo 'KEPT (tracked)' || echo 'Removed' )"
    untracked="$( [[ -e scratch_notes.txt ]] && echo 'Kept' || echo 'Removed' )"
    n_commits="$(git rev-list --count HEAD)"
    log_out="$(git log --oneline)"
    has_wip="$( [[ "${log_out}" == *"wip:"* ]] && echo 'Preserved' || echo 'REWRITTEN' )"
    unit="$( [[ "${n_commits}" -eq 1 ]] && echo 'commit' || echo 'commits' )"
    printf '%-34s | %-18s | %-18s | %-15s | %s (%s %s)\n' \
        "${label}" "${edited_ok}" "${new_file}" "${untracked}" "${has_wip}" "${n_commits}" "${unit}"
done
