# GitLabしたい（`glab`）

```console
// ログイン
$ glab auth login --hostname gitlab.com --web

// イシューの確認
$ glab issue list
$ glab issue view issue番号

// ブランチを作成
$ git switch -c ブランチ名

// MRドラフトを作成
$ glab mr create --draft --fill
$ glab mr view --web
```

`glab`でGitLabリポジトリを操作できます。
プロジェクトの`.git/config`から自動でリポジトリを判別して、操作対象にしてくれます。

:::{seealso}

- [`git`](./command-git.md)
- [`ghq`](./command-ghq.md)

:::

## インストールしたい（`glab`）

```console
$ brew install glab
$ glab --version
glab 1.139.0 (98e158fce)
```

`glab`はHomebrewでインストールできます。

## ログインしたい（`glab auth`）

```console
// ログイン（ウェブ認証）
$ glab auth login --hostname gitlab.com --web

// ログアウト
$ glab auth logout

// 確認
$ glab auth status
```

`glab`をはじめて使う場合は、認証が必要です。
認証には、次の3つの方法があります。

| 方法 | フラグ | 向いている場面 |
|---|---|---|
| ウェブ認証（Web） | `--web` | 手元のPCで使う。**おすすめ** |
| トークン認証（Token） | `--token` / `--stdin` | CIやスクリプトなど、非対話で使う |
| デバイス認証（Device） | `--device` | ブラウザがない環境（SSH先など）で使う |

基本はウェブ認証（`--web`）を推奨します。
トークンを手で作る必要がなく、`glab`がトークンを自動で更新してくれます。
認証情報はOSのキーチェーンに保存されます。

:::{tip}

`glab auth status`で`Token found in configuration file (plaintext)`と表示された場合は、
`glab auth login --hostname gitlab.com --web`をもう一度実行すると、キーチェーンに移行されます。

:::

:::{note}

トークン認証にはGitLab上でPAT（Personal Access Token）を作成する必要があります。
トークンはページ上に1度しか表示されません。
もし、コピーに失敗した場合は、そのトークンを削除して、新しいトークンを作成してください。

トークンは「目的ごと」に個別に作成することが推奨されています。
何に使われているトークンか後から思い出しやすくするため、
トークン名は`用途-機器名-作成日`のような規則で命名するとよいです。

:::

### ウェブ認証したい

```console
$ glab auth login --hostname gitlab.com --web
- Signing into gitlab.com
? What domains ...(省略)...? # [gitlab.com,gitlab.com:443,registry.gitlab.com]
  // そのまま空欄でEnter
? Choose default protocol: # [SSH | HTTPS | HTTP]
  // SSHを選択

✓ Configured Git protocol.
✓ Configured API protocol.
✓ Logged in as <username>
✓ Configuration saved to /Users/<username>/.config/glab-cli
```

ウェブ認証を設定したときのログです。
`--hostname gitlab.com`で、GitLabホストを`gitlab.com`に指定して、`--web`でウェブ認証を選びました。
`--web`を付けると認証方法のプロンプトはスキップされます。

ブラウザが起動したので、画面にしたがって承認しました。
ドメイン選択では、そのままEnterを押しました。
デフォルト値（`[gitlab.com,gitlab.com:443,registry.gitlab.com]`）が設定されました。
Gitプロトコルは`SSH`を選択しました。
設定した内容が`~/.config/glab-cli/config.yml`に保存されました。

:::{note}

Gitプロトコルは`SSH`もしくは`HTTPS`から選択します。
`HTTP`は選択してはいけません。

また、`SSH`を選択する場合、あらかじめGitLabにSSH鍵を登録しておく必要があります。
ちょっと使いたい場合は`HTTPS`でも構いません。

:::

### トークン認証したい

```console
$ glab auth login --hostname gitlab.com
- Signing into gitlab.com
? How would you like to sign in? # [Token | Web]
  // Tokenを選択
? What domains does this host use for the container registry and image dependency proxy? # [gitlab.com,gitlab.com:443,registry.gitlab.com]
  // そのまま空欄でEnter
? Paste your authentication token: ************************** // GitLabで生成したPATをペースト
? Choose default Git protocol: # [SSH | HTTPS | HTTP]
  // SSHを選択

✓ Configured Git protocol.
✓ Configured API protocol.
✓ Logged in as <username>
✓ Configuration saved to /Users/<username>/.config/glab-cli/config.yml
```

CIやスクリプトなど、ブラウザで承認できない場面で使います。

:::{note}

トークンには`api`と`write_repository`権限を付与する必要があります。
設定プロンプトで表示される`Tip`のURLをコピペしてアクセスすると、2つの権限にチェックの入った状態のページが表示されます。

```console
Tip: generate a personal access token at https://gitlab.com/-/user_settings/personal_access_tokens?scopes=api,write_repository.
The minimum required scopes are 'api' and 'write_repository'.
```

:::

トークンは、ログインプロンプトの前にGitLab上で作成しておくとスムーズです。

### デバイス認証したい

```console
$ glab auth login --hostname gitlab.com --device
```

SSH先のサーバーなど、ブラウザがない環境で使います。
GitLab 17.9以降が必要です。


`glab`がワンタイムコードとURLを表示します。
別の端末のブラウザでURLを開き、コードを入力して承認します。

## イシューしたい（`glab issue`）

```console
// イシューを確認
$ glab issue list                                 # オープンなイシュー覧
$ glab issue list --all                           # すべてのイシュー一覧（open/closed）
$ glab issue list --search "SEARCH_WORD"          # キーワード検索
$ glab issue list --label "bug,enhancement"       # ラベル検索

// イシューを表示
$ glab issue view <issue_id>                      # イシューの詳細
$ glab issue view <issue_id> --web                # ブラウザで開く
$ glab issue note <issue_id> --message "comment"  # コメントを追加
$ glab issue note <issue_id>                      # エディタを開く

// イシューを作成
$ glab issue create                               # イシューを作成（interactive）
$ glab issue create --title "title" --description "desc"

// イシューを更新
$ glab issue update <id> --title "new title"
$ glab issue update <id> --description "new desc"
$ glab issue update <id> --assignee @username
$ glab issue update <id> --label "bug,high"

// イシューの状態管理
$ glab issue close <id>
$ glab issue reopen <id>
$ glab issue delete <id>
$ glab issue subscribe <id>
$ glab issue unsubscribe <id>
```

`glab issue`でイシューを操作できます。
さらにサブコマンドを持ち、
`list`でイシューの一覧を取得し、
`view 番号`でイシューの詳細を確認できます。
`create`で新しいイシューを作成できます。
`update`でタイトルや説明、担当者、ラベルを変更できます。

:::{tip}

`view`と`create`は`--web`オプションでブラウザが開きます。
ターミナルより、ブラウザのほうが確認しやすいと思います。

:::

## マージリクエストしたい（`glab mr`）

```console
// MRを確認
$ glab mr list
$ glab mr list --all

// MRの詳細
$ glab mr view <mr_id>
$ glab mr view <mr_id> --web
$ glab mr note -m "comment" <mr_id>

// MRを作成
$ glab mr create
$ glab mr create --title "feat: add feature" --description "Close #123"
$ glab mr create --draft
$ glab mr create --target-branch develop

// MRの状態管理
$ glab mr approve <mr_id>
$ glab mr merge <mr_id>
$ glab mr close <mr_id>
$ glab mr reopen <mr_id>
$ glab mr revoke <mr_id>
$ glab mr delete <mr_id>
$ glab mr subscribe <mr_id>
$ glab mr unsubscribe <mr_id>
```

`glab mr`でマージリクエスト（MR）を操作できます。
さらにサブコマンドを持ち、
`list`でMRの一覧を取得し、
`view 番号`でMRの詳細を確認できます。
`create`で新しいMRを作成できます。

```console
// 作業ブランチに移動
$ git switch ブランチ名
$ glab mr create --draft --fill
```

`git switch`で作業ブランチに移動し、`glab mr create`で新しいMRを作成できます。
`--draft`オプションでMRドラフトを作成できます。
`--fill`オプションでコミットメッセージからタイトルと本文を自動入力してくれます。

```console
$ git add ファイル名
$ git commit
$ git fetch origin
$ git merge origin/main  # or git rebase origin/main
$ git push               # or git push -u origin ブランチ名
```

ローカルにあるリポジトリの操作は、いつも通り`git`を使います。

## パイプラインしたい（`glab ci`）

```console
$ glab ci status
$ glab ci status --live
$ glab ci list
$ glab ci view --web
$ glab ci trace <job_name>
$ glab ci retry <job_name>
```

`glab ci`でパイプラインを操作できます。
`status`で最新のパイプラインの状態を確認し、`--live`を付けると完了まで更新され続けます。
ジョブのログは`trace`で、失敗したジョブは`retry`で再実行できます。

## 開発からマージまでしたい（ワークフロー）

```console
// 新issueを起票（「なぜやるのか」→「なにをやるのか」を明確にする）
$ glab issue create \
  --title "Add feature" \
  --description - \
  --label "Type::Feature" \
  --label "Priority::High"

// 既存のissueを確認
$ glab issue list --assignee @me
$ glab issue view <id>

// worktreeを作成
$ git fetch origin
$ git worktree add -b <branch-name> worktrees/<branch-name> origin/main
$ cd worktrees/<branch-name>

// コーディング
// Make changes
(worktrees/branch-name)$ git add --all
(worktrees/branch-name)$ git commit -m "feat: summary (refs #<id>)"
(worktrees/branch-name)$ git push -u origin <branch-name>

// パイプラインの確認
(worktrees/branch-name)$ glab ci status
(worktrees/branch-name)$ glab ci list

// マージリクエスト（下書き）を作成
// パイプラインが成功したら、MRの下書きを作成
(worktrees/branch-name)$ glab mr create \
  --source-branch <branch-name> \
  --target-branch main \
  --title "feat: title" \
  --fill \
  --draft \
  --assignee @me \
  --remove-source-branch
(worktrees/branch-name)$ glab mr view --web

// レビュー対応
// Fix feedbacks
(worktrees/branch-name)$ git add -A
(worktrees/branch-name)$ git commit -m "fix: address review comments (refs #id)"
(worktrees/branch-name)$ git push

// マージリクエストを更新
$ glab mr update <id> \
  --description - \
  --ready
$ glab mr view <id>

// マージ
$ glab mr merge <id> --remove-source-branch

// 片付け（worktreeの中にいると削除できないので、メインのリポジトリに戻る）
$ cd ../..
$ git switch main
$ git pull
$ git worktree remove worktrees/<branch-name>
$ git fetch --prune
$ git worktree prune
$ git branch -d <branch-name>
```

`--description -`は、エディタを開いてMRやイシューの本文を書けます。
`"...\n..."`のように書くと、改行ではなく`\n`の文字がそのまま入るため、エディタで書くか`--description-file`でファイルから読み込むのがおすすめです。
