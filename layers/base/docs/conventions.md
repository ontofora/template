# Conventions

How we design, name and write, where no check can tell. A review holds each change against it.

The rules come from looking back on finished work, not from the middle of it. One that a check can enforce becomes a check instead.

## Design

These follow John Ousterhout's *A Philosophy of Software Design*.

- A module, be it a function, a file or a package, does much behind a small interface. When its interface is nearly as complex as what it hides, merge it into another.
- Each design decision is known to one module. When a change has to be made in several places, move what they share into one.
- Design a special case away. Where you cannot, handle it inside the module, so that no caller has to know of it.
- Do like things in the same way: what a reader learned in one place then holds in the next.
- After a change, a part looks as if it had been designed with that change in mind, not patched.

## Names and comments

- A name gives a reader who sees it alone the right picture. When a good name is hard to find, look at the design again.
- One thing has one name: the glossary's, if it is there.
- A comment says what the code cannot: why, a unit, a limit, what a caller may count on. When it has to explain what the code does, make the code plainer.

## Writing

- A fact stands in one place, next to what it is about; elsewhere, link to it.
- Say what is, not what was: git remembers.
- Leave out what is obvious or the default, until someone got it wrong because it was not said.

## This project

Rules that hold only here. The sections above come from the template, which updates them.
