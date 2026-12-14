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
    ---
    title: データフレームしたい（pd.DataFrame）
    subject: pandasの使い方
    keywords: [python, pandas]
    authors:
      - Shota Takahashi
    exports:
      - format: pdf
    ---
    """)


@app.cell
def _():
    import random
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt

    # import hvplot.pandas

    print(f"Pandas: {pd.__version__}")
    # print(f"HvPlot: {hvplot.__version__}")
    return np, pd, plt, random


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 乱数を使ったサンプルデータしたい

    - ``x``: ガウス分布
    - ``y``: `(4, 8)`の一様分布
    - ``z``: `(0, 10)`の整数の一様分布
    """)


@app.cell
def _(np):
    _rng = np.random.default_rng(511)  # シードを固定
    _n = 1000
    x = _rng.normal(size=_n)
    y = _rng.uniform(4, 8, size=_n)
    z = _rng.integers(0, 10, size=_n)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 辞書型を変換したい

    ```python
    samples = {
        "x": [リスト],
        "y": [リスト],
        "z": [リスト],
    }
    ```

    - リスト型の値をもつ辞書型オブジェクトは、そのまま``pd.DataFrame`` に食べさせることができます。
    """)


@app.cell
def _(np, pd):
    _rng = np.random.default_rng()
    _n = 1000
    _samples = {
        "x": _rng.normal(size=_n),
        "y": _rng.uniform(4, 8, size=_n),
        "z": _rng.integers(0, 10, size=_n),
    }
    data = pd.DataFrame(_samples)
    data
    return (data,)


@app.cell
def _(data, plt):
    fig, axs = plt.subplots(1, 2, figsize=(10, 5))
    canvas = axs.ravel()
    data.plot.scatter("x", "y", ax=canvas[0])
    data.plot.scatter("z", "y", ax=canvas[1])


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 辞書型リストを変換したい

    ```python
    samples = (
        {"x": 値1, "y": 値1, "z": 値1},
        {"x": 値2, "y": 値2, "z": 値2},
        ...,
        {"x": 値n, "y": 値n, "z": 値n},
    )
    ```

    - 辞書型リスト（``list[dict[str, Any]]``）、辞書型タプル（``tuple[dict[str, Any]]``）をデータフレームに変換できます
    - 辞書のキーがカラム名になります
    """)


@app.cell
def _(pd, random):
    _samples = (
        {"x": random.gauss(), "y": random.uniform(4, 8), "z": random.randint(0, 10)}
        for i in range(1000)
    )
    data_1 = pd.DataFrame(_samples)
    data_1


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # リスト型リストを変換したい

    ```python
    samples = [
        [リスト],    # x列
        [リスト],    # y列
        [リスト],    # z列
    ]
    ```

    - リスト型リスト（``list[list]``）、タプル型リスト（``list[tuple]``）、リスト型タプル（``tuple[list]``）、タプル型タプル（``tuple[tuple]``）をデータフレームに変換します
    - ``columns``オプションを使ってカラム名を変更できます
    """)


@app.cell
def _(pd, random):
    _samples = [
        (random.gauss(), random.uniform(4, 8), random.randint(0, 10))
        for i in range(1000)
    ]
    data_2 = pd.DataFrame(_samples, columns=["x", "y", "z"])
    data_2


if __name__ == "__main__":
    app.run()
