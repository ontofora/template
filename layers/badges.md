[% if repository is defined and not in_monorepo %]

[![ci](https://github.com/[= repository =]/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/[= repository =]/actions/workflows/ci.yml)
[% if kind == 'py-pkg' and 'pypi' in here %]
[![PyPI](https://img.shields.io/pypi/v/[= name =])](https://pypi.org/project/[= name =]/)
[% elif kind == 'ts-pkg' and 'npm' in here %]
[![npm](https://img.shields.io/npm/v/[= name =])](https://www.npmjs.com/package/[= name =])
[% elif kind == 'rs-pkg' and 'crates-io' in here %]
[![crates.io](https://img.shields.io/crates/v/[= name =])](https://crates.io/crates/[= name =])
[% endif %]
[% endif %]
