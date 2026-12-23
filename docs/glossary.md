# Glossary

The words of this template, in its documents, its questions and its code.

## The template

**Kind**:
What a **project** is, such as a Python package: the first thing the template asks.
_Avoid_: type, template, flavour

**Layer**:
The files that one answer adds to a **project**: for its **kind**, a language, a tool or a place to publish. People answer; the layers follow.
_Avoid_: module, feature, component

**Example**:
A **project** of each **kind**, rendered to look at and to test.
_Avoid_: demo, fixture

**Violation**:
A fault planted in an **example**, to prove that a **check** catches it.

## What it makes

**Project**:
What the template renders: a repository of its own, or a folder in a **monorepo**.
_Avoid_: package (for one that is not published), app

**Sample**:
What a new **project** starts with and is there to be replaced: a little code with its test, and the first lines of its glossary and architecture. Updates leave it alone.

**Monorepo**:
One repository of several **projects** that change and release together, under one version.
_Avoid_: workspace (what uv, bun and cargo call their part in it)

**Binding**:
A thin crate that lets another language use a crate. It converts; the crate does the work.
_Avoid_: wrapper, port

**Check**:
A rule that a tool enforces on the files, without running the **project**.
_Avoid_: gate, lint (one sort of check)

**Planted mistake**:
A small change to the code that the tests should notice.
_Avoid_: mutant
