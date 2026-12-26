# Local website lint

Run these commands from the repository root with Git, Python 3.13, uv, Node 24, npm, Ruby and sh available.

```sh
rtk proxy npm ci --prefix scripts/lint-tools --ignore-scripts --no-audit --no-fund
rtk proxy python3 scripts/lint.py
```

Repeat the npm step when the lockfile changes. The first run uses uvx to fetch Ruff 0.17.4 and ShellCheck 0.11.0 from shellcheck-py 0.11.0.1. Set `RUFF_BIN` and `SHELLCHECK_BIN` to matching executables to use installed tools instead.

The command checks tracked and untracked source files, respecting Git ignores. It runs Ruff, ESLint, ShellCheck and the JavaScript, Ruby and sh parsers. The Git whitespace check compares tracked files with HEAD and checks new source files too. Missing tools or failed checks return a nonzero exit code. Python complexity above 10 and the number of files Ruff would reformat are advisory.

To check changes since the branch diverged from the local copy of origin/main and save a JSON report, run

```sh
rtk proxy python3 scripts/lint.py --base "$(rtk proxy git merge-base HEAD origin/main)" --report /tmp/website-code-health.json
```

The report stays on this computer. The site build excludes this directory.
