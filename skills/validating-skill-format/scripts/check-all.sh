#!/bin/sh
# Runs every check for this skill pack: the library check, then the tests of every bundled script.
set -eu
# Run from a git hook, this inherits GIT_DIR, GIT_INDEX_FILE and the like. The tests build their own
# throwaway repos, so drop those variables, or the tests would act on this repo instead.
unset $(git rev-parse --local-env-vars)
# -P resolves the ~/.agents links, so this checks the pack itself and not everything else in ~/.agents.
cd "$(CDPATH= cd -P -- "$(dirname -- "$0")" && cd ../../.. && pwd)"
python3 -I skills/validating-skill-format/scripts/check_skills.py library .
python3 -I skills/validating-skill-format/scripts/check_skills_test.py
python3 -I skills/evaluating-skills/scripts/route_eval_test.py
python3 -I skills/maintaining-a-skill-library/scripts/install_test.py
python3 -I skills/maintaining-a-skill-library/scripts/skills_catalog_test.py
python3 -I skills/maintaining-a-skill-library/scripts/skills_catalog.py . --check
python3 -I skills/setting-up-a-project/scripts/bootstrap_test.py
python3 -I skills/auditing-technical-seo/scripts/check_page_test.py
node --test skills/enforcing-rules-in-code/scripts/*.test.mjs
echo "all checks passed"
