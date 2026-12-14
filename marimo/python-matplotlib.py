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
    # matplotlibの使い方

    ``matplotlib``の使い方を確認します。
    また``pandas.DataFrame.plot``と組み合わせた使い方も確認します。
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 参考サイト

    1. [SciKit Learn: The Iris Dataset](https://scikit-learn.org/stable/auto_examples/datasets/plot_iris_dataset.html)
    2. [matplotlib: The Lifecycle of a Plot](https://matplotlib.org/stable/tutorials/lifecycle.html)
    3. [matplotlib: Quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html)
    4. [matplotlib: APIs](https://matplotlib.org/stable/users/explain/figure/api_interfaces.html)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## モジュールのインポート

     利用するモジュールのバージョンを確認します。
    """)


@app.cell
def _():
    import matplotlib as mpl
    import pandas as pd

    print(f"Pandas: {pd.__version__}")
    print(f"Matplotlib: {mpl.__version__}")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## カラーマップ名の確認

    - 利用可能なカラーマップ名は``matplotlib.colormaps``で確認できます。
    - カラーマップ名は170種類あります。
    """)


@app.cell
def _():
    # mpl.colormaps()
    # len(mpl.colormaps()) # 170
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 散布図を作成する

    ``matplotlib.axes.Axes.scatter``と``pandas.DataFrame.plot``を使った方法で散布図を作成します。
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 散布図を作成する（``Axes.scatter``）

    - サンプルデータに``scikit-learn``に付属しているアヤメのデータを使っています。
    - プロットに日本語フォントを利用するため``japanize_matplotlib``をインポートしています。
    - オプジェクト指向スタイル（``OO-style``）でプロットを作成しています。
    """)


@app.cell
def _():
    from sklearn import datasets
    import matplotlib.pyplot as plt
    import japanize_matplotlib  # noqa: F401

    _iris = datasets.load_iris(as_frame=True)
    # サンプルデータを pd.DataFrame で読み込む
    _, ax = plt.subplots()
    scatter = ax.scatter(
        data=_iris.frame,
        x="sepal length (cm)",
        y="sepal width (cm)",
        c="target",
        marker="P",
    )
    # Figure, Axesオブジェクトを作成する
    ax.set_xlabel("がく片の長さ (cm)")
    ax.set_ylabel("がく片の幅 (cm)")
    # 散布図を作成する
    ax.set_title("アヤメ")
    _ = ax.legend(
        scatter.legend_elements()[0],
        _iris.target_names,
        loc="upper right",
        title="分類",
    )  # マーカーの色  # マーカーの形
    return datasets, plt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 散布図を作成する（``pd.DataFrame.plot``）

    - ``Axes.scatter``で作成した図と同様のものを``pandas.DataFrame.plot``で作成しました。
    - ひとつのプロットを作成する場合``plt.subplots()``は不要です。
    - オプションを利用して、プロットの見た目も一括で設定できます。
    """)


@app.cell
def _(datasets):
    _iris = datasets.load_iris(as_frame=True)
    _iris.frame.plot(
        kind="scatter",
        x="sepal length (cm)",
        y="sepal width (cm)",
        c="target",
        marker="P",
        title="アヤメ",
        xlabel="がく片の長さ (cm)",
        ylabel="がく片の幅 (cm)",
        grid=True,
        cmap="viridis",
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # キャンバスを分割したい（``matplotlib.pyplot.subplots``）

    - [matplotlib.pyplot.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html)
    - ``plt.subplots``を使って、キャンバスを（2行1列に）分割しています。
    - ``pandas.DataFrame.plot``の``ax``オプションを使って、どの場所に描画するか指定しています。
    """)


@app.cell
def _(datasets, plt):
    _iris = datasets.load_iris(as_frame=True)
    _, _axs = plt.subplots(2, 1, figsize=(8, 6))
    _iris.frame.plot(
        kind="scatter",
        x="sepal length (cm)",
        y="sepal width (cm)",
        c="target",
        ax=_axs[0],
        cmap="viridis",
    )
    _iris.frame.plot(
        kind="scatter",
        x="petal length (cm)",
        y="petal width (cm)",
        c="target",
        ax=_axs[1],
        cmap="viridis",
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # キャンバスをもっと分割したい（``matplotlib.pyplot.subplot_mosaic``）

    - [matplotlib.pyplot.subplot_mosaic](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplot_mosaic.html)
    - 散布図と、その投影ヒストグラムを作成したい（でもできてない）
    """)


@app.cell
def _(datasets, plt):
    _iris = datasets.load_iris(as_frame=True)
    mosaic = [["A", "A", "."], ["B", "B", "C"], ["B", "B", "C"]]
    fig, _axs = plt.subplot_mosaic(
        mosaic=mosaic, layout="constrained", figsize=(10, 10)
    )
    limit_x = (4, 8)
    limit_y = (2, 5)
    _iris.frame.plot(
        kind="scatter",
        x="sepal length (cm)",
        y="sepal width (cm)",
        c="target",
        cmap="viridis",
        ax=_axs["B"],
        colorbar=False,
        legend=True,
        xlim=limit_x,
        ylim=limit_y,
    )
    names = ["sepal length (cm)"]
    _iris.frame[names].plot(kind="hist", xlim=limit_x, bins=40, ax=_axs["A"])
    names = ["sepal width (cm)"]
    _iris.frame[names].plot(
        kind="hist", ax=_axs["C"], ylim=limit_y, bins=30, orientation="horizontal"
    )


if __name__ == "__main__":
    app.run()
