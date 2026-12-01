#!/usr/bin/env bash
# Download (or update) the official KAUST Academy sources into ./official so the AI tutor
# can read the newest slides and labs locally.
#
#   official/courses   <- KAUST-Academy/Artificial-Intelligence-Courses (all 5 courses; LaTeX + labs)
#   official/stage2    <- newest KAUST-Academy/KAUST_Academy_<YEAR>_Introduction_To_AI (Stage 2 run)
#   official/stage3    <- newest KAUST-Academy/KAUST_Academy_<YEAR>_Advanced_AI (Stage 3 run)
#
#   ./scripts/fetch_official.sh              # sources + labs (recommended)
#   ./scripts/fetch_official.sh --with-pdfs  # also every built lecture PDF (~2 GB)
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p official

# 1) Master course repository (sparse: skip the 2 GB of PDFs unless asked)
URL="https://github.com/KAUST-Academy/Artificial-Intelligence-Courses.git"
PATHS=(LaTeX Labs)   # top-level files (README, VERSION, CHANGELOG) are always included
[[ "${1:-}" == "--with-pdfs" ]] && PATHS+=(Lectures)
if [[ ! -d official/courses/.git ]]; then
  git clone --depth 1 --filter=blob:none --sparse "$URL" official/courses
fi
git -C official/courses sparse-checkout set "${PATHS[@]}"
git -C official/courses pull --ff-only --depth 1 -q
echo "courses: version $(cat official/courses/VERSION), commit $(git -C official/courses log -1 --format='%h %cs')"

# 2) Newest Stage 2 (Introduction to AI) and Stage 3 (Advanced AI) course sites:
#    try next year first, fall back to older years
fetch_stage () {  # $1 = repo suffix, $2 = destination
  local YEAR_NOW Y REPO
  YEAR_NOW=$(date +%Y)
  for Y in $((YEAR_NOW + 1)) "$YEAR_NOW" $((YEAR_NOW - 1)) 2026; do
    REPO="https://github.com/KAUST-Academy/KAUST_Academy_${Y}_$1.git"
    if git ls-remote "$REPO" >/dev/null 2>&1; then
      if [[ -d "$2/.git" ]] && [[ "$(git -C "$2" remote get-url origin)" != "$REPO" ]]; then rm -rf "$2"; fi
      [[ -d "$2/.git" ]] || git clone -q --depth 1 "$REPO" "$2"
      git -C "$2" pull --ff-only --depth 1 -q
      echo "$(basename "$2"): KAUST_Academy_${Y}_$1, commit $(git -C "$2" log -1 --format='%h %cs')"
      return
    fi
  done
}
fetch_stage Introduction_To_AI official/stage2
fetch_stage Advanced_AI official/stage3
