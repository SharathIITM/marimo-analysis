# Interactive Marimo notebook for data analysis
# Contact: 22f2001638@ds.study.iitm.ac.in

import marimo as mo

app = mo.App()


@app.cell
def __():
    """
    Cell 1: Create synthetic dataset.

    Data flow:
    - Generates x (independent variable)
    - Generates y (dependent variable) with noise
    - Packs both into a pandas DataFrame `df`
    - `df` is used by later cells for interactive analysis
    """
    import numpy as np
    import pandas as pd

    n = 200
    rng = np.random.default_rng(42)

    x = np.linspace(0, 10, n)
    noise = rng.normal(0, 1, n)
    y = 2 * x + 3 + noise  # linear relationship with noise

    df = pd.DataFrame({"x": x, "y": y})
    return df, np, pd


@app.cell
def __(df):
    """
    Cell 2: Define interactive controls.

    Data flow:
    - Takes `df` from Cell 1 to set slider upper limit
    - Creates `sample_size` slider widget
    - Exposes `sample_size` for downstream cells
    """
    sample_size = mo.ui.slider(
        10,
        len(df),
        50,
        label="Number of data points to analyze",
    )

    # Dynamic markdown that updates when the slider changes
    info = mo.md(
        f"""
### Interactive Sample Size

Current sample size: **{sample_size.value}**

Move the slider to change how many data points are included in the analysis.
"""
    )

    return sample_size, info


@app.cell
def __(df, sample_size):
    """
    Cell 3: Perform dependent analysis and documentation.

    Data flow:
    - Uses `df` (from Cell 1) and `sample_size` (from Cell 2)
    - Computes a subset of data based on the slider value
    - Calculates basic statistics and shows dynamic markdown summary
    """
    subset = df.head(sample_size.value)

    # Simple correlation estimate between x and y on the chosen subset
    corr = subset["x"].corr(subset["y"])

    summary_md = mo.md(
        f"""
### Relationship between variables

Using the first **{sample_size.value}** points:

- Approximate correlation between `x` and `y`: **{corr:.3f}**
- Interpretation: Larger positive values indicate a stronger linear relationship.

This cell **depends** on:
- `df` from Cell 1 (the full dataset)
- `sample_size` from Cell 2 (user-controlled subset size)
"""
    )

    # For convenience, also show the head of the subset as a small table
    table = subset.head(10)

    return subset, corr, summary_md, table


if __name__ == "__main__":
    app.run()
