"""A violation for each check a project gets, each planted in its own copy of an example."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Violation:
    """What a check is there for."""

    command: str
    """The command that must fail on it."""
    says: str
    """What that command must say."""
    files: dict[str, str] = field(default_factory=dict)
    """The files that plant it, by path."""
    plant: tuple[str, ...] = ()
    """The commands that plant it, after the files."""


def hook(name: str, files: dict[str, str], *plant: str, says: str = "") -> Violation:
    """Build a violation that a hook catches."""
    return Violation(f"prek run --all-files {name}", says or f"hook id: {name}\n", files, plant)


def history(says: str, message: str, text: str = "a\n") -> Violation:
    """Build a commit that `just ci` catches, though a later one takes its file away."""
    commit = f"git commit --quiet --no-verify --message '{message}'"
    remove = "git rm --quiet a.txt", "git commit --quiet --no-verify --message 'fix: a'"
    return Violation("just ci", says, {"a.txt": text}, ("git add --all", commit, *remove))


# Built here, so no scanner takes this file for a leak.
SECRET = f'token = "ghp_{"x7Kp2Lq9Rt4Vw8Zb3Nc6Md1Fg5Hj0SaYuEiO"}"\n'
CORE = "py/core/src/core/a.py"
DOC = '"""A."""\n\n'
NEED = "---\nstatus: active\n---\n\n# A\n\nAs a user, I want a, so that b.\n"
REQUIREMENT = "---\nstatus: active\nbecause: need-a\n---\n\n# A\n\nIt shall a.\n"
CONFLICT = "<<<<<<< before updating\na\n=======\nb\n>>>>>>> after updating\n"
BRANCHES = "".join(f"{'    ' * (depth + 1)}if value > {depth}:\n" for depth in range(6))
COMPLEX = f'''{DOC}
def a(value: int) -> int:
    """A."""
{BRANCHES}{"    " * 7}return 1
    return 0
'''

# `service.app` does use `service.settings`.
MODULES = """source_roots = ["py/*/src"]

[[modules]]
path = "service.app"
depends_on = []

[[modules]]
path = "service.settings"
depends_on = []
"""
CLIENT = "ts/client/src/index.ts"
NESTED = (
    "export function a(n: number): number {\n"
    + "".join(f"{'  ' * (depth + 1)}if (n > {depth}) {{\n" for depth in range(6))
    + "return 1;\n"
    + "}\n" * 6
    + "return 0;\n}\n"
)
FLAT = (
    "export function a(n: number): number {\n  let m = 0;\n"
    + "".join(f"  if (n > {each}) m += n;\n" for each in range(16))
    + "  return m;\n}\n"
)
LINES = '    console.log("never run");\n' * 30

CRATE = "src/lib.rs"
RUST_BRANCHES = "".join(f"    if n > {each} {{\n        m += n;\n    }}\n" for each in range(16))

DESIGN = (
    "vulture",
    "complexipy",
    "tach-modules",
    "cannot depend on",
    "knip",
    "cargo-clippy\n",
    "complexity",
    "max-depth",
    "no-extraneous-dependencies",
    "below 80%",
    "under breaking threshold",
)
"""What the violations of good design say: complex or dead code, forbidden uses, weak tests."""

VIOLATIONS = {
    "rs-pkg": [
        hook("cargo-fmt", {CRATE: "//! A.\n  \n"}),
        hook("cargo-clippy", {CRATE: "//! A.\n\nfn unused() {}\n"}),
        hook("cargo-clippy", {CRATE: "//! A.\n\npub fn a() {}\n"}, says="missing documentation"),
        hook(
            "cargo-clippy",
            {CRATE: "//! A.\n\n/// A.\npub fn a() {\n    unsafe {}\n}\n"},
            says="unsafe",
        ),
        hook(
            "cargo-clippy",
            {
                CRATE: "//! A.\n\n/// A.\n#[must_use]\npub fn a(n: u8) -> u8 {\n"
                "    let mut m = 0;\n"
                f"{RUST_BRANCHES}    m\n}}\n"
            },
            says="cognitive complexity",
        ),
        hook("cargo-clippy", {}, "sed -i s/0.1.0/0.1.1/ Cargo.toml", says="--locked"),
        hook("cargo-check", {}, "cargo add --quiet cfg-if"),
        hook("cargo-deny", {}, "cargo add --quiet webpki-roots"),
        Violation(
            "just test",
            "assertion `left == right` failed",
            {"tests/a.rs": "//! A.\n\n#[test]\nfn a() {\n    assert_eq!(1, 2);\n}\n"},
        ),
        Violation(
            "just test",
            "Doc-tests",
            {
                CRATE: "//! A.\n\n/// ```\n/// assert_eq!(1, 2);\n/// ```\npub fn greet() {}\n",
                "tests/greet.rs": "//! A.\n\n#[test]\nfn a() {\n    rs_pkg::greet();\n}\n",
            },
        ),
        Violation("just test", "TOTAL", {"tests/greet.rs": "//! A.\n"}),
        Violation("just test", "Readme", {"README.md": "# A\n\n```rust\nassert_eq!(1, 2);\n```\n"}),
        Violation("just test tests/missing.rs", "no test target named"),
        Violation("just test missing", "0 passed"),
        Violation("just build", "unresolved link", {CRATE: "//! A.\n\n//! [`Missing`]\n"}),
        Violation(
            "just mutate",
            "below 80%",
            {
                CRATE: "//! A.\n\n/// A.\n#[must_use]\npub fn greet(name: &str) -> String {\n"
                "    name.into()\n}\n",
                "tests/greet.rs": "//! A.\n\n#[test]\nfn a() {\n"
                '    let _ = rs_pkg::greet("");\n}\n',
            },
        ),
        Violation("just audit", "RUSTSEC", plant=("cargo add --quiet time@=0.3.9",)),
    ],
    "py-pkg": [
        Violation(
            "just test",
            "1 failed",
            {"tests/test_a.py": "def test_a() -> None:\n    assert 1 == 2\n"},
        ),
        Violation(
            "just test",
            "Required test coverage of 95.0% not reached",
            {"src/py_pkg/a.py": "a = 1\n" * 20},
        ),
        Violation(
            "just mutate",
            "below 80%",
            {
                "tests/test_py_pkg.py": "import py_pkg\n\n\n"
                'def test_a() -> None:\n    py_pkg.greet("a", shout=False)\n'
            },
        ),
        Violation(
            "just release",
            "req-a: no test that ran cites it",
            {
                "docs/qms/need-a.md": NEED,
                "docs/qms/req-a.md": REQUIREMENT,
            },
        ),
        Violation(
            "just ci",
            "cites req-aa, which does not exist; did you mean req-a?",
            {
                "docs/qms/need-a.md": NEED,
                "docs/qms/req-a.md": REQUIREMENT,
                "tests/test_a.py": "def test_req_aa__b() -> None:\n    assert True\n",
            },
        ),
        Violation(
            "just build",
            "page does not exist",
            {"docs/site/index.md": "# Demo\n\n[a](missing.md)\n"},
        ),
    ],
    "py-api": [
        hook(
            "architecture",
            {"src/py_api/a.py": f"{DOC}from py_api.settings import Settings\n\nA = Settings\n"},
            says="src/py_api/a.py --> src/py_api/settings.py",
        ),
        hook(  # A new module that `tach.toml` does not list.
            "tach-modules",
            {"src/py_api/a.py": f"{DOC}from py_api.settings import Settings\n\nA = Settings\n"},
            says="cannot depend on 'py_api.settings'",
        ),
    ],
    "ts-pkg": [
        Violation(
            "just test",
            "(fail) planted",
            {
                "tests/a.test.ts": 'import { expect, test } from "bun:test";\n\n'
                'test("planted", () => {\n  expect(1).toBe(2);\n});\n'
            },
        ),
        Violation(
            "just test",
            "| 3-32",
            {
                "src/more.ts": "export function more(on: boolean): void {\n  if (on) {\n"
                f"{LINES}  }}\n}}\n",
                "tests/more.test.ts": 'import { test } from "bun:test";\n'
                'import { more } from "../src/more.ts";\n\ntest("more", () => more(false));\n',
            },
        ),
        Violation(
            "just mutate",
            "under breaking threshold",
            {
                "tests/index.test.ts": 'import { test } from "bun:test";\n'
                'import { greet } from "../src/index.ts";\n\n'
                'test("a", () => {\n  greet("a");\n});\n'
            },
        ),
        hook(
            "architecture",
            {"src/a.ts": '/**\n * A.\n */\nimport { greet } from "./index.ts";\n\ngreet("a");\n'},
            says="src/a.ts --> src/index.ts",
        ),
        hook("architecture", {"src/a.ts": 'import "./missing.ts";\n'}, says="Could not resolve"),
    ],
    "monorepo": [
        Violation(
            "just test rs/engine",
            "assertion `left == right` failed",
            {"rs/engine/tests/a.rs": "//! A.\n\n#[test]\nfn a() {\n    assert_eq!(1, 2);\n}\n"},
        ),
        Violation("just test", "TOTAL", {"rs/engine/tests/greet.rs": "//! A.\n"}),
        Violation(
            "just mutate rs/engine",
            "below 80%",
            {
                "rs/engine/src/lib.rs": "//! A.\n\n/// A.\n#[must_use]\n"
                "pub fn greet(name: &str) -> String {\n    name.into()\n}\n",
                "rs/engine/tests/greet.rs": "//! A.\n\n#[test]\nfn a() {\n"
                '    let _ = engine::greet("");\n}\n',
            },
        ),
        Violation(
            "just build-crates",
            "couldn't read",  # As the file is not in the package.
            {"rs/engine/a.txt": "a\n"},
            ("""sed -i '$a const A: \\&str = include_str!("../a.txt");' rs/engine/src/lib.rs""",),
        ),
        # A binding is built from the crate as it is now.
        Violation(
            "just test rs/engine/py",
            "BYE, ADA.",
            plant=("sed -i s/Hello/Bye/ rs/engine/src/lib.rs",),
        ),
        Violation(
            "just test rs/engine/wasm",
            "error: expect(received)",
            plant=("sed -i s/Hello/Bye/ rs/engine/src/lib.rs",),
        ),
    ],
    "mixed": [
        hook("check-toml", {"bad.toml": "a = \n"}),
        hook("check-yaml", {"bad.yaml": "a: [\n"}),
        hook("check-json", {"bad.json": "{\n"}),
        hook("check-merge-conflict", {"a.txt": CONFLICT}),
        hook("check-case-conflict", {"a.txt": "a\n", "A.txt": "a\n"}),
        hook("check-executables-have-shebangs", {"run": "echo\n"}, "chmod +x run"),
        hook("check-shebang-scripts-are-executable", {"run": "#!/bin/sh\necho\n"}),
        hook("check-added-large-files", {"large.txt": "large\n" * 100_000}),
        hook("betterleaks", {"a.txt": SECRET}),
        hook("rumdl", {"a.md": "# A\n### B\n"}),
        hook("qms", {"docs/qms/req-a.md": "# A\n"}),
        hook("typos", {"a.md": "# A\n\nTeh end.\n"}),
        hook("just-fmt", {}, r"""sh -c 'printf "a:\n  echo\n" >> justfile'"""),
        hook(
            "arbitre",
            {".github/workflows/a.yml": "on: push\njobs: {a: {runs-on: ubuntu-latest}}\n"},
        ),
        hook("uv-lock", {"py/new/pyproject.toml": '[project]\nname = "new"\nversion = "1"\n'}),
        hook("ruff-check", {CORE: "import os\n"}),
        hook("ruff-format", {CORE: f"{DOC}A = {{  }}\n"}),
        hook("ty", {CORE: f'{DOC}A: int = "a"\n'}),
        hook("tach", {CORE: f"{DOC}import fastapi\n\nA = fastapi\n"}),
        hook("tach-modules", {"tach.toml": MODULES}),
        hook(
            "architecture", {"py/core/src/core/__init__.py": '"""B | C."""\n'}, says="| B \\| C. |"
        ),
        hook(
            "architecture",
            {},
            "uv add --quiet --package service core",
            says="py/service --> py/core",
        ),
        hook(
            "architecture",
            {"ts/client/package.json": '{ "name": "client", "dependencies": { "client": "*" } }\n'},
            says="ts/client --> ts/client",
        ),
        hook("architecture", {"docs/architecture.md": "# Architecture\n"}),
        hook("vulture", {CORE: f'{DOC}\ndef unused() -> None:\n    """A."""\n'}),
        hook("complexipy", {CORE: COMPLEX}),
        hook("hadolint", {"py/core/Dockerfile": "FROM python:latest\nRUN cd /tmp\n"}),
        hook("bun-lock", {"ts/new/package.json": '{ "name": "new", "version": "1.0.0" }\n'}),
        hook("bun-fmt", {CLIENT: "export const a = {  };\n"}),
        hook("bun-lint", {CLIENT: "export const a = 1;\nif (a == a) {\n}\n"}),
        hook("bun-lint", {CLIENT: NESTED}, says="max-depth"),
        hook("bun-lint", {CLIENT: FLAT}, says="complexity"),
        hook(
            "knip",
            {
                "ts/client/src/more.ts": "export const a = 1;\nexport const b = 2;\n",
                CLIENT: 'export { a } from "./more.ts";\n',
            },
            says="Unused exports",
        ),
        hook("knip", {}, "sh -c 'cd ts/client && bun add lodash'", says="Unused dependencies"),
        hook(
            "bun-lint",
            {
                CLIENT: 'import { b } from "./b.ts";\n\nexport const a = (): unknown => b;\n',
                "ts/client/src/b.ts": 'import { a } from "./index.ts";\n\n'
                "export const b = (): unknown => a;\n",
            },
            says="no-cycle",
        ),
        hook("bun-lint", {CLIENT: "export const a = Bun.version;\n"}, says="no-restricted-globals"),
        hook(
            "bun-lint",
            {CLIENT: 'import { string } from "fast-check";\n\nexport const a = string;\n'},
            says="no-extraneous-dependencies",
        ),
        hook("bun-check", {CLIENT: 'export const a: number = "a";\n'}),
        hook("knip", {"ts/client/src/unused.ts": "export const a = 1;\n"}),
        Violation(
            "git commit --allow-empty --message 'a new thing'", "hook id: conventional-commit\n"
        ),
        Violation("git commit --allow-empty --message 'feat: a'", "hook id: not-on-main\n"),
        history("leaks found", "feat: a", SECRET),
        history("UnconventionalCommitsError", "a new thing"),
        history("UnmatchedCommitsError", "new: a type that cliff.toml does not have"),
        Violation(
            "just test",
            "1 failed",
            {"py/core/tests/test_a.py": "def test_a() -> None:\n    assert 1 == 2\n"},
        ),
        Violation(
            "just test",
            "Required test coverage of 95.0% not reached",
            {CORE: "a = 1\n" * 20, "py/core/tests/test_a.py": "a = 1\n" * 1000},
        ),
        Violation("just test core", "Start with a path"),
        Violation("just test py/core ts/missing", "did not match any test files"),
        Violation(
            "just test",
            "test_no_project_uses_a_service",
            plant=("uv add --quiet --package core service",),
        ),
        Violation(
            "just test",
            "CycleError",
            plant=(
                "uv add --quiet --package core service",
                "uv add --quiet --package service core",
            ),
        ),
        Violation(
            "just test",
            "(fail) planted",
            {
                "ts/client/tests/a.test.ts": 'import { expect, test } from "bun:test";\n\n'
                'test("planted", () => {\n  expect(1).toBe(2);\n});\n'
            },
        ),
        Violation(
            "just test",
            "| 3-32",
            {
                "ts/client/src/more.ts": "export function more(on: boolean): void {\n  if (on) {\n"
                f"{LINES}  }}\n}}\n",
                "ts/client/tests/more.test.ts": 'import { test } from "bun:test";\n'
                'import { more } from "../src/more.ts";\n\ntest("more", () => more(false));\n',
            },
        ),
        Violation(
            "just mutate ts/client",
            "under breaking threshold",
            {
                "ts/client/tests/index.test.ts": 'import { test } from "bun:test";\n'
                'import { greet } from "../src/index.ts";\n\n'
                'test("a", () => {\n  greet("a");\n});\n'
            },
        ),
        Violation(
            "just audit", "lodash", plant=("sh -c 'cd ts/client && bun add lodash@4.17.20'",)
        ),
        Violation(
            "just mutate",
            "below 80%",
            {
                "py/core/tests/test_core.py": "import core\n\n\n"
                'def test_a() -> None:\n    core.greet("a", shout=False)\n'
            },
        ),
        Violation(
            "just audit", "jinja2", plant=("uv add --quiet --package service jinja2==3.1.2",)
        ),
        Violation(
            "just build-docker",
            "it does not start",
            {
                "py/service/src/service/app.py": "def main() -> None:\n"
                '    raise SystemExit("it does not start")\n'
            },
        ),
    ],
}
"""By the example to plant them in; `mixed` is a monorepo of Python and TypeScript."""
