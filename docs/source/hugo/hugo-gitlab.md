# GitLab CIしたい（`.gitlab-ci.yml`）

```yaml
# サブモジュール（テーマ）を取得する
variables:
  GIT_SUBMODULE_STRATEGY: recursive

default:
  image: ghcr.io/gohugoio/hugo:v0.171.0
  # 同じブランチへの新しいプッシュで、古いジョブを止められるようにする
  interruptible: true

test:
  stage: test
  script:
    - hugo --gc --minify
  rules:
    - if: $CI_PIPELINE_SOURCE == 'merge_request_event'
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH

pages:
  stage: deploy
  script:
    - hugo --gc --minify
  artifacts:
    paths:
      - public
    expire_in: 30 days
  # 公開中のジョブは、新しいプッシュで止めないようにする
  interruptible: false
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
```

Hugoで作ったサイトをGitLab Pagesに公開するGitLab CI設定です。
テーマをGitのサブモジュールとして取り込んでいる前提で、デフォルトブランチへの反映では公開し、マージリクエストではビルドが通るかだけを確認します。

`GIT_SUBMODULE_STRATEGY: recursive`で、ジョブの開始時にGitサブモジュールを取得できます。

Hugoのイメージは`ghcr.io/gohugoio/hugo:<version>`を使っています。
Hugoは開発が活発で機能の追加や廃止がよくあります。
CIではバージョンを固定して使うことをオススメします。

`test`ジョブはマージリクエストとデフォルトブランチでビルドが通るかを確認します。
`pages`ジョブはGitLab Pagesにページを公開するジョブで、デフォルトブランチに変更があった場合のみ実行します。
`interruptible`は、同じブランチへ新しいプッシュがあったときに古いジョブを止めてよいかを指定します。
公開する`pages`ジョブは止めないように`interruptible: false`にしています。
`expire_in: 30 days`は、成果物（`public`）を30日後に削除する設定です。

## `uv` + `hugo`したい

```yaml
variables:
  GIT_SUBMODULE_STRATEGY: recursive
  # uvのキャッシュをプロジェクト内に置き、GitLabのcacheで共有する
  UV_CACHE_DIR: $CI_PROJECT_DIR/.cache/uv
  # ハードリンクではなくコピーにして、キャッシュの警告を避ける
  UV_LINK_MODE: copy

default:
  # uvとPython 3.13が入っている公式イメージ
  image: ghcr.io/astral-sh/uv:python3.13-bookworm-slim
  interruptible: true
  cache:
    key:
      files:
        - uv.lock
    paths:
      - .cache/uv/

test:
  stage: test
  script:
    - uv run --frozen hugo --gc --minify
  rules:
    - if: $CI_PIPELINE_SOURCE == 'merge_request_event'
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH

pages:
  stage: deploy
  script:
    - uv run --frozen hugo --gc --minify
  artifacts:
    paths:
      - public
    expire_in: 30 days
  interruptible: false
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
```

`uv`で管理しているプロジェクトで`Hugo`を使う場合のGitLab CI設定です。
個人の有志がPyPIに公開している`hugo`パッケージを使います。
パッケージの依存関係は`pyproject.toml`で定義します。

`uv run --frozen hugo`は`uv.lock`に書かれたHugoのバージョンで実行されるため、Hugoのバージョンを固定できます。
依存関係が変わると`uv.lock`が変わり、キャッシュのキーも変わるので、古いキャッシュが使われることはありません。

`UV_CACHE_DIR`は、`uv`がパッケージをダウンロードするパスです。
ジョブの終わりにGitLabに保存され、次のジョブの始まりに復元されます。
キャッシュのキーに`uv.lock`を指定しておくと、依存関係が変わったときに新しいキャッシュが作り直されます。
`test`ジョブと`pages`ジョブは同じキーを使うため、同じキャッシュを共有します。

`UV_LINK_MODE: copy`は、キャッシュからパッケージを取り出すときにハードリンクではなくコピーを使う設定です。
ハードリンクは、キャッシュとプロジェクトが別のファイルシステムにあると使えません。
uvが警告を出すことがあるため、それを避けるための設定です。

`pages`ジョブは最新の実行で上書きされないように`interruptible: false`にしています。
ビルド結果は`public`に出力されて、そのまま公開されます。
