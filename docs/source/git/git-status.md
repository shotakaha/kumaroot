# 確認したい（`git status`）

```console
$ git status
```

`git status`でリポジトリの状態を確認できます。
もっとも頻繁に使うコマンドのひとつです。

出力は大きく4つの部分に分かれています。
1行目で作業中のブランチ名がわかり、その下に、ステージされているファイルの一覧（`Changes to be committed:`）が続きます。
次に、ステージされていないファイルの一覧（`Changes not staged for commit:`）があり、
最後に、Gitに管理されていないファイルの一覧（`Untracked files:`）が表示されます。

各セクションには、そのファイルに対して使える操作コマンドも案内されるので、
マニュアルを読まなくても、だいたいの操作ができます。

```console
// 変更があるときの出力例（案内文は現在のGitの表示に合わせて記載）
$ git status
On branch main
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        modified:   docs/source/git/git-status.md

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   docs/source/git/git-branch.md

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        .vscode/
```

変更がないときは、`nothing to commit, working tree clean`と表示されます。

```console
// 変更がないときの出力例
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

ブランチがリモートより先に進んでいるときは、`ahead`で何個先か、`behind`で何個遅れているかが表示されます。
リモートに送る前に、このメッセージでコミットの数を確認できます。

## 短く確認したい（`git status -sb`）

```console
$ git status -sb
## main...origin/main [ahead 3]
?? .vscode/
```

`-s`（`--short`）オプションを付けると、ファイルごとに1行の短い表示になります。
`-b`（`--branch`）オプションを加えると、1行目にブランチとリモートとの差が表示されます。

短い表示では、行頭の2文字でファイルの状態を表します。
1文字目はステージの状態、2文字目はワークツリーの状態です。
`M `はステージされた変更、` M`はステージされていない変更、`A `はステージされた新規ファイル、`??`はGitに管理されていないファイルを表します。

:::{seealso}

- [](./git-add.md)
- [](./git-restore.md)
- [](./git-diff.md)
- [](./git-commit.md)
- [](./git-ignore.md)

:::
