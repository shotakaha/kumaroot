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
    # pexpect

    - `pexpect`で対話処理を自動化する
    - `rsync`でリモートサーバーからローカルにデータを同期する
    - `ssh`ログインしてサーバー情報をファイルに出力する
    """)


@app.cell
def _():
    import os

    import pexpect

    print(f"{pexpect.__version__=}")
    return os, pexpect


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    環境変数を読み込む
    """)


@app.cell
def _():
    import dotenv

    dotenv.load_dotenv()


@app.cell
def _(os):
    hostname = os.environ.get("HOST")
    username = os.environ.get("USER")
    password = os.environ.get("PASSWORD")
    return hostname, password, username


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - `pexect.spwan`で`rsync`コマンドを実行する
    - ホストに接続すると表示される`password:`という文字列を`expect`する
    """)


@app.cell
def _(hostname, username):
    options = ["-auvz", "--dry-run", '--rsync-path="~/.local/bin/rsync"']
    src = f"{username}@{hostname}:~/README.md"
    dest = "."
    cmd = (" ").join(["rsync", *options, src, dest])
    # cmd
    return (cmd,)


@app.cell
def _(cmd, pexpect):
    child = pexpect.spawn(cmd)
    child.expect(["password:"])
    return (child,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - `password:`の文字列を確認したら、`sendline`でパスワードを送信する
    - パスワード認証に成功すると`rsync`でファイル転送が開始する
    - 転送終了の判断のために`pexpect.EOF`を`expect`
    """)


@app.cell
def _(child, password, pexpect):
    child.sendline(password)
    child.expect(pexpect.EOF)
    child.terminate()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - 転送時に標準出力に表示された内容は、`expect`でマッチした文字列の前（`before`）で確認できる
    - `before`はバイナリー文字列になっているため`.decode("utf-8")`でテキスト文字列に変換する
    """)


@app.cell
def _(child):
    print(child.before.decode("utf-8"))
    # print(child.after.decode("utf-8"))


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - `pexpect.pxssh`モジュールを使ってSSH接続する
    - `ssh`接続してファイルを作成する
    """)


@app.cell
def _():
    from pexpect import pxssh

    return (pxssh,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - ログインに必要な情報を準備する
    - パスワードはソースコードにベタ書きせず、環境変数などから読み込む
    """)


@app.cell
def _(os):
    hostname_1 = os.environ.get("HOST")
    username_1 = os.environ.get("USER")
    password_1 = os.environ.get("PASSWORD")
    return hostname_1, password_1, username_1


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - `pexpext.pxssh.pxssh()`オブジェクトを初期化する
      - `encoding="utf-8"`を指定すると、`.decode`が不要になる
    - `.login`でSSHログインする
      - 初回のパスワード認証時にはRSAキーを`known_hosts`に登録する必要がある
      - そのような処理もうまくやってくれる（らしい）
      - ログインに成功すると`True`が返ってくるので、成功／失敗に使える？
    - 接続できないと`ExceptionPxssh`クラスを送出する
      - `Could not establish connection to host`
    """)


@app.cell
def _(hostname_1, mo, password_1, pxssh, username_1):
    mo.stop(
        not (hostname_1 and password_1 and username_1),
        mo.md("`HOST`・`USER`・`PASSWORD`を環境変数に設定すると実行できます。"),
    )
    ssh = pxssh.pxssh(encoding="utf-8")
    connected = ssh.login(hostname_1, username_1, password_1)
    return (ssh,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - `uptime`コマンドを実行する
    - コマンド実行後に、プロンプトが返ってくるのを待つ
      - `.prompt()`という便利関数がある
      - `.expect("[\\$\\#]")`と同等
    - 実行結果は`.before`で確認できる
    """)


@app.cell
def _(ssh):
    ssh.sendline("uptime")
    ssh.prompt()
    print(ssh.before)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - `touch`コマンドで空のファイルを作成する
    """)


@app.cell
def _(ssh):
    ssh.sendline("netstat")
    ssh.prompt()
    print(ssh.before)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - 終わったらログアウトする
    """)


@app.cell
def _(ssh):
    ssh.logout()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - `pxssh.pxssh`オブジェクトを調べた
    - `.prompt()`で処理を待てるのは、`.PROMPT`が設定されているから
    - `.PROMPT`の初期値は``'\\[PEXPECT\\][\\$\\#] '``になってる
      - `\\[PEXPECT\\]` => `[PEXPECT]` : これはよくわからない
      - `[\\$\\#]` => `$`（通常ユーザー） or `#`（管理者ユーザー）
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # おまけ

    - `pxssh`をまねして、`pexpect.spawn`でSSH接続する
    """)


@app.cell
def _(os):
    hostname_2 = os.environ.get("HOST")
    username_2 = os.environ.get("USER")
    password_2 = os.environ.get("PASSWORD")
    return hostname_2, password_2, username_2


@app.cell
def _(hostname_2, username_2):
    cmd_1 = " ".join(["ssh", f"{username_2}@{hostname_2}"])
    # PROMPT = "[\\$\\#] "
    PROMPT = ["\\$", "\\#"]
    return PROMPT, cmd_1


@app.cell
def _(cmd_1, pexpect):
    child_1 = pexpect.spawn(cmd_1)
    child_1.expect("password:")
    print(child_1.before.decode("utf-8"))
    return (child_1,)


@app.cell
def _(PROMPT, child_1, password_2):
    child_1.sendline(password_2)
    child_1.expect(PROMPT)
    print(child_1.before.decode("utf-8"))


@app.cell
def _(PROMPT, child_1):
    child_1.sendline("uptime")
    child_1.expect(PROMPT)
    print(child_1.before.decode("utf-8"))


@app.cell
def _(PROMPT, child_1):
    child_1.sendline("last")
    child_1.expect(PROMPT)
    print(child_1.before.decode("utf-8"))


@app.cell
def _(child_1):
    child_1.terminate(force=True)


if __name__ == "__main__":
    app.run()
