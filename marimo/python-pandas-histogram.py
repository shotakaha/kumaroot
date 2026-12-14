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
    title: ヒストグラムしたい（pd.DataFrame.plot）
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
    import japanize_matplotlib

    print(f"NumPy: {np.__version__}")
    print(f"Pandas: {pd.__version__}")
    return np, pd, random


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 年齢の度数分布表を

    18 - 60歳の100人を対象に実施したアンケートの、年齢分布を作成したいと思います。
    まず、``random.randint``を使って、アンケート結果をエミュレートします。
    """)


@app.cell
def _(pd, random):
    ages = [random.randint(18, 60) for i in range(100)]
    data = pd.DataFrame({"age": ages})
    data
    return (data,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ``pandas.DataFrame.hist``もしくは``pandas.DataFrame.plot.hist``でヒストグラムを作成します。
    階級（ビン）のサイズは、``bins``オプションで変更できます。
    """)


@app.cell
def _(data):
    _bins = range(0, 100, 5)
    data.plot.hist(
        bins=_bins,
        title="アンケート回答者の年齢分布",
        xlabel="年代",
        ylabel="回答数",
        legend=None,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    それぞれの階級の度数を確認したい場合は、``pandas.cut``と``pandas.value_counts``を組み合わせて使います。
    """)


@app.cell
def _(data):
    _bins = range(0, 100, 10)
    # listを渡すと、Categorical型で返ってくる
    # c = pd.cut(ages, bins=bins)
    c = (
        data["age"]
        .value_counts(bins=_bins)
        .reset_index()
        .rename(columns={"index": "rank", "count": "freq"})
    )
    # pd.Seriesを渡すと、pd.Seriesで返ってくる
    # c = pd.cut(data["age"], bins=bins)
    c


@app.cell
def _(data, np):
    np.histogram(data["age"])


if __name__ == "__main__":
    app.run()
