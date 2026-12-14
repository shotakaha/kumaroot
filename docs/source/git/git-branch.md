# ブランチしたい（`git branch`）

```console
$ git branch
  fix-git-branch
* main

$ git branch -a
  fix-git-branch
* main
  remotes/origin/HEAD -> origin/main
  remotes/origin/fix-git-branch
  remotes/origin/main
```

`git branch`で、ローカルのブランチを操作できます。
引数なしで実行すると、ローカルブランチの一覧を表示します。
`*`がついているのが、現在の作業ブランチです。
`-a`オプションで、リモート（`remotes/origin/`）も含めたすべてのブランチを確認できます。

## エイリアスしたい（`git br`）

```console
$ git config --global alias.br branch
```

`git branch`はよく使うGitコマンドのひとつなので、
エイリアスを作成しておくとよいです。

[Git本](https://git-scm.com/book/ja/v2/Git-%E3%81%AE%E5%9F%BA%E6%9C%AC-Git-%E3%82%A8%E3%82%A4%E3%83%AA%E3%82%A2%E3%82%B9)にあるように、一般的に`br`がエイリアスとして使われます。

## ブランチを作成したい

```console
$ git branch ブランチ名
```

現在のブランチから、新しくブランチを作成できます。
作成しても、現在のブランチは変わりません。
作成と同時に切り替える場合は、[switch](./git-switch.md)の`-c`オプションを使います。
ベースにするブランチ名が正しいか、必ず確認しましょう。
すでに存在する名前のブランチ名を指定すると、メッセージが表示されて失敗します。

## ブランチを削除したい（`git branch -d`）

```console
$ git branch -d ブランチ名
$ git branch -D ブランチ名  # 強制削除
```

`-d`オプションでブランチを削除できます。
現在のブランチ（HEAD）にマージされていない場合は、メッセージが表示されて失敗します。
`-D`オプションで強制削除できます。

## マージされたか確認したい

```console
// マージ済みのブランチを表示
$ git branch --merged

// マージされてないブランチを表示
$ git branch --no-merged
```

`--merged`と`--no-merged`は、現在のブランチ（HEAD）を基準にマージ済みかどうかを表示します。
`git branch --merged main`のように基準のブランチを指定することもできます。
ローカルブランチの数を整理したい場合に使います。

## ブランチ名を変更したい（`git branch -m`）

```console
// 現在のブランチの名前を変更
$ git branch -m 新しい名前

// 指定したブランチの名前を変更
$ git branch -m 旧ブランチ名 新しい名前

// 同じ名前のブランチがあっても強制的に変更
$ git branch -M 新しい名前
```

`-m`オプションでブランチ名を変更できます。
同じ名前のブランチがすでにある場合は失敗します。
その場合は`-M`で強制的に変更します。
リモートのブランチ名は変わりません。

```console
// ローカルのmasterをmainに変更
$ git branch -m master main

// リモートにmainを送り、追跡を設定
$ git push -u origin main

// リモートのmasterを削除
$ git push origin --delete master
```

`master`を`main`に変える例です。
Git（GitHub/GitLab）では開発の中心となるブランチを`master`と名付けることが多かったです。
しかし、より中立的な用語で表現するという取り組み（inclusive language）の一環で、2020年以降のブランチ名は`main`が推奨されています。

:::{note}

GitHubは、2020年6月に新規リポジトリのデフォルトブランチを`master`から`main`に変更すると発表しました。
2020年10月1日以降に作成したリポジトリは、デフォルトブランチが`main`になっています。

Gitも2.28から`init.defaultBranch`の設定で、新規リポジトリのデフォルトブランチ名を指定できるようになりました。

:::

## リモートのブランチだけ確認したい（`git branch -r`）

```console
$ git branch -r
  origin/HEAD -> origin/main
  origin/fix-git-branch
  origin/main
```

`-r`オプションで、リモートのブランチだけを一覧できます。

## 最新のコミットも確認したい（`git branch -v`）

```console
$ git branch -v
* main 4c6bba57 Merge pull request #193 from shotakaha/refactor/marimo-notebooks
```

`-v`オプションで、各ブランチの最新コミットのハッシュとメッセージを表示できます。
`-vv`オプションでは、さらにリモートの追跡先（upstream）も表示されます。

## 現在のブランチ名だけ確認したい（`git branch --show-current`）

```console
$ git branch --show-current
main
```

`--show-current`オプションで、現在のブランチ名だけを表示できます。
スクリプトで現在のブランチ名を取得したい場合に便利です。

## よく使うブランチ名

| semver | ブランチ名 | 用途 | 例 |
|---|---|---|---|
| `MAJOR` | `release` | リリース準備 | |
| `MINOR` | `feature` | 新機能の追加 | `feature-add-config` |
| `PATCH` | `fix` | バグ修正 | `fix-daq` |
| `PATCH` | `perf` | パフォーマンス改善 | `perf-daq` |
| - | `chore` | その他 | `chore-typo` |
| - | `docs` | ドキュメントの更新 | `docs-setup-packages` |
| - | `test` | ユニットテスト | `test-run_daq` |
| - | `style` | フォーマット | `style-format-ruff` |
| - | `ci` | CI/CDの修正 | `ci-gitlab-sphinx` |
| - | `build` | ビルド周りの修正 | `build-update-packages` |

ブランチ名にはprefixをつけることで、変更の意図を明確にできます。
上記は[semver](./git-semver.md)と合わせて使うことが多いブランチ名のサンプルです。
