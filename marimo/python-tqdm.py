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
    # 進捗バーしたい（``tqdm``）
    """)


@app.cell
def _():
    import time

    return (time,)


@app.cell
def _(time):
    from tqdm import tqdm

    for _i in tqdm(range(3)):
        time.sleep(1)
    return (tqdm,)


@app.cell
def _(time, tqdm):
    for _i in tqdm(range(3), desc="進行状況"):
        time.sleep(1)


@app.cell
def _(time, tqdm):
    for _i in tqdm(range(3), desc="進行状況", ncols=80):
        time.sleep(1)


@app.cell
def _(time, tqdm):
    for _i in tqdm(range(3), desc="進行状況", ncols=80):
        time.sleep(1)


@app.cell
def _(time, tqdm):
    for _i in tqdm(range(10)):
        time.sleep(1)


@app.cell
def _():
    from tqdm.notebook import tnrange

    return (tnrange,)


@app.cell
def _(time, tnrange):
    for _i in tnrange(3, desc="1st loop"):
        for j in tnrange(10, desc="2nd loop"):
            time.sleep(1)


@app.cell
def _():
    # from tqdm.notebook import tqdm

    return


@app.cell
def _(time, tqdm):
    for _i in tqdm(range(3)):
        time.sleep(1)


if __name__ == "__main__":
    app.run()
