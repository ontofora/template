# Conventions

How we design, name and write here, as far as no check can tell. A review holds each change against it.

It grows with the project: what a review or a mistake teaches becomes a rule here, with its reason. Once a check can enforce a rule, it moves to `just check`; once nobody needs it, it goes.

## Design

These follow John Ousterhout's *A Philosophy of Software Design*.

- A module does much behind a small interface. When its interface is nearly as complex as what it hides, merge it into another.
- Each design decision is known to one module. When a change has to be made in several places, move what they share into one.
- Rather handle a special case inside a module than ask every caller to; best is a design in which it is no special case.
- Leave a part you change a little simpler than you found it.

## Names and comments

- A name gives a reader who sees it alone the right picture. When a good name is hard to find, look at the design again.
- One thing has one name, the glossary's where it has one.
- A comment says what the code cannot: why, a unit, a limit, what a caller may count on. When it has to explain what the code does, make the code plainer.

## Writing

- A fact stands in one place, next to what it is about; elsewhere, link to it.
- Say what is, not what was: git remembers.

## This project

- What holds only here goes below, each rule with its reason.
