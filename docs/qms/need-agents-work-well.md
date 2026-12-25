---
status: active
---

# Agents design instead of patching

As someone whose agents write the code, I want a project to hold them to good design, so that each change leaves the code easier to change, not patched until it seems to work.

## Background

Left to themselves, agents tend to:

- stop as soon as the tests pass, which John Ousterhout calls tactical programming;
- repeat old patterns that they were trained on;
- miss what is outside their context, and so build a thing twice or break what others rely on;
- write tests that repeat the code and would not notice a mistake.
