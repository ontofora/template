//! What a user of the crate sees.

use proptest::prelude::*;

use [= module =]::greet;

#[test]
fn greets() {
    assert_eq!(greet("Ada", false), "Hello, Ada.");
    assert_eq!(greet("Ada", true), "HELLO, ADA.");
    assert_eq!(greet("  ", false), "Hello, world.");
}

proptest! {
    #[test]
    fn shouting_changes_only_the_case(name: String) {
        prop_assert_eq!(greet(&name, true), greet(&name, false).to_uppercase());
    }
}
