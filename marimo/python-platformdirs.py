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
    # 定番ディレクトリしたい（platformdirs）

    - https://platformdirs.readthedocs.io/en/latest/
    - https://pypi.org/project/platformdirs/
    - https://github.com/platformdirs/platformdirs
    """)


@app.cell
def _():
    import platformdirs

    return (platformdirs,)


@app.cell
def _():
    appauthor = "アプリの作者"
    appname = "アプリ名"
    version = "バージョン番号"


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    文字列を返す``user_xxx_dir``と
    Pathオブジェクトを返す``user_xxx_path``がある
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## ユーザーデータ

    ```python
    user_data_dir(
        appname: str,
        appauthor: str,
        version: str,
        roaming: bool,
        ensure_exists: bool,
    )
    ```
    """)


@app.cell
def _(platformdirs):
    # 引数なし

    platformdirs.user_data_dir()


@app.cell
def _(platformdirs):
    # アプリ名を指定
    platformdirs.user_data_dir(appname="アプリ名")


@app.cell
def _(platformdirs):
    # アプリ名、バージョンを指定
    platformdirs.user_data_dir(appname="アプリ名", version="メジャー番号.マイナー番号")


if __name__ == "__main__":
    app.run()
