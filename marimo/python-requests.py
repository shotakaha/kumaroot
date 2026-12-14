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
    # HTTP操作モジュールの比較

    - `requests`: https://requests.readthedocs.io/en/latest/user/quickstart/
    - `httpx`: https://www.python-httpx.org/
    - `urllib.request`: https://docs.python.org/3/library/urllib.request.html#module-urllib.request
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    リクエストを送るURLは``https://httpbin.org``にする。
    このサーバーは、HTTPリクエストとレスポンスの動作をテストするための無料のサービス。

    ``https://httpbin.org/get``はエコーサーバーになっていて、送信したHTTPリクエストの結果を、JSON形式のコンテンツで返してくれます。
    APIの開発やクライアントの挙動をデバッグする際に非常に便利です。
    """)


@app.cell
def _():
    # TARGET_URL = "https://example.com"
    TARGET_URL = "https://httpbin.org/get"
    return (TARGET_URL,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    インポート

    - `urllib.request`: 標準モジュール
    - `requests`: `poetry add requests --group dev`
    - `httpx`: `poetry add httpx --group dev`
    """)


@app.cell
def _():
    import urllib.request
    import urllib.parse
    import requests
    import httpx
    from pathlib import Path

    print(f"requests.__version__={requests.__version__!r}")
    print(f"httpx.__version__={httpx.__version__!r}")
    return Path, httpx, requests, urllib


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # リクエストの作成

    基本となる`GET`メソッドで、URLをリクエストしてみます。
    `urllib`は`urlopen`関数を使います。
    `requests`と`httpx`は`get`関数を使います。
    """)


@app.cell
def _(TARGET_URL, httpx, requests, urllib):
    r_url = urllib.request.urlopen(TARGET_URL, timeout=5)
    r_req = requests.get(TARGET_URL, timeout=5)
    r_hpx = httpx.get(TARGET_URL, timeout=5)
    return r_hpx, r_req, r_url


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 結果を確認

    `urllib`はオブジェクトのアドレスが返ってくるので、実行結果がすぐにはわかりませんが、`requests`と`httpx`はオブジェクトを`print`するだけで実行結果が確認できます。
    """)


@app.cell
def _(r_hpx, r_req, r_url):
    print(f"{r_url=}")
    print(f"{r_req=}")
    print(f"{r_hpx=}")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    オブジェクトの型を確認
    """)


@app.cell
def _(r_hpx, r_req, r_url):
    print(f"{type(r_url)=}")
    print(f"{type(r_req)=}")
    print(f"{type(r_hpx)=}")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    関数のシグネチャ

    ```python
    urllib.request.urlopen(
        url,    # str or Requestオブジェクト
        data=None,
        timeout=<object object at 0x1022b4840>,
        *,
        cafile=None,      # CA情報
        capath=None,      # CA情報
        cadefault=False,  # ignored by default
        context=None,     # ssl.SSLContext instance
    )
    ```

    ```python
    requests.get(
        url,
        params=None,   # dict
        **kwargs,      # request(kwargs)
        )

    requests.request(
        method,    # str: ["GET", "OPTIONS", "HEAD", "POST", "PUT", "PATCH", "DELETE"]
        url,
        **kwargs,  # params, data, headers, cookies, timeout, cert,
        )
    ```

    ```python
    httpx.get(
        url: 'URL | str',
        *,
        params: 'QueryParamTypes | None' = None,
        headers: 'HeaderTypes | None' = None,
        cookies: 'CookieTypes | None' = None,
        auth: 'AuthTypes | None' = None,
        proxy: 'ProxyTypes | None' = None,
        proxies: 'ProxiesTypes | None' = None,
        follow_redirects: 'bool' = False,
        cert: 'CertTypes | None' = None,
        verify: 'VerifyTypes' = True,
        timeout: 'TimeoutTypes' = Timeout(timeout=5.0),
        trust_env: 'bool' = True,
    ) -> 'Response'
    ```
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # ヘッダーを操作したい

    - レスポンスのヘッダー確認する
    - リクエストにヘッダーを追加する
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## レスポンスのヘッダーを確認する

    レスポンスで取得したオブジェクトにはヘッダー情報が含まれています。
    `urllib.request`は`r.headers.items()`、
    `requests`と`httpx`は`r.headers`で確認できます。
    """)


@app.cell
def _(r_hpx, r_req, r_url):
    print(f"{r_url.headers.items()=}")
    print(f"{r_req.headers=}")
    print(f"{r_hpx.headers=}")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## リクエストにヘッダーを追加する

    `requests.get`と`httpx.get`は`headers`オプションで、ヘッダー情報を追加できます。
    `urllib.request`では`urllib.request.Request`オジェクトを作成し、`urlopen`に渡すことで、ヘッダー情報を追加できます。
    """)


@app.cell
def _(TARGET_URL, httpx, requests, urllib):
    HEADERS = {"user-agent": "kumaroot-test/0.0.1"}
    r = urllib.request.Request(url=TARGET_URL, headers=HEADERS, method="GET")
    r_url_1 = urllib.request.urlopen(r, timeout=5)
    r_req_1 = requests.get(TARGET_URL, headers=HEADERS, timeout=5)
    r_hpx_1 = httpx.get(TARGET_URL, headers=HEADERS, timeout=5)
    return r, r_hpx_1, r_req_1, r_url_1


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    追加した情報は、それぞれのモジュールの`Request`オブジェクトで確認できる。
    """)


@app.cell
def _(r, r_hpx_1, r_req_1):
    print(f"r.headers={r.headers!r}")
    print(f"r_req.request.headers={r_req_1.request.headers!r}")
    print(f"r_hpx.request.headers={r_hpx_1.request.headers!r}")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    レスポンスには含まれない
    """)


@app.cell
def _(r_hpx_1, r_req_1, r_url_1):
    print(f"r_url.headers.items()={r_url_1.headers.items()!r}")
    print(f"r_req.headers={r_req_1.headers!r}")
    print(f"r_hpx.headers={r_hpx_1.headers!r}")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # クエリ操作したい

    - リクエストするときにクエリ（＝パラメーター）を追加したい

    `requests.get`と`httpx.get`は`params`オプションで追加できる。
    `urllib`モジュールでは、`urllib.parse.urlencode`でURLを作成し、`urlopen`または、`urllib.request.Request`に渡すことで追加できる。
    """)


@app.cell
def _(TARGET_URL, httpx, requests, urllib):
    HEADERS_1 = {"user-agent": "kumaroot-test/0.0.1"}
    PARAMS = {"key1": "valu1", "key2": "value2"}
    _PARAMS_URL = TARGET_URL + "?" + urllib.parse.urlencode(query=PARAMS)
    r_1 = urllib.request.Request(url=_PARAMS_URL, headers=HEADERS_1, method="GET")
    r_url_2 = urllib.request.urlopen(r_1, timeout=5)
    r_req_2 = requests.get(TARGET_URL, headers=HEADERS_1, params=PARAMS, timeout=5)
    r_hpx_2 = httpx.get(TARGET_URL, headers=HEADERS_1, params=PARAMS, timeout=5)
    return HEADERS_1, r_hpx_2, r_req_2, r_url_2


@app.cell
def _(r_hpx_2, r_req_2, r_url_2):
    print(f"r_url.url={r_url_2.url!r}")
    print(f"r_req.request.url={r_req_2.request.url!r}")
    print(f"r_hpx.request.url={r_hpx_2.request.url!r}")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # ステータスを確認したい

    ``httpbin.org/status/ステータスコード``を使って、200番台（SUCCESS）以外の状態のレスポンスを確認できます。
    `urllib.request`は例外処理が必要です。
    `requests`と`httpx`は不要です。
    """)


@app.cell
def _(httpx, requests, urllib):
    TARGET_URL_1 = "https://httpbin.org/status/401"
    # TARGET_URL = "https://httpbin.org/status/200"
    try:
        r_url_3 = urllib.request.urlopen(TARGET_URL_1, timeout=5)
    except urllib.error.HTTPError as e:
        r_url_3 = e
        print(e)
        print(f"e.url={e.url!r}")
        print(f"e.code={e.code!r}")
        print(f"e.reason={e.reason!r}")
    r_req_3 = requests.get(TARGET_URL_1, timeout=5)
    r_hpx_3 = httpx.get(TARGET_URL_1, timeout=5)
    return TARGET_URL_1, r_hpx_3, r_req_3, r_url_3, urllib


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    例外処理が発生すると、`r_url`が生成されないため、以下は`requests`と`httpx`のレスポンスを確認する
    """)


@app.cell
def _(r_hpx_3, r_req_3):
    print(f"r_req.status_code={r_req_3.status_code!r}")
    print(f"r_hpx.status_code={r_hpx_3.status_code!r}")


@app.cell
def _(r_hpx_3, r_req_3):
    print(f"r_req.ok={r_req_3.ok!r}")
    print(f"r_hpx.is_success={r_hpx_3.is_success!r}")


@app.cell
def _(r_hpx_3, r_req_3, r_url_3):
    print(f"r_url.reason={r_url_3.reason!r}")
    print(f"r_req.reason={r_req_3.reason!r}")
    print(f"r_hpx.reason_phrase={r_hpx_3.reason_phrase!r}")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # レスポンスを確認

    - `r.text` : `str`
    - `r.content` : `bytes`
    - `r.json()` : `dict`
    """)


@app.cell
def _(TARGET_URL_1, httpx, requests, urllib):
    TARGE_URL = "https://httpbin.org/get"
    try:
        r_url_4 = urllib.request.urlopen(TARGET_URL_1, timeout=5)
    except urllib.error.HTTPError as e:
        r_url_4 = e
    r_req_4 = requests.get(TARGET_URL_1, timeout=5)
    r_hpx_4 = httpx.get(TARGET_URL_1, timeout=5)
    return r_hpx_4, r_req_4, r_url_4


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## `urllib.request`

    - `read()`: レスポンスのデータをbytes形式で一括で読み込む
    - `readline()`: レスポンスから1行ずつデータを読み込む
    - `readlines()`: レスポンスのすべての行をリスト型で読み込む

    これらの関数はデータを「ストリーム」で読み込むため、終端で空になる
    """)


@app.cell
def _(r_url_4):
    _data = r_url_4.read()
    _content = _data.decode("utf-8")
    with open("content_urllib.txt", "w") as _f:
        print(_content)
        _f.write(_content)


@app.cell
def _(r_req_4):
    _content = r_req_4.text
    with open("content_requests.txt", "w") as _f:
        print(_content)
        _f.write(_content)


@app.cell
def _(r_hpx_4):
    r_hpx_4.encoding = "utf-8"
    _content = r_hpx_4.text
    with open("content_httpx.txt", "w") as _f:
        print(_content)
        _f.write(_content)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 実際のユースケースで確認
    """)


@app.cell
def _():
    DUMMY_URL = "https://docs.google.com/spreadsheets/d/16Sc_UgShNuxMfRnBiFsjmfThE1VfVhJf3jgmxNvFeEI/edit?gid=0#gid=0"
    EXPORT_URL = "https://docs.google.com/spreadsheets/d/16Sc_UgShNuxMfRnBiFsjmfThE1VfVhJf3jgmxNvFeEI/export?gid=0&format=csv"
    BASE_URL = "https://docs.google.com/spreadsheets/d/16Sc_UgShNuxMfRnBiFsjmfThE1VfVhJf3jgmxNvFeEI/export"
    PARAMS_1 = {"gid": "0", "format": "csv"}
    return BASE_URL, PARAMS_1


@app.cell
def _(BASE_URL, HEADERS_1, PARAMS_1, httpx, requests, urllib):
    _PARAMS_URL = BASE_URL + "?" + urllib.parse.urlencode(query=PARAMS_1)
    r_2 = urllib.request.Request(url=_PARAMS_URL, headers=HEADERS_1, method="GET")
    r_url_5 = urllib.request.urlopen(r_2, timeout=5)
    r_req_5 = requests.get(BASE_URL, headers=HEADERS_1, params=PARAMS_1, timeout=5)
    r_hpx_5 = httpx.get(
        BASE_URL, headers=HEADERS_1, params=PARAMS_1, timeout=5, follow_redirects=True
    )
    return r_hpx_5, r_req_5, r_url_5


@app.cell
def _(Path, r_hpx_5, r_req_5, r_url_5):
    _data = r_url_5.read()
    _content = _data.decode("utf-8")
    p = Path("content_urllib.csv")
    p.write_text(_content, encoding="utf-8")
    print(f"saved {p}")
    p = Path("content_requests.csv")
    p.write_text(r_req_5.text, encoding="utf-8")
    print(f"saved {p}")
    p = Path("content_httpx.csv")
    p.write_text(r_hpx_5.text, encoding="utf-8")
    print(f"saved {p}")


if __name__ == "__main__":
    app.run()
