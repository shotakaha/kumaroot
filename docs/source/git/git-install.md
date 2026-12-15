```{eval-rst}
.. index::
    pair: Git; install
```

# インストールしたい（`git`）

```console
$ brew install git

$ which git
/opt/homebrew/bin/git

$ git --version
git version 2.49.0
```

Homebrewを使って最新版をインストールしておきます（以下の出力はバージョンの例です）。

```console
$ brew install git-lfs

$ which git-lfs
/opt/homebrew/bin/git-lfs

$ git lfs --version
git-lfs/3.6.1 (GitHub; darwin arm64; go 1.23.4)
```

また、大きなサイズのファイルをバージョン管理することがあるかもしれないので、Git LFSも使えるようにしておきます。
Git LFSの詳しい使い方は[](./git-lfs.md)を参照してください。

```console
$ git lfs install
Updated git hooks.
Git LFS initialized.
```

:::{note}

```console
$ /usr/bin/git --version
git version 2.39.5 (Apple Git-154)
```

macOSにはデフォルトで `/usr/bin/git` がインストールされています。
まずは、そちらを使ってみてもよいかもしれません。

:::
