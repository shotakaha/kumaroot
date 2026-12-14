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
    # TOMLしたい（`tomllib`）

    - `tomllib`はPython3.11で追加されたTOMLパーサー
    - https://docs.python.org/3/library/tomllib.html
    - https://toml.io/en/
    """)


@app.cell
def _():
    import tomllib

    return (tomllib,)


@app.cell
def _(tomllib):
    _s = '\ninteger = 1\nstring = "two"\nnumber = 3.0\n'
    tomllib.loads(_s)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    リスト
    """)


@app.cell
def _(tomllib):
    _s = "\nintegers = [1, 2, 3]\ncolors = [ \"red\", \"yellow\", \"green\" ]\nnested_arrays_of_ints = [ [ 1, 2 ], [3, 4, 5] ]\nnested_mixed_array = [ [ 1, 2 ], [\"a\", \"b\", \"c\"] ]\nstring_array = [ \"all\", 'strings', '''are the same''', '''type''' ]\nnumbers = [ 0.1, 0.2, 0.5, 1, 2, 5 ]\n"
    tomllib.loads(_s)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    テーブル
    """)


@app.cell
def _(tomllib):
    _s = '\n# Top-level table begins.\nname = "Fido"\nbreed = "pug"\n\n# Top-level table ends.\n[owner]\nname = "Regina Dogman"\nmember_since = 1999-08-04\n\n[table-1]\nkey1 = "some string"\nkey2 = 123\n\n[table-2]\nkey1 = "another string"\nkey2 = 456\n'
    tomllib.loads(_s)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    インライン・テーブル

    - テーブルとインライン・テーブルは互換性がある
    - どちらで書いてもよい
    """)


@app.cell
def _(tomllib):
    _s = '\n# インライン・テーブル\nname = { first = "Tom", last = "Preston-Werner" }\npoint = { x = 1, y = 2 }\n\n# テーブル\n[animal]\ntype.name = "pug"\n'
    tomllib.loads(_s)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    テーブルの中の配列

    ```python
    {"key": [
        {"k1": "v1"},
        {"k2": "v2"}
        ]
    }
    ```
    """)


@app.cell
def _(tomllib):
    _s = '\n[[products]]\nname = "Hammer"\nsku = 738594937\n\n[[products]]  # empty table within the array\n\n[[products]]\nname = "Nail"\nsku = 284758393\n\ncolor = "gray"\n'
    tomllib.loads(_s)


if __name__ == "__main__":
    app.run()
