//! What JavaScript sees: conversions only, as the work is in `[= name =]`.
//! <https://wasm-bindgen.github.io/wasm-bindgen/>

use wasm_bindgen::prelude::*;

/// A greeting for `name`, upper case when `shout`.
#[wasm_bindgen]
#[must_use]
pub fn greet(name: &str, shout: Option<bool>) -> String {
    [= module =]::greet(name, shout.unwrap_or(false))
}
