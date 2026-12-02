# GitLab CIしたい（`.gitlab-ci.yml`）

```yaml
stages:
  - test
  - deploy

variables:
  PIP_CACHE_DIR: "$CI_PROJECT_DIR/.cache/pip"

default:
  image: python:3.13
  cache:
    key: $CI_COMMIT_REF_SLUG
    paths:
      - .cache/pip
  before_script:
    - python -m venv venv
    - source venv/bin/activate
    - pip install -U pip

test:
  stage: test
  script:
    - pip install -r requirements.txt
    - pytest
  rules:
    - if: $CI_COMMIT_BRANCH != $CI_DEFAULT_BRANCH

pages:
  stage: deploy
  script:
    - make dirhtml
    - mv _build/dirhtml/ public/
  artifacts:
    paths:
      - public
    expire_in: "30 days"
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
```

このサンプルは、Pythonのプロジェクトで、テストとSphinxのドキュメント公開を行う構成です。
`test`ジョブは作業ブランチにコミットしたときだけ実行されます。
`pages`ジョブは、デフォルトブランチに反映されたときだけ、Sphinxで作ったドキュメントをGitLab Pagesに公開します。
テストのコマンドやドキュメントのビルドコマンドは、プロジェクトに合わせて変えてください。

GitLab CIの設定は、`.gitlab-ci.yml`というファイルに書きます。
詳しい書き方は、公式ドキュメントの[CI/CD YAML構文リファレンス](https://docs.gitlab.com/ci/yaml/)を参照してください。
日本語の版もありますが、英語版が正式な内容です（[日本語版](https://docs.gitlab.com/ja-jp/ci/yaml/)）。

## キーワードをしりたい

GitLab CI/CDには、パイプライン全体に対して設定するキーワードと、
ジョブに対して設定するキーワードがあります。
キーワードの一覧は、[CI/CD YAML構文リファレンス](https://docs.gitlab.com/ci/yaml/)にまとめられています。

## デフォルト設定したい（``default``）

```yaml
default:
  image: python:3.13
  before_script:
    - python -m venv venv
    - source venv/bin/activate
    - pip install -U pip
```

[default](https://docs.gitlab.com/ci/yaml/#default)キーワードで、すべてのジョブに共通する設定を定義できます。
使えるキーは限られていて、`after_script`、`artifacts`、`before_script`、`cache`、`hooks`、`id_tokens`、`image`、`interruptible`、`retry`、`services`、`tags`、`timeout`です。
`default`の設定は、ジョブの設定とマージされません。
ジョブの中に同じキーがあれば、そのジョブではジョブ側の設定が使われます。

上のサンプルは、Pythonを使ったプロジェクトで、僕がよく使っている設定です。
すべてのジョブで実行する内容を[before_script](https://docs.gitlab.com/ci/yaml/#before_script)に書いています。

:::{note}

パイプラインでPythonを使う場合は、まず仮想環境を作成することが推奨されています。
そのまま``pip``を使うと以下の警告が出力されます。

```console
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager.
It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv
```

:::

:::{note}

``before_script``や``image``、``cache``などを、トップレベル（``default``の外）に書くことは非推奨です。
``default``の中に書くか、ジョブの中に書いてください。

:::

## 環境変数したい（``variables``）

```yaml
variables:
  BASE_URL: "$CI_PAGES_URL"
  PIP_CACHE_DIR: "$CI_PROJECT_DIR/.cache/pip"
```

[variables](https://docs.gitlab.com/ci/yaml/#variables)キーワードで、パイプラインで使う環境変数（CI/CD変数）を定義できます。
このキーワードは、パイプライン全体に対しても、ジョブに対しても利用できます。
パイプライン全体で定義した場合は、すべてのジョブで使われます。
ジョブで同じ変数名を定義した場合は、ジョブの設定値が優先されます。

``PIP_CACHE_DIR``は、pipがダウンロードしたパッケージを保存する場所です。
プロジェクトの中に置いておくと、次のセクションのキャッシュの対象にできます。

## キャッシュしたい（``cache``）

```yaml
default:
  image: python:3.13
  cache:
    key: $CI_COMMIT_REF_SLUG
    paths:
      - .cache/pip
```

[cache](https://docs.gitlab.com/ci/yaml/#cache)キーワードで、ジョブ間で共有するファイルを定義できます。
`paths`フィールドで、キャッシュするパスを指定します。
`paths`がないと、何もキャッシュされません。
`key`フィールドで、キャッシュのIDを指定します。
上の例では、ブランチ名をもとにしたIDを使っています。

依存関係のファイル（例：Pythonなら``requirements.txt``や``uv.lock``）が変わったときに、キャッシュを作り直したい場合は、``key:files``を使います。
``key:files``には、ファイルのパスを最大10個まで指定できます。

```yaml
default:
  cache:
    key:
      files:
        - requirements.txt
    paths:
      - .cache/pip
```

:::{note}

``cache``をトップレベル（``default``の外）に書くことは非推奨です。
``default``の中に書いてください。

:::

## 実行条件したい（``rules``）

```yaml
test:
  script:
    - テストを実行
  rules:
    - if: $CI_COMMIT_BRANCH != $CI_DEFAULT_BRANCH
```

[rules](https://docs.gitlab.com/ci/yaml/#rules)キーワードで、ジョブを実行する条件を定義できます。
ルールは上から順に評価され、どれにも一致しなければジョブは実行されません。
上のサンプルでは、**コミットされたブランチ名がデフォルトブランチ名と一致しない**場合にテストが走るように設定しています。
つまり、作業ブランチにコミットしたときに、テストが走るようになっています。

``$CI_COMMIT_BRANCH``は、ブランチのパイプラインでだけ使える変数です。
マージリクエストのパイプラインでは空になります。
``$CI_COMMIT_REF_NAME``は、タグ名も入るため、ブランチ名だけを判定したい場合は``$CI_COMMIT_BRANCH``を使ってください。
マージリクエストでもテストを走らせたい場合は、``$CI_PIPELINE_SOURCE == 'merge_request_event'``を条件に加えます。

:::{note}

``only``と``except``は、公式で非推奨（deprecated）とされています。
将来のメジャーバージョンで削除される予定のため、``rules``への移行が推奨されています。
過去のブログ記事などを参考にしてパイプラインを作成した場合は、移行してください。

:::

## ファイルを保存したい（``artifacts``）

```yaml
pages:
  stage: deploy
  script:
    - make dirhtml
    - mv _build/dirhtml/ public/
  artifacts:
    paths:
      - public
    expire_in: "30 days"
```

[artifacts](https://docs.gitlab.com/ci/yaml/#artifacts)キーワードで、ジョブの成果物として保存するファイルを定義できます。
上のサンプルはGitLab PagesにSphinxで生成したドキュメントを公開するための設定です。
``make dirhtml``の出力先は``_build/dirhtml/``です。

ジョブ名に``pages``を使うのは非推奨です。
GitLab Pagesに公開する場合は、[pages](https://docs.gitlab.com/ci/yaml/#pages)キーワードを使う書き方が現在の方法です。

[expire_in](https://docs.gitlab.com/ci/yaml/#artifactsexpire_in)を使うと、成果物の保存期限を設定できます。
期限を指定しないときは、GitLabインスタンスの既定値が使われます。
GitLab.comの無料プランでは、プロジェクトごとに10GiBまで（リポジトリとLFSを含む）の上限があります。
成果物はこの上限には含まれませんが、不要になった成果物は期限を決めて自動で削除することをオススメします。
