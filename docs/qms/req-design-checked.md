---
status: active
because: need-agents-work-well
---

# Checks hold the design

The checks of a project shall fail on each of these:

- a function that is too complex;
- code that nothing uses;
- a module that uses what it was declared not to;
- tests that miss too many planted mistakes.

## Background

This is the part of good design that a tool can judge. The rest, such as whether a module hides enough, is in the project's (and general SWE) conventions and takes a review.
