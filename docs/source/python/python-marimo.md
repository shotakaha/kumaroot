# ノートブックしたい（`marimo`）

```console
$ marimo edit notebook.py
```

`marimo`は`.py`ファイルとして保存されるリアクティブなPythonノートブックです。
`.py`なのでGitで差分を確認しやすく、ソースコードとして管理できます。

:::{seealso}

Jupyter Notebookからの移行は[`jupytext`](python-jupytext.md)、
ノートブックの環境構築は[`uv`](python-uv.md)も参照してください。

:::

## インストールしたい（`marimo`）

```console
// uv toolを使ってシステム全体にインストール
$ uv tool install marimo

// uvを使ってプロジェクトに追加
$ uv add --group dev marimo

$ marimo --version
0.26.1

$ which -a marimo
/Users/shotakaha/.local/bin/marimo
```

システム全体で使うなら`uv tool install`、プロジェクトのノートブックで使うなら`uv add --group dev`を使い分けます。

## 編集したい（`marimo edit`）

```console
$ marimo edit notebook.py
$ marimo edit
```

`marimo edit`でノートブックを編集できます。
引数なしで実行するとMarimoのスタート画面が起動します。

## 新規作成したい（`marimo new`）

```console
$ marimo new
```

`marimo new`で空のノートブックを作成できます。
保存先はファイル名を指定して`marimo edit`で開くか、`Cmd + S`で任意のパスに保存します。

## 実行したい（`marimo run`）

```console
$ marimo run notebook.py
$ marimo run --sandbox notebook.py
```

`marimo run`でノートブックをアプリとして実行できます（読み取り専用）。
`--sandbox`を付けると、PEP 723のインラインメタデータに書かれた依存関係を`uv`で隔離した環境に入れて実行します。

## チュートリアルしたい（`marimo tutorial`）

```console
$ marimo tutorial intro
$ marimo tutorial dataflow
$ marimo tutorial ui
$ marimo tutorial --help
```

`marimo tutorial`でノートブックの使い方を体験できます。
ローカルサーバーが起動し、ブラウザーが自動で立ち上がります。

トピックは`intro | dataflow | ui | markdown | plots | sql | layout | fileformat | external-dependencies | markdown-format | for-jupyter-users`です。
この順番で確認するのが公式でオススメされています。

Jupyter Notebookを使ったことがある場合は`for-jupyter-users`から確認してもいいかもしれません。

## 移行したい（`marimo convert`）

```console
$ marimo convert notebook.ipynb --output marimo.py
$ marimo convert notebook.md --output marimo.py
$ marimo convert notebook.py --output marimo.py
```

`marimo convert`で既存のノートブックをMarimoノートブックに変換できます。

入力には次の形式を指定できます。

- ノートブック形式（`.ipynb`）：出力（outputs）は削除されます
- Markdown形式（`.md`）：`{python}`のコードフェンスだけが変換されます
- スクリプト形式（`.py`）：py:percent形式が対象です。すでにMarimoノートブックなら変換しません

`--output`で出力ファイル名を指定できます。
指定がない場合は標準出力（`stdout`）に結果が表示されます。

:::{note}

`convert`はJupyter Notebookから Marimo Notebookへの一方向の変換です。

:::

## 配布したい（`marimo export`）

```console
$ marimo export html marimo.py
$ marimo export html-wasm marimo.py
$ marimo export ipynb marimo.py
$ marimo export md marimo.py
$ marimo export script marimo.py
$ marimo export pdf marimo.py -o marimo.pdf
```

`marimo export`でMarimoノートブックを配布用の形式に書き出せます。
`ipynb`は実行結果を含むJupyter Notebookとして書き出します。
`convert`とは逆向きの変換です。

## チェックしたい（`marimo check`）

```console
$ marimo check .
$ marimo check marimo.py --fix
$ marimo check . --strict
```

`marimo check`でMarimoノートブックの構文と規則をチェックできます。
`--fix`で自動修正、`--strict`でwarningもerrorとして扱えます。
CIで使うと便利です。

## 比較したい（Jupyter Notebook）

解析のフェーズに合わせて、MarimoとJupyterを使い分けるのがよさそうです。

- 方向性を探っている段階：Jupyter Notebookで思いつくままに試行錯誤する。状態が実行順序に依存するので、この段階ではGit管理しなくてもよい
- 方向性が固まり、データを変えながら繰り返し処理する段階：Marimo Notebookに移行し、ソースコードとして管理しながら進める

## リファレンス

- [marimo](https://marimo.io/)
- [marimo ドキュメント](https://docs.marimo.io/)
