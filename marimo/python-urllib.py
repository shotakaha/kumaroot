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
    # URL操作したい

    - `URL`の構成要素
      - `scheme://netloc/path;parameters?query#fragment`
    """)


@app.cell
def _():
    TEST_URL = (
        "https://example.com/path1/path2/path3.html?key1=value1&key2=value2#fragment1"
    )
    return (TEST_URL,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # urlparse

    - `urlparse`でURLをパースできる
    - `urlparse` -> `ParseResult`が返ってくる
    - `ParseResult`はnamed tupleみたいなオブジェクト
    - URLにアクセスせずにURLを操作できる
    """)


@app.cell
def _(TEST_URL):
    from urllib.parse import urlparse

    p = urlparse(url=TEST_URL)
    print(f"{p=}")
    print(f"{p.scheme=}")
    print(f"{p.netloc=}")
    print(f"{p.path=}")
    print(f"{p.params=}")
    print(f"{p.query=}")
    print(f"{p.fragment=}")
    return (urlparse,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    `allow_fragments=False`にすると、フラグメントはクエリに含まれる
    """)


@app.cell
def _(TEST_URL, urlparse):
    p_1 = urlparse(url=TEST_URL, allow_fragments=False)
    # print(f"{p=}")
    print(f"p.query={p_1.query!r}")
    print(f"p.fragment={p_1.fragment!r}")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # urlsplit

    - `urlsplit`でURLを分割できる
    - `urlsplit` -> `SplitResult`オブジェクト
    - `SplitResult`も named tuple みたいなオブジェクト
    """)


@app.cell
def _(TEST_URL):
    from urllib.parse import urlsplit

    s = urlsplit(url=TEST_URL)
    print(f"{s=}")
    print(f"{s.scheme=}")
    print(f"{s.netloc=}")
    print(f"{s.path=}")
    print(f"{s.query=}")
    print(f"{s.fragment=}")
    return (urlsplit,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # urldefrag

    - `urldefrag`でフラグメントを抽出できる
    - `urldefrag` -> `DefragResult`オブジェクト
    - `DefragResult`もnamed tupleみたいなオブジェクト
    - フラグメントを抽出するだけなので、あまり使い所がわからない
    """)


@app.cell
def _(TEST_URL):
    from urllib.parse import urldefrag

    d = urldefrag(url=TEST_URL)
    print(f"{d=}")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # parse_qs

    - `parse_qs`でクエリを辞書型に変換できる
    - `parse_qsl`でクエリをリスト型に変換できる
    """)


@app.cell
def _(TEST_URL, urlparse, urlsplit):
    from urllib.parse import parse_qs, parse_qsl

    p_2 = urlparse(url=TEST_URL)
    s_1 = urlsplit(url=TEST_URL)
    return p_2, parse_qs, parse_qsl, s_1


@app.cell
def _(p_2, parse_qs):
    parse_qs(p_2.query)


@app.cell
def _(parse_qs, s_1):
    parse_qs(s_1.query)


@app.cell
def _(p_2, parse_qsl):
    parse_qsl(p_2.query)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # urlencode
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - `urlencode`で辞書型／リスト型のクエリを文字列に戻すことができる
    """)


@app.cell
def _():
    from urllib.parse import urlencode

    _q = {"key1": "value1", "key2": "value2", "key3": "value3"}
    urlencode(query=_q)
    return (urlencode,)


@app.cell
def _(urlencode):
    _q = [("key1", "value1"), ("key2", "value2"), ("key3", "value3")]
    urlencode(query=_q)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    `parse_qs` / `parse_qsl`したオブジェクトを復元できる
    """)


@app.cell
def _(p_2, parse_qs, urlencode):
    _q = parse_qs(p_2.query)
    print(f"q={_q!r}")
    urlencode(_q, doseq=True)


@app.cell
def _(p_2, parse_qsl, urlencode):
    _q = parse_qsl(p_2.query)
    print(f"q={_q!r}")
    urlencode(_q, doseq=True)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Requestsを組み合わせる

    - `parse_qs` / `parse_qsl`で得られたオブジェクトは、`requests.get`の`params`オプションにそのまま渡すことができる
    """)


@app.cell
def _(parse_qs, s_1):
    import requests

    _response = requests.get(url="https://httpbin.org/get", params=parse_qs(s_1.query))
    _response.url
    return (requests,)


@app.cell
def _(parse_qsl, requests, s_1):
    _response = requests.get(url="https://httpbin.org/get", params=parse_qsl(s_1.query))
    _response.url


if __name__ == "__main__":
    app.run()
