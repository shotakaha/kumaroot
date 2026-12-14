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
    # Sandbox of KumaROOT

    各種パッケージの使いかたを、Jupyter Notebooksを使って確認するスペースです。
    ファイル名は``パッケージ名.ipynb``として、基本的な使い方を確認しています。
    確認結果は``mystmd``を使ってノートブックをそのままHTMLに変換しています。
    """)


if __name__ == "__main__":
    app.run()
