//! What Python sees: conversions only, as the work is in `[= name =]`. <https://pyo3.rs>

/// [= description =]
#[pyo3::pymodule]
mod [= module =] {
    use pyo3::prelude::*;

    /// A greeting for `name`, upper case when `shout`.
    #[pyfunction]
    #[pyo3(signature = (name, *, shout=false))]
    fn greet(name: &str, shout: bool) -> String {
        ::[= module =]::greet(name, shout)
    }
}
