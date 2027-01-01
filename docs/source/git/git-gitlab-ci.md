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
    - if: '$CI_COMMIT_BRANCH != $CI_DEFAULT_BRANCH'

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
    - if: '$CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH'
```

このサンプルは、Pythonのプロジェクトで、テストとSphinxのドキュメント公開を行う構成です。
`test`ジョブは作業ブランチにコミットしたときだけ実行されます。
`pages`ジョブは、デフォルトブランチに反映されたときだけ、Sphinxで作ったドキュメントをGitLab Pagesに公開します。
テストのコマンドやドキュメントのビルドコマンドは、プロジェクトに合わせて変えてください。

GitLab CIの設定は、`.gitlab-ci.yml`というファイルに書きます。
詳しい書き方は、公式ドキュメントの[CI/CD YAML構文リファレンス](https://docs.gitlab.com/ci/yaml/)を参照してください。
日本語の版もありますが、英語版が正式な内容です（[日本語版](https://docs.gitlab.com/ja-jp/ci/yaml/)）。

## 実行順序を設定したい（`stages` / `stage`）

```yaml
stages:
  - build
  - test
  - deploy

test:
  stage: test
```

`stages`キーワードで、パイプラインの実行順を指定できます。
デフォルトは`.pre` → `build` → `test` → `deploy` → `.post`の順に処理されます。
`.pre`と`.post`は特別なステージなので、ユーザーは直接使わなくてOKです。

`stage`キーで、ジョブがどのステージに属するかを指定できます。
`stage`がないジョブは`test`ステージに入ります。

`stages`および`stage`の設定は省略可能で必須ではありません。
しかし、パイプラインの構造を明示的にするために設定することをオススメします。

## 環境変数を設定したい（`variables`）

```yaml
variables:
  BASE_URL: "$CI_PAGES_URL"
  PIP_CACHE_DIR: "$CI_PROJECT_DIR/.cache/pip"
```

[variables](https://docs.gitlab.com/ci/yaml/#variables)キーワードで、パイプラインで使う環境変数（CI/CD変数）を定義できます。
パイプライン全体で定義した場合は、すべてのジョブで使われます。
ジョブで同じ変数名を定義した場合は、ジョブの設定値が優先されます。

環境変数の名前は使用するツールの仕様に合わせてください。
`CI_PROJECT_DIR`はジョブを実行する作業ディレクトリのパスです。

`PIP_CACHE_DIR`は、pipがダウンロードしたパッケージを保存する場所です。
プロジェクトの中に置いておくと、次のキャッシュの節で扱うキャッシュの対象にできます。

```yaml
variables:
  UV_CACHE_DIR: "$CI_PROJECT_DIR/.cache/uv"
  UV_LINK_MODE: "copy"  
  PRE_COMMIT_HOME: "$CI_PROJECT_DIR/.cache/pre-commit"  
```

上は[uv](../python/python-uv.md)と[pre-commit](../python/python-pre-commit.md)で管理しているプロジェクトの設定サンプルです。

## 共通設定をまとめたい（`default`）

```yaml
default:
  image: python:3.13
  interruptible: true
  before_script:
    - python -m venv venv
    - source venv/bin/activate
    - pip install -U pip
```

[default](https://docs.gitlab.com/ci/yaml/#default)キーワードで、すべてのジョブに共通する設定を定義できます。
`default`の設定は、ジョブ側の設定とマージされません。
ジョブ側に同じキーが存在する場合、キーの内容はマージされず、ジョブ側の設定で置き換えられます。

使えるキーは限られていて、`after_script`、`artifacts`、`before_script`、`cache`、`hooks`、`id_tokens`、`image`、`interruptible`、`retry`、`services`、`tags`、`timeout`です。

上のサンプルは、Pythonを使ったプロジェクトで、僕がよく使っている設定です。
すべてのジョブで実行する内容を[before_script](https://docs.gitlab.com/ci/yaml/#before_script)に書いています。

:::{note}

パイプラインでPythonを使う場合は、まず仮想環境を作成することが推奨されています。
そのまま`pip`を使うと以下の警告が出力されます。

```console
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager.
It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv
```

:::

:::{note}

`before_script`や`image`、`cache`などを、トップレベル（`default`の外）に書くことは非推奨です。
`default`の中に書くか、ジョブの中に書いてください。

:::

## イメージを設定したい（`image`）

```yaml
default:
    image: python:3.13
```

`image`キーワードで、ジョブを実行するDockerイメージを指定できます。
`default`で、すべてのジョブに共通するイメージを設定できます。
また、ジョブごとに個別のイメージを設定できます。

```yaml
default:
  image: ghcr.io/astral-sh/uv:python3.14-trixie-slim
```

`uv`が同梱された公式イメージ（by Astral）もあります。
初期設定（`before_script`）が不要なので、`uv`を使うプロジェクトでは、こちらのイメージを使うと便利です。

## キャッシュを設定したい（`cache`）

```yaml
default:
  image: python:3.13
  cache:
    key: $CI_COMMIT_REF_SLUG
    paths:
      - .cache/pip
```

[cache](https://docs.gitlab.com/ci/yaml/#cache)キーワードで、ジョブ間で共有するファイルを定義できます。
`default`キーワードの中に置くと、すべてのジョブでキャッシュを共有できます。
デフォルトは「キャッシュなし」です。

`paths`フィールドで、キャッシュするパスを指定します。
`paths`がないと、何もキャッシュされません。
`key`フィールドで、キャッシュのIDを指定します。
上の例では、ブランチ名をもとにしたID（`CI_COMMIT_REF_SLUG`）を使っています。

```yaml
default:
  cache:
    key:
      files:
        - requirements.txt
        - uv.lock
        - .pre-commit-config.yaml
    paths:
      - .cache/pip
      - .cache/uv
      - .cache/pre-commit
```

`key.files`フィールドは、指定したファイルの内容に基づいてキャッシュキーを生成します。
依存関係の設定（Pythonなら`requirements.txt`や`uv.lock`など）を変更したときに、キャッシュを作り直すことができます。
`key:files`には、ファイルのパスを最大10個まで指定できます。


:::{note}

`cache`をトップレベル（`default`の外）に書くことは非推奨です。
`default`の中に書いてください。

:::

## 自動キャンセルしたい（`interruptible`）

```yaml
default:
  interruptible: true
```

`interruptible`キーワードで、同じブランチへの新しいプッシュがあったときに、古いジョブを止めるかどうかを指定できます。
パイプラインの使用量を節約するために、共通設定で`true`にすることをオススメします。

## パイプラインの作成条件を設定したい（`workflow`）

```yaml
# Avoide duplicate branch/MR pipelines.
# Runs only on strixt X.Y.Z tags.
workflow:
  rules:
    # Runs when commited to default branch
    - if: '$CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH'
    # Runs when a MR is created or updated
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
    # Runs when a designated tag is created
    - if: '$CI_COMMIT_TAG =~ /^v?\d+\.\d+\.\d+$/'
    # Runs when any tag is created
    # - if: $CI_COMMIT_TAG
```

`workflow`キーワードで、パイプラインの作成条件を定義できます。
`rules`の条件式は、後述するジョブの実行条件と同じ書き方です。

上記のサンプルでは、同じブランチに対して、複数のパイプラインが作成されないようにしています。


:::{note}

条件式（`if`）は`if: '$環境変数名 == "文字列"'`のように、条件式全体はシングルクォート、文字列や変数名はダブルクォートで囲むことをオススメします。
もし、変数として取得した値に空白やエスケープが必要な特殊文字が含まれていると、条件が正しく評価されないことがあります。


:::

## ジョブの実行条件を設定したい（`rules` / `if` / `when`）

```yaml
test:
  script:
    - テストを実行
  rules:
    - if: '$CI_COMMIT_BRANCH != $CI_DEFAULT_BRANCH'
```

`rules`キーワードで、ジョブの実行条件を定義できます。
条件式は`if`と`when`で書きます。
ルールは上から順番に評価され、どれにも一致しなければパイプラインは実行されません。

```yaml
rules:
  # Runs when commited to "main" branch
  - if: '$CI_COMMIT_BRANCH == "main"'
```

条件式は比較演算子（`==`、`!=`、`=~`など）を使って定義します。
上記の条件式は、コミットされたブランチ名（`CI_COMMIT_BRANCH`）が`main`と**一致する**場合にジョブを実行します。

```yaml
rules:
  # Runs when commited to default branch.
  # The "default branch" name differs by project.
  - if: '$CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH'
```

条件式は環境変数を使って定義できます。
プロジェクトによって、デフォルトブランチ名は異なります。
`main`や`master`などのブランチ名を直接指定するのではなく、`CI_DEFAULT_BRANCH`を使うと、プロジェクトに合わせて自動で判定できます。

```yaml
rules:
  - if: '$CI_COMMIT_TAG =~ /^v?\d+\.\d+\.\d+$/'
```

`=~`演算子で、正規表現を使った条件式を定義できます。


```yaml
rules:
  - if: '$CI_COMMIT_TAG =~ /^v?\d+\.\d+\.\d+$/'
    when: manual
```

`when`で、ジョブの実行タイミングを指定できます。
デフォルトは`on_success`で、前のジョブが成功したときに続けて実行されます。
`manual`を指定すると、GitLabのWeb UIで手動でジョブを実行できます。
人間の判断が必要なジョブに使うとよいです。

上のサンプルでは、コミットされたブランチ名（`CI_COMMIT_BRANCH`）がデフォルトブランチ名（`CI_DEFAULT_BRANCH`）と**一致しない**場合、つまり、作業ブランチにコミットしたときにテスト（`test`ジョブ）を実行するように設定しています。

`$CI_COMMIT_BRANCH`は、ブランチのパイプラインでだけ使える変数です。
マージリクエストのパイプラインでは空になります。
`$CI_COMMIT_REF_NAME`は、タグ名も入るため、ブランチ名だけを判定したい場合は`$CI_COMMIT_BRANCH`を使ってください。
マージリクエストでもテストを走らせたい場合は、`$CI_PIPELINE_SOURCE == 'merge_request_event'`を条件に加えます。

:::{note}

`only`と`except`は、公式で非推奨（deprecated）とされています。
将来のメジャーバージョンで削除される予定のため、`rules`への移行が推奨されています。
過去のブログ記事などを参考にしてパイプラインを作成した場合は、移行してください。

:::

## 成果物を保存したい（`artifacts`）

```yaml
build:
  script:
    - make dirhtml
  artifacts:
    paths:
      - _build/dirhtml/
    expire_in: "30 days"
```

[artifacts](https://docs.gitlab.com/ci/yaml/#artifacts)キーワードで、ジョブの成果物として保存するファイルを定義できます。
`paths`には、保存するファイルやディレクトリを指定します。
上の例では、Sphinxで生成した`_build/dirhtml/`を保存しています。

[expire_in](https://docs.gitlab.com/ci/yaml/#artifactsexpire_in)を使うと、成果物の保存期限を設定できます。
期限を指定しないときは、GitLabインスタンスの既定値が使われます。
GitLab.comの無料プランでは、プロジェクトごとに10GiBまで（リポジトリとLFSを含む）の上限があります。
成果物はこの上限には含まれませんが、不要になった成果物は期限を決めて自動で削除することをオススメします。

## GitLab Pagesに公開したい（`pages`）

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
  rules:
    - if: '$CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH'
```

GitLab Pagesに公開するには、`public`ディレクトリの中身を成果物として保存します。
上の例では、Sphinxで生成したドキュメントを`public`に移しています。
GitLab Pagesは`public`ディレクトリの内容を公開するため、そこに置きます。

ジョブ名に`pages`を使う書き方は、公式で非推奨とされています。
新しいGitLabでは、[pages](https://docs.gitlab.com/ci/yaml/#pages)キーワードを使う書き方が現在の方法です。
既存の設定がこの書き方なら、動作には問題ありません。

## 自動テストしたい（`test`）

```yaml
# Run the unit tests on every supported Python version
test:
  stage: test
  needs: []
  parallel:
    matrix:
      - UV_PYTHON: ["3.11", "3.12", "3.13", "3.14"]
  script:
    - uv sync --frozen --no-default-groups --group dev
    - uv run --frozen pytest --cov
  coverage: '/TOTAL.*? (100(?:\.0+)?\%|[1-9]?\d(?:\.\d+)?\%)$/'
  rules:
    - if: '$CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH'
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
    - if: '$CI_COMMIT_TAG =~ /^v?\d+\.\d+\.\d+$/'
```

マージしたり、タグをつけたりしたときに、自動でテストを走らせる設定です。
`parallel:matrix`を使って、複数のPythonバージョンでテストを並列実行できます。
`UV_PYTHON`は、uvが使うPythonのバージョンを指定する環境変数です。
`coverage`には、`pytest --cov`の出力からカバレッジの割合を取り出す正規表現を書きます。
`pytest --cov`を使うには、`dev`グループに`pytest-cov`を入れてください。

## 自動でパッケージ公開したい

```yaml
build-package:
  stage: build
  needs: []
  script:
    - uv build  
    - ls -la dist/
  artifacts:
    paths:
      - dist/
    expire_in: 1 week
  rules:
    - if: '$CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH'
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
    - if: '$CI_COMMIT_TAG =~ /^v?\d+\.\d+\.\d+$/'

# TestPyPI: automatic on X.Y.Z tags.
# Only after all test matrix jobs have passed.
# Trusted publishing using OIDC
publish-testpypi:
  stage: deploy
  needs:
    - job: build-package
      artifacts: true
    - job: test
      artifacts: false
  interruptible: false
  id_tokens:
    TESTPYPI_ID_TOKEN:
      aud: testpypi
  script:
    - ls -la dist/
    - >-
      uv publish --trusted-publishing always
      --publish-url https://test.pypi.org/legacy/
      --check-url https://test.pypi.org/simple/
      dist/*
  environment:
    name: testpypi
    url: https://test.pypi.org/project/<your-package-name>/
  rules:
    - if: '$CI_COMMIT_TAG =~ /^v?\d+\.\d+\.\d+$/'

# PyPI: manual publishing after successful TestPyPI publishing
publish-pypi:
  stage: deploy
  needs:
    - job: build-package
      artifacts: true
    - job: publish-testpypi
      artifacts: false
  interruptible: false
  id_tokens:
    PYPI_ID_TOKEN:
      aud: pypi
  script:
    - ls -la dist/
    - uv publish --trusted-publishing always dist/*
  environment:
    name: pypi
    url: https://pypi.org/project/<your-package-name>/
  rules:
    - if: '$CI_COMMIT_TAG =~ /^v?\d+\.\d+\.\d+$/'
      when: manual
```

## リファレンス

- [CI/CD YAML構文リファレンス（英語）](https://docs.gitlab.com/ci/yaml/)
- [CI/CD YAML構文リファレンス（日本語・AI翻訳）](https://docs.gitlab.com/ja-jp/ci/yaml/)
- [非推奨のキーワード](https://docs.gitlab.com/ci/yaml/deprecated_keywords/)
