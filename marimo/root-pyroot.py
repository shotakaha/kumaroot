import marimo

__generated_with = "0.26.1"
app = marimo.App()


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _():
    import subprocess

    return (subprocess,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # ROOTしたい（PyROOT）

    ## ROOT関係の環境変数を確認する

    - PyROOTを使う場合、ROOTの環境変数を適切に設定する必要がある
      - とくに``PYTHONPATH``の設定が重要
    - ROOT付属の設定スクリプトが用意されている
      - Fishシェルの場合、ROOT付属の``bin/thisroot.fish``を読み込む
    - ``thisroot.fish``は2箇所にある
      - ``$(root-config --prefix)/bin/thisroot.fish``（本体）
      - ``/opt/homebrew/bin/thisroot.fish``（エイリアス）
    - 必ず本体を読み込む
      - エイリアスを実行すると``ROOTSYS``が``/opt/homebrew``になって、うまくいかない
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 環境変数の設定

    - 次のセルを実行し、この環境でROOTを設定する
    """)


@app.cell
def _(subprocess):
    #! . $(root-config --prefix)/bin/thisroot.fish
    subprocess.call([".", "$(root-config", "--prefix)/bin/thisroot.fish"])


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 環境変数の確認

    - 必要な環境変数が設定されていることを確認する
    - 上記のコマンドが実行されていない場合は、すべて`None`になる
    """)


@app.cell
def _():
    import os

    env_names = [
        "ROOTSYS",
        "LD_LIBRARY_PATH",
        "DYLD_LIBRARY_PATH",
        "PYTHONPATH",
        # "MANPATH",
        "CMAKE_PREFIX_PATH",
        "JUPYTER_PATH",
        "JUPYTER_CONFIG_DIR",
    ]

    for name in env_names:
        k = name
        v = os.environ.get(name)
        print(f"{k}: {v}")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## PyROOTの動作確認

    - ``import ROOT``でPyROOTをインポートする
    - ``ROOT.__version__``でバージョンを確認する
    - ``ROOT.__file__``で実体があるパスを確認する
    """)


@app.cell
def _(mo):
    import importlib.util

    mo.stop(
        importlib.util.find_spec("ROOT") is None,
        mo.md("PyROOT（`ROOT`）が必要です。インストール後に実行してください。"),
    )
    import ROOT

    ROOT.__version__
    return (ROOT,)


@app.cell
def _(ROOT):
    ROOT.__file__


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    CERNがウェブで公開しているチュートリアルに沿って確認する
    """)


@app.cell
def _():
    from ROOT import TCanvas, TPad, gBenchmark, TFormula, TF1, TPaveLabel, TH1F, TFile

    return TCanvas, TF1, TFile, TFormula, TH1F, TPad, TPaveLabel, gBenchmark


@app.cell
def _(TCanvas):
    # TCanvas("name", "title", wwidth, wheight)
    # TCanvas("name", "title", wtopx, wtopy, wwidth, wheight)
    c1 = TCanvas("c1", "The FillRandom example", 500, 500)
    return (c1,)


@app.cell
def _(TPad):
    # TPad("name", "title", xlow, ylow, xup, yup, color, bordersize, bordermode)
    pad1 = TPad("pad1", "The pad with the function", 0.05, 0.50, 0.95, 0.95)
    pad2 = TPad("pad2", "The pad with the histogram", 0.05, 0.05, 0.95, 0.45)
    return pad1, pad2


@app.cell
def _(pad1, pad2):
    pad1.Draw()
    pad2.Draw()


@app.cell
def _(pad1):
    pad1.cd()


@app.cell
def _(gBenchmark):
    gBenchmark.Start("fillrandom")


@app.cell
def _(TFormula):
    # TFormula("name", "formula")
    formula1 = TFormula("formula1", "abs(sin(x)/x)")
    return (formula1,)


@app.cell
def _(TF1):
    # TF1("name", "formula", xmin, xmax)
    sqroot = TF1("sqroot", "x * gaus(0) + [3] * formula1", 0, 10)
    sqroot.SetParameters(10, 4, 1, 20)
    sqroot.SetLineColor(4)
    sqroot.SetLineWidth(6)
    return (sqroot,)


@app.cell
def _(pad1):
    pad1.SetGridx()
    pad1.SetGridy()
    pad1.GetFrame().SetBorderMode(-1)
    pad1.GetFrame().SetBorderSize(5)


@app.cell
def _(TPaveLabel, c1, sqroot):
    sqroot.Draw()
    lfunction = TPaveLabel(5, 39, 9.8, 46, "The sqroot function")
    lfunction.Draw()
    c1.Update()


@app.cell
def _(c1):
    c1.Update()


@app.cell
def _(pad2):
    pad2.cd()
    pad2.GetFrame().SetBorderMode(-1)
    pad2.GetFrame().SetBorderSize(5)


@app.cell
def _(TH1F, c1):
    # TH1F("name", "title", nbinsx, xlow, xup)
    # TH1F("name", "title", nbinsx, xbins)
    h1f = TH1F("h1f", "Test Random Numbers", 200, 0, 10)
    h1f.SetFillColor(45)
    h1f.FillRandom("sqroot", 10000)
    h1f.Draw()
    c1.Update()
    return (h1f,)


@app.cell
def _(TFile, formula1, gBenchmark, h1f, sqroot):
    # TFile("filename", "mode")
    f = TFile("fillrandom-py.root", "RECREATE")
    formula1.Write()
    sqroot.Write()
    h1f.Write()
    gBenchmark.Show("fillrandom")


@app.cell
def _():
    from ROOT import gROOT

    gROOT.GetListOfCanvases().Draw()


@app.cell
def _():
    from ROOT import gStyle

    return (gStyle,)


@app.cell
def _(gStyle):
    gStyle.SetPadGridX


@app.cell
def _(c1, h1f):
    h1f.Draw()
    c1.Update()
    c1.Draw()


@app.cell
def _(c1):
    c1.Draw()


if __name__ == "__main__":
    app.run()
