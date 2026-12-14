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
    # 正規表現したい（re）

    - Apacheのログをパースしてみる
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Apacheログの形式

    - https://httpd.apache.org/docs/2.4/ja/logs.html#accesslog

    ---

    Commonログ

    ```
    LogFormat "%h %l %u %t \"%r\" %>s %b" common
    ```

    ---

    Combinedログ

    - combinedにはリファラーとユーザーエージェント（＝ブラウザ）の情報が追加される

    ```
    LogFormat "%h %l %u %t \"%r\" %>s %b \"%{Referer}i\" \"%{User-agent}i\"" combined
    ```

    ---

    LTSVログ

    - パースしやすいように名前付きタブ区切りにする形式も、最近ある
    - 読みやすいように``\t``のあとに改行をいれた。運用するならこの改行は不要

    ```
    LogFormat "
    remote_host:%h\t
    ident:%l\t
    user:%u\t
    time:%{%d/%b/%Y:%H:%M:%S %z}t\t
    request:\"%r\"\t
    status:%>s\t
    size:%b\t
    referer:\"%{Referer}i\"\t
    user_agent:\"%{User-Agent}i
    " apache_ltsv
    ```
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    実サンプル
    """)


@app.cell
def _():
    s01 = """64.124.8.47 - - [01/Oct/2022:03:17:08 +0900] "GET /proffice/archives/intra-j/images/safty.gif HTTP/1.1" 200 241 "-" "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/
    537.36 (KHTML, like Gecko) Chrome/61.0.3163.79 Safari/537.36" www2.kek.jp"""
    s01
    return (s01,)


@app.cell
def _():
    s02 = """24.129.70.237 - - [01/Oct/2022:03:21:19 +0900] "GET /ja/news/highlights/2011/images/Aerosol2s.jpg HTTP/1.1" 200 24799 "https://www.kek.jp/" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Safari/605.1.15" www2.kek.jp"""
    s02
    return (s02,)


@app.cell
def _():
    s03 = """114.119.144.65 - - [01/Oct/2022:03:17:55 +0900] "GET /engineer/oho/giken/procedng/paper/met063.pdf HTTP/1.1" 200 34855 "https://www2.kek.jp/engineer/oho/giken/pr
    ocedng/html/kwall.htm" "Mozilla/5.0 (Linux; Android 7.0;) AppleWebKit/537.36 (KHTML, like Gecko) Mobile Safari/537.36 (compatible; PetalBot;+https://webmaster.pe
    talsearch.com/site/petalbot)" www2.kek.jp"""
    s03
    return (s03,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ホスト名（IPアドレス）を抽出したい

    - IPv4 : ``xxx.xxx.xxx.xxx``
      - 4組の数字をピリオドで結合した文字列
      - それぞれの数字は8ビットを10進数で表したもの（0 - 255）
      - 正規表現 : ``(\d{1,3}\.){3}\d{1,3}`` でOK
    - IPv6は``xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx``
      - 8組の文字列を``:``で結合した文字列
      - それぞれの文字列は16ビットを16進数で表したもの
      - 正規表現 : ``([0-9A-Fa-f]{0,4}\:){7}[0-9A-Fa-f]{0,4}`` でOKなはず
    """)


@app.cell
def _():
    import re

    return (re,)


@app.cell
def _(re):
    ipv4 = re.compile(r"(\d{1,3}\.){3}\d{1,3}")
    ipv4
    return (ipv4,)


@app.cell
def _(re):
    ipv6 = re.compile("([0-9A-Fa-f]{0,4}:){7}[0-9A-Fa-f]{0,4}")
    ipv6
    return (ipv6,)


@app.cell
def _(ipv4, s01):
    m = ipv4.match(s01)
    m


@app.cell
def _(ipv6, s01):
    m_1 = ipv6.match(s01)
    m_1
    return (m_1,)


@app.cell
def _(m_1, mo):
    mo.stop(m_1 is None, mo.md("マッチしませんでした"))
    m_1.re


@app.cell
def _(m_1, mo):
    mo.stop(m_1 is None, mo.md("マッチしませんでした"))
    m_1.group()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    アクセス日時を抽出したい

    - 時刻は``[``と``]``で囲まれた内容
    - 正規表現は``\[.*?\]``
    """)


@app.cell
def _(re):
    tm = re.compile(r"\[.*?\]")
    tm
    return (tm,)


@app.cell
def _(s01, tm):
    m_2 = tm.search(s01)
    m_2
    return (m_2,)


@app.cell
def _(m_2, mo):
    mo.stop(m_2 is None, mo.md("マッチしませんでした"))
    m_2.group()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    リクエストを取得したい

    - リクエストは``"GET /ja/news/highlights/2011/images/Aerosol2s.jpg HTTP/1.1"``のように``"``と``"``で挟まれた部分
    - 正規表現は``\".*?\"``
    """)


@app.cell
def _(re):
    rq = re.compile('".*?"')
    rq
    return (rq,)


@app.cell
def _(rq, s01):
    m_3 = rq.search(s01)
    m_3
    return (m_3,)


@app.cell
def _(m_3, mo):
    mo.stop(m_3 is None, mo.md("マッチしませんでした"))
    m_3.group()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Combinedログ全部盛りの正規表現を作ってみる
    """)


@app.cell
def _(s03):
    s03


@app.cell
def _():
    # regex_str = """"(\d{1,3}\.){3}\d{1,3} (\s+|-) (\s+|-) (\[.*?\]) (\".*?\") (\d+) (\d+|-) (\".*?\") (\".*?\")"""
    # regex_str = '(?P<remote_host>(\d{1,3}\.){3}\d{1,3}) (?P<ident>(\S+|-)) (?P<user>(\S+|-)) (?P<time>(\[.*?\])) (?P<request_first_line>(\"[\S\s]+?\")) (?P<status>(\d+)) (?P<size>(\d+|-)) (?P<referer>(\S+)) (?P<ua>(\"[\S\s]+?\"))'
    # regex_str = '(?P<remote_host>(\d{1,3}\.){3}\d{1,3}) (?P<ident>(\S+|-)) (?P<user>(\S+|-)) (?P<time>(\[[\S\s]+?\])) (?P<request_first_line>(\"[\S\s]+?\")) (?P<status>(\d+)) (?P<size>(\d+|-)) (?P<referer>([\S\s]+)) (?P<ua>(\"[\S\s]+?\"))'
    regex_str = r'(?P<remote_host>(\d{1,3}\.){3}\d{1,3}) (?P<ident>(\S+|-)) (?P<user>(\S+|-)) (?P<time>(\[[\S\s]+?\])) (?P<request_first_line>("[\S\s]+?")) (?P<status>(\d+)) (?P<size>(\d+|-)) (?P<referer>([\S\s]*)) (?P<ua>("[\S\s]+?"))'
    return (regex_str,)


@app.cell
def _(re, regex_str, s02):
    m_4 = re.search(regex_str, s02)
    m_4
    return (m_4,)


@app.cell
def _(m_4, mo):
    mo.stop(m_4 is None, mo.md("マッチしませんでした"))
    m_4.group()


@app.cell
def _(m_4, mo):
    mo.stop(m_4 is None, mo.md("マッチしませんでした"))
    m_4.group("remote_host")


@app.cell
def _(m_4, mo):
    mo.stop(m_4 is None, mo.md("マッチしませんでした"))
    m_4.group("ident")


@app.cell
def _(m_4, mo):
    mo.stop(m_4 is None, mo.md("マッチしませんでした"))
    m_4.group("user")


@app.cell
def _(m_4, mo):
    mo.stop(m_4 is None, mo.md("マッチしませんでした"))
    m_4.group("time")


@app.cell
def _(m_4, mo):
    mo.stop(m_4 is None, mo.md("マッチしませんでした"))
    m_4.group("request_first_line")


@app.cell
def _(m_4, mo):
    mo.stop(m_4 is None, mo.md("マッチしませんでした"))
    m_4.group("status")


@app.cell
def _(m_4, mo):
    mo.stop(m_4 is None, mo.md("マッチしませんでした"))
    m_4.group("size")


@app.cell
def _(m_4, mo):
    mo.stop(m_4 is None, mo.md("マッチしませんでした"))
    m_4.group("referer")


@app.cell
def _(m_4, mo):
    mo.stop(m_4 is None, mo.md("マッチしませんでした"))
    m_4.group("ua")


if __name__ == "__main__":
    app.run()
