//! What Python sees: conversions only, as the work is in `engine`. <https://pyo3.rs>

/// A demo.
#[pyo3::pymodule]
mod engine {
    use pyo3::prelude::*;

    /// A greeting for `name`, upper case when `shout`.
    #[pyfunction]
    #[pyo3(signature = (name, *, shout=false))]
    fn greet(name: &str, shout: bool) -> String {
        ::engine::greet(name, shout)
    }
}
