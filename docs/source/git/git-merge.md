# ブランチをマージしたい（`git merge`）

```console
$ git merge 取り込むブランチ名
```

`git merge`で指定したブランチの変更を、現在のブランチに取り込みます。
マージ先のブランチは事前に[](./git-switch.md)で切り替えておきます。

## 変更を取り込みたい

```console
$ git switch main
$ git merge feature
```

`main`に`feature`の変更を取り込む例です。
`main`が`feature`より進んでいない場合は、ポインタを進めるだけの早送りマージ（fast-forward）になります。
両方のブランチに新しいコミットがある場合は、マージコミットが作成されます。

## 必ずマージコミットを作りたい（`--no-ff`）

```console
$ git merge --no-ff feature
```

`--no-ff`を付けると、早送りできる場合でもマージコミットを作成します。
マージの履歴をブランチ単位で残したいときに使います。

## 変更をまとめて1コミットにしたい（`--squash`）

```console
$ git merge --squash feature
$ git commit -m "feature の変更を取り込み"
```

`--squash`を付けると、取り込む変更をステージングするだけでコミットは作成されません。
コミットを自分で作成するため、メッセージを自由に書けます。

## コンフリクトを解消したい

```console
$ git merge feature
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```

同じ箇所を両方のブランチで変更すると、コンフリクトが発生してマージが止まります。
該当ファイルの`<<<<<<<`から`>>>>>>>`までの範囲を編集して正しい内容にし、解消したらステージングしてコミットします。

```console
$ git add README.md
$ git commit
```

## マージを取り消したい（`--abort`）

```console
$ git merge --abort
```

コンフリクトの解消を途中でやめて、マージ前の状態に戻します。
コンフリクトを解消してコミットした後は`--abort`は使えません。

:::{seealso}

- [](./git-switch.md)
- [](./git-checkout.md)

:::
