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
    # バージョン情報したい

    - ``platform``
    - ``sys``
    - ``os``
    """)


@app.cell
def _():
    import platform
    import sys
    import os

    return os, platform, sys


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## OS情報

    - `uname`コマンドの内容を取得できる
      - ``os.uname``と``platform.uname``がある
      - ``platform.uname``を使えばよさそう
    """)


@app.cell
def _(os):
    os.uname()


@app.cell
def _(platform):
    platform.uname()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - プラットフォーム名（OS名）を取得できる
      - ``sys.platform``と``platform.system``がある
      - ``platform.system``を使えばよさそう
    - macOSの場合`Darwin`になる
    """)


@app.cell
def _(sys):
    sys.platform


@app.cell
def _(platform):
    platform.system()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - ホスト名を確認できる
    """)


@app.cell
def _(platform):
    platform.node()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - リリース番号を確認できる
    """)


@app.cell
def _(platform):
    platform.release()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - OS情報の詳細を確認できる
    """)


@app.cell
def _(platform):
    platform.version()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## アーキテクチャー
    """)


@app.cell
def _(platform):
    platform.platform()


@app.cell
def _(platform):
    platform.mac_ver()


@app.cell
def _(platform):
    platform.machine()


@app.cell
def _(platform):
    platform.processor()


@app.cell
def _(platform):
    platform.architecture()


@app.cell
def _(os):
    os.cpu_count()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Python情報
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - 実行時のPythonパスを確認できる
      - ``sys``しかない
    """)


@app.cell
def _(sys):
    sys.executable


@app.cell
def _(platform):
    platform.sys.executable


@app.cell
def _(sys):
    sys.implementation


@app.cell
def _(sys):
    sys.version


@app.cell
def _(platform):
    platform.python_version()


@app.cell
def _(platform):
    platform.python_version_tuple()


@app.cell
def _(platform):
    platform.python_build()


@app.cell
def _(platform):
    platform.python_branch()


@app.cell
def _(platform):
    platform.python_compiler()


@app.cell
def _(platform):
    platform.python_implementation()


@app.cell
def _(platform):
    platform.python_revision()


if __name__ == "__main__":
    app.run()
