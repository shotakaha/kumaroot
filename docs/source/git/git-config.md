# 設定したい（`git config`）

```console
$ git config -h
```

`.gitconfig`に設定を記述できます。
`--global`を付けるとユーザー全体（`$HOME/.gitconfig`）の設定になり、付けなければリポジトリ単位（`.git/config`）の設定になります。
ファイルを直接編集してもよいですが、基本的なアイテムは`git config`コマンドが便利です。

基本設定に関しては[サルでも分かるGit入門 - Git設定](https://backlog.com/ja/git-tutorial/reference/config/)を読むことをオススメします。
書いてあることが分からない場合はヘルプを見て確認するとよいです。

## 設定を確認したい（`--list`）

```console
$ git config -l
```

`-l / --list`オプションで現在の設定を確認できます。

## ユーザー設定したい（`--global`）

```console
$ git config --global user.name "Your Name"
$ git config --global user.email "you@example.com"
$ git config --global user.useConfigOnly true
$ git config --global init.defaultBranch main
$ git config --global push.autoSetupRemote true
$ git config --global merge.conflictStyle zdiff3
$ git config --global rerere.enabled true
$ git config --global fetch.prune true
$ git config --global core.quotepath false
```

`--global`オプションでユーザー設定できます。
ユーザー名（`user.name`）とメールアドレス（`user.email`）は、あらかじめ設定しておきましょう。
`user.useConfigOnly`を`true`にすると、ユーザー名とメールアドレスが未設定のままコミットすることを防げます。
その他の項目は、以下の「おすすめの設定」と各節で説明しています。
設定は`$HOME/.gitconfig`に保存されます。
このファイルに直接書き込んでもOKです。

## エディターを設定したい（`core.editor`）

```console
// Emacsに設定
$ git config --global core.editor emacsclient

// VS Codeに設定
$ git config --global core.editor "code --wait"

// Helixに設定
$ git config --global core.editor hx
```

`core.editor`でコミットメッセージを編集するエディターを変更できます。
（使っているOSによるかもしれませんが）デフォルトでは`vim`が起動します。

Emacsのヘビーユーザーだったときは`emacsclient`を使っていました。
いまはVS Codeを使っているため`code --wait`に設定しています。
[tig](../command/command-tig.md)を使う場合は`hx`（Helix）もいいかなと思います。

:::{note}

ターミナル内でEmacsを起動するだけなら`emacs -nw`でもできます。
しかし、**真のEmacsユーザー**であれば、基本的にEmacsは起動したままのはずです。
`emacsclient`は起動済みのEmacsに接続できるため、起動時の待ち時間を感じることなく
コミット作業が可能です。

:::

## エイリアスを設定したい（`alias`）

```console
$ git config --global alias.br branch
$ git config --global alias.ci commit
$ git config --global alias.co switch
$ git config --global alias.st status
```

`alias`でGitサブコマンドのエイリアス（＝ショートカットキー）を設定できます。
上記のサンプルは、よく使われている基本コマンドのエイリアスです。

```unixconfig
[alias]
    co = switch
    ci = commit
    st = status
    br = branch
    graph = log --graph --oneline
    hist = log --pretty=format:\"%h %ad | %s%d [%an]\" --graph --date=short
    type = cat-file -t
    dump = cat-file -p
    lg = log --graph --pretty=format:'%Cred%h%Creset -%C(yellow)%d%Creset %s %Cgreen(%cr) %C(bold blue)<%an>%Creset' --abbrev-commit --date=relative
    lga = log --graph --pretty=format:'%Cred%h%Creset -%C(yellow)%d%Creset %s %Cgreen(%cr) %C(bold blue)<%an>%Creset' --abbrev-commit --date=relative --all
```

エイリアスをまとめて設定する場合は、`git config` を使うより、
`$HOME/.gitconfig`を直接編集するほうが簡単です。

上記のサンプルは、僕が実際に設定しているエイリアスです。
`git graph`はコミットログを一覧で確認できて便利です。

:::{hint}

Git 2.23（2019年8月）に、`git checkout`コマンドが、
`git switch`と`git restore`の2つのコマンドに分離されました。
ここでは`co`を`switch`に割り当てています。

:::

:::{note}

後述する
`Magit` （EmacsのGitクライアント）および
`EdaMagit`（MagitのVS Code移植版）を使い始めてから、
コマンド操作することは減りました。

:::

## マージ設定したい

```console
// mergeを使用
$ git config --global pull.rebase false

// rebaseを使用
$ git config --global pull.rebase true

// fast-forwardを使用
$ git config --global pull.ff only
```

`pull`で、リモートからプルしたときのマージ方法を設定できます。
基本は`pull.rebase false`でよいと思います。

:::{note}

Git 2.27.0（2020年6月）以降、
マージ方法が設定されていないと警告が表示されるようになりました。

:::

## おすすめの設定を理解したい

上の「ユーザー設定したい」の節で設定している項目の意味です。
（　）内は導入されたGitのバージョンです。

- `init.defaultBranch`: `git init`で作成するブランチ名を`main`にします（Git 2.28以降）。
- `push.autoSetupRemote`: 新しいブランチの初回`push`で`-u`を省略できます（Git 2.37以降）。
- `merge.conflictStyle zdiff3`: コンフリクトマーカーに元の行も表示されるため、解消しやすくなります（Git 2.35以降）。
- `rerere.enabled`: 解消したコンフリクトの解決方法を記録し、同じ箇所で再利用します。
- `fetch.prune`: リモートで削除されたブランチの追跡情報を自動で削除します。
- `core.quotepath false`: 日本語のファイル名を`"\343\202..."`のようなエスケープ表示せず、そのまま表示します。

HTTPSで`push`する場合は、macOSのキーチェーンに認証情報を保存できます。

```console
$ git config --global credential.helper osxkeychain
```
