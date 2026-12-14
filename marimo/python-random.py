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
    title: 擬似乱数したい（random / secrets）
    ---
    """)


@app.cell
def _():
    import random
    import secrets
    import numpy as np
    import scipy as sp

    print(f"NumPy: {np.__version__}")
    print(f"SciPy: {sp.__version__}")
    return np, random, secrets


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 乱数シードしたい
    """)


@app.cell
def _(random):
    random.seed(511)
    random.random()


@app.cell
def _(np):
    _rng = np.random.default_rng(511)
    _rng.random()
    _rng.random(5)  # size=5


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 一様分布したい

    0.0以上1.0未満の範囲の浮動小数点で一様分布する乱数を生成します。
    """)


@app.cell
def _(random):
    random.random()


@app.cell
def _(np):
    _rng = np.random.default_rng()
    _rng.random()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 任意の範囲で一様分布したい

    `a`以上`b`以下の範囲の浮動小数点で一様分布する乱数を生成します。
    """)


@app.cell
def _(random):
    random.uniform(1, 5)


@app.cell
def _(np):
    _rng = np.random.default_rng()
    _rng.uniform(1, 5)
    _rng.uniform(1, 5, 5)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 整数したい

    `a`以上`b`以下の範囲の整数で一様分布する乱数を生成します。
    """)


@app.cell
def _(random):
    random.randint(1, 100)


@app.cell
def _(np):
    _rng = np.random.default_rng()
    _rng.integers(1, 100)
    _rng.integers(1, 100, 5)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # ガウス分布したい
    """)


@app.cell
def _(random):
    # random.gauss(100, 10)
    random.gauss()  # mu=0.0, sigma=1.0


@app.cell
def _(np):
    _rng = np.random.default_rng()
    _rng.normal()
    _rng.normal(100, 10)
    _rng.normal(100, 10, 5)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # リストしたい
    """)


@app.cell
def _(random):
    _seq = ["いち", "に", "さん"]
    random.choice(_seq)


@app.cell
def _(np):
    _seq = ["いち", "に", "さん"]
    _rng = np.random.default_rng()
    _rng.choice(_seq)
    _rng.choice(_seq, 5)


@app.cell
def _(secrets):
    from pathlib import Path

    p = Path("/usr/share/dict/words")
    with p.open() as f:
        words = [word.strip() for word in f]
        s = secrets.choice(words)
        print(s)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 乱数トークンしたい

    推測しにくいトークンを生成
    """)


@app.cell
def _(secrets):
    print(secrets.token_bytes())
    print(secrets.token_bytes(32))
    print(secrets.token_bytes(10))
    print(secrets.token_bytes(20))
    print(secrets.token_bytes(30))
    print(secrets.token_bytes(40))


@app.cell
def _(secrets):
    # 16進数
    print(secrets.token_hex())
    print(secrets.token_hex(32))
    print(secrets.token_hex(10))
    print(secrets.token_hex(20))
    print(secrets.token_hex(30))
    print(secrets.token_hex(40))


@app.cell
def _(secrets):
    print(secrets.token_urlsafe())
    print(secrets.token_urlsafe(32))
    print(secrets.token_urlsafe(10))
    print(secrets.token_urlsafe(20))
    print(secrets.token_urlsafe(30))
    print(secrets.token_urlsafe(40))


if __name__ == "__main__":
    app.run()
