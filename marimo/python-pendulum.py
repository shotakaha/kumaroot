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
    title: 日時したい（pendulum）
    subject: python
    keywords: [python, pendulum, time, datetime]
    authors: [Shota Takahashi]
    exports:
      - format: pdf
    ---
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Python標準モジュールの``time``と``datetime``、
    そして外部モジュールの``pendulum``を使って、
    よくある日時の取り扱いを比べてみました。
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ``time``と``datetime``は標準モジュールなので、そのまま読み込めます。
    ``pendulum``は``pip``などを使ってあらかじめ追加しておきます。
    今回は最新版のv3系を使いました。
    """)


@app.cell
def _():
    import time
    import datetime
    import pendulum

    pendulum.__version__
    return datetime, pendulum, time


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 現在時刻を取得したい

    スクリプトを実行した時刻など、現在時刻を取得したい場合はよくあります。
    現在時刻は、以下のメソッドで取得できます。

    1. ``datetime.datetime.now``
    2. ``pendulum.now``
    3. ``pendulum.from_timestamp``
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## datetime

    ``datetime``モジュールを使う方法です。
    これで取得できるのは、タイムゾーン情報が含まれていない`tz-naive`な日時オブジェクトです。
    """)


@app.cell
def _(datetime):
    # tz-naiveなローカルタイムを取得
    dt = datetime.datetime.now()
    print(dt)
    dt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    `astimezone`で、タイムゾーン情報を追加した`tz-aware`な日時オブジェクトを取得できます。
    タイムゾーン情報は、システムのタイムゾーンを参照します。
    """)


@app.cell
def _(datetime):
    # tz-awareなローカルタイムを取得
    # パソコンのタイムゾーン情報を利用
    dt_1 = datetime.datetime.now().astimezone()
    print(dt_1)
    dt_1


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ``datetime.datetime.now``の引数に``datetime.timezone``を指定して、任意のタイムゾーン情報を持たせることができます。
    タイムゾーン情報には、任意の名前をつけることもできます。

    以下では、日本標準時（JST / UTC+09:00）を設定しています。
    """)


@app.cell
def _(datetime):
    # JSTを自分で定義
    # JST: UTC+09:00
    jst = datetime.timezone(datetime.timedelta(hours=9), "Asia/Tokyo")
    dt_2 = datetime.datetime.now(jst)
    print(dt_2)
    dt_2


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    日時オブジェクトは世界標準時（UTC時刻）に変換できます。
    複数のタイムゾーン情報を扱う場合は、UTC時刻で揃えておくと便利かもしれません。
    世界標準時は`datetime.UTC`で指定できます。
    """)


@app.cell
def _(datetime):
    # 現在のローカルタイムを、UTCに変換
    # UTC+09:00 で取得した日時を UTC+00:00 に変換
    # i.e. -9h された時刻が取得できる
    dt_3 = datetime.datetime.now(datetime.UTC)
    print(dt_3)
    dt_3


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## pendulum

    ``pendulum``はデフォルトでタイムゾーン情報を持った日時オブジェクトを作成します。
    """)


@app.cell
def _(pendulum):
    dt_4 = pendulum.now()
    print(dt_4)
    dt_4
    return (dt_4,)


@app.cell
def _(dt_4):
    dt_4.format("YYYY-MM-DDTHH[h]mm[m]ss[s]SSSSSS[us]Z")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ``time.time()``で現在のUNIX時間を取得できます。
    ``pendulum.from_timestamp``を使って``DateTime``オブジェクトに変換できます。
    """)


@app.cell
def _(pendulum, time):
    ut = time.time()
    dt_5 = pendulum.from_timestamp(ut)
    print(ut)
    print(dt_5)
    dt_5


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## datetime -> pendulum

    ``datetime.datetime.now``で取得した日時オブジェクトは、``pendulum.instance()``で``DateTime``オブジェクトに変換できます。
    もとの日時オブジェクトがタイムゾーン情報を持たない場合は``UTC``に変換されます。
    タイムゾーン情報を持つ場合は、時間差情報が追加されます。
    """)


@app.cell
def _(datetime, pendulum):
    _lt = datetime.datetime.now()
    dt_6 = pendulum.instance(_lt)
    print(_lt)
    print(dt_6)
    dt_6


@app.cell
def _(datetime, pendulum):
    _lt = datetime.datetime.now().astimezone()
    dt_7 = pendulum.instance(_lt)
    print(_lt)
    print(dt_7)
    dt_7


@app.cell
def _(datetime, pendulum):
    _lt = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=4)))
    dt_8 = pendulum.instance(_lt)
    print(_lt)
    print(dt_8)
    dt_8


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 文字列から日付オブジェクトしたい
    """)


@app.cell
def _():
    date_string = "2024-09-10T22:18:34"
    return (date_string,)


@app.cell
def _(date_string, datetime):
    try:
        datetime.datetime.strptime(date_string, "%Y-%m-%d %H:%M:%S")
    except ValueError as e:
        print(f"ValueError: {e}")


@app.cell
def _(date_string, datetime):
    datetime.datetime.fromisoformat(date_string)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    1. ``datetime.datetime``
    2. ``pendulum.datetime``
    3. ``pendulum.local``
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ``(年, 月, 日, 時, 分, 秒, マイクロ秒)``のタプルを与えて、任意の日時オクジェクトを作成できます。
    ``datetime``モジュールはタイムゾーン情報を持たないため、``tz-naive``なオブジェクトが作成されます。
    """)


@app.cell
def _(datetime):
    dt_9 = datetime.datetime(2024, 1, 2, 3, 45, 56)
    print(dt_9)
    dt_9


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    同様のタプルを``pendulum.datetime``に与え、タイムゾーン情報を持った``tz-aware``なオブジェクトが作成できます。
    デフォルトでは``UTC``が設定されます。``tz="Asia/Tokyo``オプションを追加すると、日本時刻として作成できます。
    """)


@app.cell
def _(pendulum):
    dt_10 = pendulum.datetime(2024, 1, 2, 3, 45, 56)
    print(dt_10)
    dt_10


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ``pendulum.local``を使うと、実行環境のタイムゾーンを持った日時オブジェクトが作成できます。
    これは``pendulum.datetime(tz="local")``のエイリアスです。
    """)


@app.cell
def _(pendulum):
    dt_11 = pendulum.local(2024, 1, 2, 3, 45, 56)
    print(dt_11)
    dt_11


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 日付を変換したい

    ある日時オブジェクトを、別の並びの文字列に変換したいことがあります。
    たとえばRSSフィードの日時は``曜日（短縮）, 日 月名（短縮） 年 時:分:秒 +Z``であったり、
    ISO8601形式の日時は``年-月-日T時:分:秒+Z``であったりします。

    ``datetime``モジュールの場合、変換後の文字列は自分で指定する必要があります。
    ``pendulum``パッケージの場合、よく使われる日時の文字列はプリセットされています。
    なるべくプリセットされたものを使うのがよいでしょう。
    """)


@app.cell
def _(datetime):
    # RSS形式
    dt_12 = datetime.datetime(2024, 1, 2, 3, 45, 56)
    dt_12.strftime("%a, %d %b %Y %H:%M:%S")


@app.cell
def _(datetime):
    # ISO8601形式
    dt_13 = datetime.datetime(2024, 1, 2, 3, 45, 56)
    dt_13.strftime("%Y-%m-%dT%H:%M:%S")
    now = datetime.datetime.now().astimezone()
    now.strftime("%Y-%m-%dT%H:%M:%S.%f%z")


@app.cell
def _(pendulum):
    # RSS形式
    dt_14 = pendulum.local(2024, 1, 2, 3, 45, 56)
    dt_14.to_rss_string()


@app.cell
def _(pendulum):
    # ISO8601形式
    dt_15 = pendulum.local(2024, 1, 2, 3, 45, 56)
    dt_15.to_iso8601_string()


@app.cell
def _(pendulum):
    # ISO8601形式
    dt_16 = pendulum.local(2024, 1, 2, 3, 45, 56)
    dt_16.isoformat()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 日付を読み込みたい

    すでに保存されたデータから日付を読み込み日時オブジェクトに変換したい場合もよくあります。

    1. ``datetime.datetime.strptime``
    2. ``pendulum.from_format``
    3. ``pendulum.parse``
    """)


@app.cell
def _():
    timestamp = "2024-01-02 03:45:56"
    apache_time = "01/Sep/2012:06:05:11 +0000"
    return apache_time, timestamp


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ``datetime``モジュールでは、``datetime.datetime.strptime``を使っいます。
    """)


@app.cell
def _(datetime, timestamp):
    datetime.datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")


@app.cell
def _(apache_time, datetime):
    datetime.datetime.strptime(apache_time, "%d/%b/%Y:%H:%M:%S +0000")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ``pendulum``パッケージでは``pendulum.from_format``を使います。
    日時の指定子が``datetime``モジュールと異なる点に注意してください。
    利用可能な日付トークンは https://pendulum.eustace.io/docs/#tokens で確認できます。
    """)


@app.cell
def _(pendulum, timestamp):
    pendulum.from_format(timestamp, "YYYY-MM-DD HH:mm:ss")


@app.cell
def _(apache_time, pendulum):
    pendulum.from_format(apache_time, "DD/MMM/YYYY:HH:mm:ss ZZ")


@app.cell
def _(pendulum, timestamp):
    pendulum.from_format(timestamp, "YYYY-MM-DD HH:mm:ss", tz="local")


@app.cell
def _(apache_time, pendulum):
    pendulum.from_format(apache_time, "DD/MMM/YYYY:HH:mm:ss ZZ", tz="local")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ``pendulum.parse``で一般的な日付フォーマットをパースできます。
    タイムゾーンが指定されていない場合は、``UTC``になります。
    """)


@app.cell
def _(pendulum, timestamp):
    pendulum.parse(timestamp)


@app.cell
def _(pendulum, timestamp):
    pendulum.parse(timestamp, tz="local")


if __name__ == "__main__":
    app.run()
