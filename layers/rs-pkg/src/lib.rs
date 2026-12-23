//! [= description =]

/// A greeting for `name`, upper case when `shout`; replace with the first real function.
///
/// ```
/// assert_eq!([= module =]::greet("Ada", false), "Hello, Ada.");
/// ```
#[must_use]
pub fn greet(name: &str, shout: bool) -> String {
    let name = match name.trim() {
        "" => "world",
        name => name,
    };
    let greeting = format!("Hello, {name}.");
    if shout {
        greeting.to_uppercase()
    } else {
        greeting
    }
}

#[cfg(doctest)]
#[doc = include_str!("../README.md")]
struct Readme; // So that `just test` runs the README's example.
