"""Check the website sources without building, serving or modifying the site."""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
TOOLS = Path("scripts/lint-tools")
ESLINT = TOOLS / "node_modules/eslint/bin/eslint.js"
RUFF = (
    [os.environ["RUFF_BIN"]]
    if "RUFF_BIN" in os.environ
    else ["uvx", "--quiet", "ruff@0.17.4"]
)
SHELLCHECK = (
    [os.environ["SHELLCHECK_BIN"]]
    if "SHELLCHECK_BIN" in os.environ
    else ["uvx", "--quiet", "--from", "shellcheck-py==0.11.0.1", "shellcheck"]
)
RULES = "E4,E7,E9,F,PLE,B006,B008,B012,B014,B016,B018,B019,B020,B025,B029,B030,B031,B032,B033,B034,PGH004"
WHITESPACE = "core.whitespace=blank-at-eol,blank-at-eof,space-before-tab"


def run(*command, allowed=(0,)):
    proc = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, input="")
    if proc.returncode not in allowed:
        detail = (proc.stdout + proc.stderr).strip().replace(str(ROOT) + "/", "")
        raise RuntimeError(f"{command[0]} exited {proc.returncode}\n{detail}")
    return proc


def git(*args):
    return run("git", *args).stdout.rstrip("\n")


def sources():
    patterns = (
        "*.py",
        "*.js",
        "*.mjs",
        "*.cjs",
        "*.rb",
        "*.sh",
        "scripts/build-toffee",
    )
    found = git(
        "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", *patterns
    )
    groups = {"python": [], "javascript": [], "ruby": [], "shell": []}
    languages = {".py": "python", ".rb": "ruby", ".sh": "shell", "": "shell"}
    for name in sorted(set(found.split("\0")) - {""}):
        path = ROOT / name
        if path.is_symlink() or not path.resolve().is_relative_to(ROOT):
            raise RuntimeError(f"Review source symlink {name}")
        if path.is_file():
            groups[languages.get(path.suffix, "javascript")].append(name)
    for language, paths in groups.items():
        if not paths:
            raise RuntimeError(f"Empty {language} scope")
    return groups


def versions():
    if not (ROOT / ESLINT).is_file():
        raise RuntimeError(
            "Run npm ci --prefix scripts/lint-tools --ignore-scripts first."
        )
    tools = {
        "node": run("node", "--version").stdout.strip(),
        "ruby": run("ruby", "--version").stdout.strip(),
        "ruff": run(*RUFF, "--version").stdout.strip(),
        "shellcheck": run(*SHELLCHECK, "--version").stdout.splitlines()[1],
        "eslint": run("node", ESLINT, "--version").stdout.strip(),
    }
    dependencies = json.loads((ROOT / TOOLS / "package.json").read_text())[
        "devDependencies"
    ]
    expected = {
        "ruff": "ruff 0.17.4",
        "shellcheck": "version: 0.11.0",
        "eslint": "v" + dependencies["eslint"],
    }
    for name, version in expected.items():
        if tools[name] != version:
            raise RuntimeError(f"Expected {name} {version}, found {tools[name]}")
    return tools


def check_python(python, errors):
    def results(*args):
        proc = run(
            *RUFF,
            *args,
            "--isolated",
            "--no-cache",
            "--target-version",
            "py313",
            "--output-format",
            "json",
            "--",
            *python,
            allowed=(0, 1),
        )
        rows = json.loads(proc.stdout)
        if proc.stderr or (proc.returncode and not rows):
            raise RuntimeError("Incomplete Ruff scan. " + proc.stderr)
        return rows

    findings = results("check", "--select", RULES + ",C901")
    complexity = 0
    for row in findings:
        if row["code"] == "C901":
            complexity += 1
            continue
        path = Path(row["filename"]).relative_to(ROOT)
        errors.append(f"{path}:{row['location']['row']} {row['code']} {row['message']}")
    formatting = None
    if not any(row["code"] == "invalid-syntax" for row in findings):
        formatting = len(results("format", "--check"))
    return {"complexity_over_10": complexity, "would_reformat": formatting}


def scan(base, report):
    # The first push of a branch has no previous commit.
    head = git("rev-parse", "HEAD")
    if base == "0" * len(head):
        base = git("hash-object", "-t", "tree", "--stdin")
    else:
        base = git("rev-parse", "--verify", "--end-of-options", base + "^{commit}")
    groups = sources()
    report.update(
        head=head,
        base=base,
        tools=versions(),
        counts={name: len(paths) for name, paths in groups.items()},
    )
    errors = report["errors"]

    def check(*command):
        try:
            run(*command)
        except RuntimeError as error:
            errors.append(str(error))

    diff = ("git", "-c", WHITESPACE, "diff", "--no-ext-diff", "--check")
    check(*diff, base, "--")
    # git diff omits untracked sources. A clean --no-index difference exits 1.
    untracked = set(git("ls-files", "-z", "--others", "--exclude-standard").split("\0"))
    for paths in groups.values():
        for path in sorted(untracked.intersection(paths)):
            proc = run(*diff, "--no-index", "--", "/dev/null", path, allowed=(0, 1, 3))
            if proc.returncode == 3:
                errors.append(proc.stdout.strip())

    report["advisory"] = check_python(groups["python"], errors)
    for path in groups["javascript"]:
        check("node", "--check", "--", path)
    check(
        "node",
        ESLINT,
        "--config",
        TOOLS / "eslint.config.mjs",
        "--no-config-lookup",
        "--no-ignore",
        "--no-inline-config",
        "--max-warnings",
        "0",
        "--",
        *groups["javascript"],
    )
    for path in groups["ruby"]:
        check("ruby", "-c", "--", path)
    for path in groups["shell"]:
        check("sh", "-n", "--", path)
    check(*SHELLCHECK, "--norc", "--shell=sh", "--", *groups["shell"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--base", default="HEAD", help="Reviewed revision for git diff --check"
    )
    parser.add_argument("--report", type=Path, help="Write a JSON report")
    args = parser.parse_args()
    report = {"errors": []}
    try:
        scan(args.base, report)
    except (OSError, RuntimeError, ValueError, KeyError, IndexError) as error:
        report["errors"].append(str(error))
    if "head" in report:
        print(
            "Website",
            report["head"][:7],
            "against",
            report["base"][:7],
            report["counts"],
        )
    if "advisory" in report:
        print("Advisory", report["advisory"])
    for error in report["errors"]:
        print(error, file=sys.stderr)
    if args.report:
        args.report.write_text(json.dumps(report, sort_keys=True, indent=2) + "\n")
    print("Website lint failed." if report["errors"] else "Website lint passed.")
    return int(bool(report["errors"]))


if __name__ == "__main__":
    sys.exit(main())
