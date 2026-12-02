# GitLab CIしたい（`.gitlab-ci.yml`）

```yaml
# サブモジュール（テーマ）を取得する
variables:
  GIT_SUBMODULE_STRATEGY: recursive

default:
  image: ghcr.io/gohugoio/hugo:v0.171.0

test:
  stage: test
  script:
    - hugo --gc --minify
  rules:
    - if: $CI_COMMIT_REF_NAME != $CI_DEFAULT_BRANCH

pages:
  stage: deploy
  script:
    - hugo --gc --minify
  artifacts:
    paths:
      - public
  rules:
    - if: $CI_COMMIT_REF_NAME == $CI_DEFAULT_BRANCH
```

このサンプルは、Hugoで作ったサイトをGitLab Pagesに公開する場合の最小構成です。
テーマをGitのサブモジュールとして取り込んでいる前提で、デフォルトブランチへの反映では公開し、それ以外のブランチではビルドが通るかだけを確認します。

`GIT_SUBMODULE_STRATEGY: recursive`で、ジョブの開始時にGitサブモジュールを取得できます。

Hugoのイメージは`ghcr.io/gohugoio/hugo:<version>`を使っています。
Hugoは開発が活発で機能の追加や廃止がよくあります。
CIではバージョンを固定して使うことをオススメします。

`test`ジョブはデフォルトブランチ以外でビルドが通るかを確認します。`pages`ジョブはGitLab Pagesにページを公開するジョブです。
デフォルトブランチに変更があった場合のみ実行しています。
