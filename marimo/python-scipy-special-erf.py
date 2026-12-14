import marimo

__generated_with = "0.26.1"
app = marimo.App()


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 誤差関数／補正誤差関数
    """)


@app.cell
def _():
    from scipy.special import erf, erfc
    import pandas as pd
    import numpy as np
    import hvplot.pandas

    return erf, erfc, np, pd


@app.cell
def _(np):
    def gauss_function(x, amp, mu, sigma):
        n = (x - mu) ** 2
        d = 2 * sigma**2
        f = amp * np.exp(-n / d)
        return f

    return (gauss_function,)


@app.cell
def _(erf):
    def erf_function(x, amp, mu, sigma):
        f = amp * erf((x - mu) / sigma) + 1
        return f

    return (erf_function,)


@app.cell
def _(erfc):
    def erfc_function(x, amp, mu, sigma):
        f = amp * erfc((x - mu) / sigma)
        return f

    return (erfc_function,)


@app.cell
def _(erf_function, erfc_function, gauss_function, np, pd):
    x = np.arange(250, 300, 1)
    amp = 1
    mu = 280
    sigma = 5

    y1 = gauss_function(x, amp, mu, sigma)
    y2 = erf_function(x, amp, mu, sigma)
    y3 = erfc_function(x, amp, mu, sigma)

    data = pd.DataFrame(
        {
            "x": x,
            "y1": y1,
            "y2": y2,
            "y3": y3,
        }
    )

    data.hvplot.scatter(x="x", grid=True, width=800, height=400)
    return amp, mu, sigma, x


@app.cell
def _(amp, erf_function, mu, sigma, x):
    erf_function(x, amp, mu, sigma)


if __name__ == "__main__":
    app.run()
