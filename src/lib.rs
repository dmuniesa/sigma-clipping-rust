use numpy::{PyArray1, PyReadonlyArray1, ToPyArray};
use pyo3::prelude::*;
use ndarray::Array1;
use rayon::prelude::*;

#[pyfunction]
#[pyo3(signature = (data, sigma=3.0, max_iter=5))]
fn sigma_clip(
    _py: Python<'_>,
    data: PyReadonlyArray1<f64>,
    sigma: f64,
    max_iter: usize,
) -> PyResult<Py<PyArray1<f64>>> {
    let mut current_data: Array1<f64> = data.as_array().to_owned();
    
    for _ in 0..max_iter {
        if current_data.is_empty() {
            break;
        }

        // Usamos rayon para el cálculo paralelo de la suma y la suma de cuadrados (para std)
        let n = current_data.len() as f64;
        
        let (sum, sum_sq) = current_data
            .as_slice()
            .unwrap()
            .par_iter()
            .fold(|| (0.0, 0.0), |(s, ss), &x| (s + x, ss + x * x))
            .reduce(|| (0.0, 0.0), |(s1, ss1), (s2, ss2)| (s1 + s2, ss1 + ss2));

        let mean = sum / n;
        let variance = (sum_sq / n) - (mean * mean);
        let std = variance.sqrt();

        if std == 0.0 {
            break;
        }

        let lower_bound = mean - sigma * std;
        let upper_bound = mean + sigma * std;

        // Filtrado paralelo
        let filtered: Vec<f64> = current_data
            .as_slice()
            .unwrap()
            .par_iter()
            .filter(|&&x| x >= lower_bound && x <= upper_bound)
            .cloned()
            .collect();

        if filtered.len() == current_data.len() {
            break;
        }

        current_data = Array1::from(filtered);
    }

    Ok(current_data.to_pyarray(_py).to_owned())
}

#[pymodule]
fn sigma_clipping(_py: Python<'_>, m: &PyModule) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(sigma_clip, m)?)?;
    Ok(())
}
