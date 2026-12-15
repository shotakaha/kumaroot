# コミット履歴を確認したい（`git log`）

```console
$ git log
```

`git log`で、現在のブランチのコミット履歴を新しい順に表示します。
コミットID（ハッシュ）、作成者、日時、コミットメッセージを確認できます。

履歴が画面に収まらないときはページャー（`less`など）で表示されるため、終了したいときは`q`キーを押します（`Space`や`j`/`k`キーでスクロールできます）。

## 短く・件数を絞って確認したい（`git log --oneline -n`）

```console
// 最新の5件を1行ずつ表示
$ git log --oneline -n 5
8576b5fb (HEAD -> main) fix(git/git-restore.md): restoreの概要と注意点・主要オプション例・seealsoを追記した
bceca1df fix(git/git-commit.md): 記法と文体を整理し、主要なオプション例・注意点・seealsoを追記した
fbf17c80 fix(git/git-add.md): ステージの説明を修正し、主要なオプション例とseealsoを追記した
ba722445 (origin/main, origin/HEAD) docs(git): 使われなくなったgit-status.pngを削除し、READMEの例を更新した
54399905 fix(git/git-status.md): 出力例を散文で説明し、短い表示とseealsoを追記した
```

`--oneline`オプションを付けると、各コミットを短縮ハッシュとメッセージ1行目だけのコンパクトな形式で表示できます。
`-n 件数`（または`-5`のような短縮表記）と組み合わせると、直近の履歴だけを素早く確認できます。

## ブランチの流れをグラフで確認したい（`git log --graph`）

```console
// 現在のブランチをグラフ表示
$ git log --oneline --graph
*   4c6bba57 Merge pull request #193 from shotakaha/refactor/marimo-notebooks
|\
| * c25b75fb fix(python-marimo): link to marimo sample apps and drop jupytext page
| * 4c66d677 docs(AGENTS): describe marimo workflow for sample code
...

// すべてのブランチをグラフ表示
$ git log --oneline --graph --all
```

`--graph`オプションで、ブランチの分岐やマージの流れをアスキーアートの線で視覚的に表示できます。
`--oneline`や`--all`（全ブランチ表示）と組み合わせて使うのがオススメです。

## コミットごとの変更量を確認したい（`git log --stat`）

```console
$ git log --stat --oneline -n 1
54399905 fix(git/git-status.md): 出力例を散文で説明し、短い表示とseealsoを追記した
 docs/source/git/git-status.md | 71 +++++++++++++++++++++++++++++++++++++------
 1 file changed, 61 insertions(+), 10 deletions(-)
```

`--stat`オプションで、コミットごとに変更したファイル名と増減した行数を確認できます。

## コミットごとの差分を確認したい（`git log -p`）

```console
$ git log -p -n 3
```

`-p`（`--patch`）オプションで、コミットごとの具体的な変更内容（diff）を確認できます。
出力が長くなりやすいため、`-n`で件数を絞って使うと読みやすくなります。

## 特定のファイルやディレクトリの履歴を確認したい

```console
// 指定したファイルの変更履歴だけを表示
$ git log --oneline -- docs/source/git/git-log.md

// ファイル名変更（リネーム）前も含めて履歴を追跡
$ git log --oneline --follow -- ファイル名
```

引数にファイルやディレクトリのパスを指定すると、そのパスに関係するコミットだけを絞り込めます。
ブランチ名と区別するため、`--`の後ろにパスを書くのが確実です。
リネームされたファイルの過去の履歴も追いかけたい場合は、`--follow`オプションを付けます。

## 期間（日付）を絞って確認したい（`--after` / `--before`）

```console
// 指定した日付より前のログ
$ git log --before="2024-09-17"

// 指定した日付より後のログ
$ git log --after="2024-09-15"

// 指定した期間のログ
$ git log --after="2024-09-15 00:00" --before="2024-09-17 23:59"

// 相対的な期間指定（1週間前から現在まで）
$ git log --after="1 week ago"
```

`--after`（`--since`）と`--before`（`--until`）で、コミット日時の範囲を指定できます。
時刻を省略すると実行時の現在時刻が補われるため、日付範囲を厳密に指定したい場合は`"2024-09-15 00:00"`のように時刻まで書くと確実です。

## メッセージや変更内容から検索したい（`--grep` / `-S`）

```console
// コミットメッセージに「typo」を含むコミットを検索
$ git log --oneline --grep="typo"

// 指定した文字列の追加・削除が行われたコミットを検索
$ git log --oneline -S "関数名"
```

`--grep`オプションはコミットメッセージからキーワードを検索します。
`-S`オプションは、ファイル内の指定した文字列が増減したコミット（いつそのコードが追加・削除されたか）を探したいときに便利です。

## 別ブランチとの差分コミットだけ確認したい

```console
// mainから分岐したあとの現在のブランチのコミットだけを表示
$ git log --oneline main..HEAD
```

`A..B`の形式で範囲を指定すると、「`A`には含まれず`B`に含まれるコミット」だけを確認できます。
作業ブランチでどんなコミットを積んだか、プルリクエストを出す前に見直すときに便利です。

:::{seealso}

- [](./git-status.md)
- [](./git-diff.md)
- [](./git-commit.md)
- [](./git-revert.md)
- [](./git-branch.md)
- [](./git-config.md)

:::
