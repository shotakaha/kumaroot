# GitLab CIしたい（`.gitlab-ci.yml`）

```yaml
stages:
  - build
  - test
  - deploy

variables:
  # Store the uv cache in the project directory.
  # GitLab saves only paths inside the project.
  UV_CACHE_DIR: $CI_PROJECT_DIR/.cache/uv

default:
  # Run jobs in a uv image. The template uses Python 3.14.
  # Jobs use the Python in .python-version. Keep the two versions the same.
  image: ghcr.io/astral-sh/uv:python3.14-trixie-slim
  # A newer pipeline can cancel a running job.
  # Set `interruptible: false` for a job that must finish.
  interruptible: true
  # Key the cache on uv.lock.
  # A job that does not need the cache sets `cache: []`.
  cache:
    key:
      files:
        - uv.lock
    paths:
      - .cache/uv/

# Start a pipeline only for merge requests, the default branch, and version tags (X.Y.Z, no prefix).
# A push to a branch without a merge request does not start a pipeline.
workflow:
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
    - if: $CI_COMMIT_TAG =~ /^\d+\.\d+\.\d+$/

# Documentation jobs

# Build the documentation site with Zensical. Keep the output in public/.
# Run for merge requests and the default branch, so a broken build fails before merge.
build-docs:
  stage: build
  script:
    - uv run --frozen --no-default-groups --group docs zensical build
    - mv site public
  artifacts:
    paths:
      - public
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH

# Publish the public/ directory from build-docs to GitLab Pages. Run on the default branch only.
# To turn off Pages, replace the rules with `- when: never`.
deploy-docs:
  stage: deploy
  needs:
    - build-docs
  # Do not let a newer pipeline cancel a deployment in progress.
  interruptible: false
  # Do not use the uv cache. The job only publishes the artifact.
  cache: []
  script:
    - echo "Publishing public/ to GitLab Pages"
  pages: true
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH

# Package jobs

# Build the sdist and wheel that the publish jobs upload. Run for merge requests and version tags.
# Delete this job and the publish jobs in a repository that does not publish to PyPI.
build-packages:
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
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_TAG =~ /^\d+\.\d+\.\d+$/

# Run the tests. The matrix lists the Python versions to test; the template uses only 3.14.
# Set the versions and the test command for each project. Keep them within requires-python.
# UV_PYTHON overrides .python-version for each matrix job.
# The coverage value is read from the TOTAL row of the pytest-cov report,
# so the project must run pytest with --cov (pytest-cov in its dev group).
# Delete this job in a repository without tests.
test-python:
  stage: test
  needs: []
  parallel:
    matrix:
      - PYTHON: ["3.14"]
  variables:
    UV_PYTHON: $PYTHON
  script:
    - uv sync --frozen --no-default-groups --group dev
    - uv run --frozen pytest
  coverage: '/TOTAL.*\s+(\d+%)/'
  # Run on merge requests, which must pass before merge, and on version tags, which publish.
  # Skip the default branch, because the merged code already passed in its merge request.
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_TAG =~ /^\d+\.\d+\.\d+$/

# Publish to TestPyPI on version tags. Authenticate with Trusted Publishing (OIDC). No API token is stored.
# The TestPyPI trusted publisher must match this project's namespace, project name,
# workflow file (.gitlab-ci.yml), and environment (testpypi).
# Change the project name in the environment URL below for each project.
deploy-testpypi:
  stage: deploy
  needs:
    - build-packages
    # Optional, so that the job still runs when test-python is deleted.
    - job: test-python
      optional: true
  interruptible: false
  # Do not use the uv cache. The job uploads only the downloaded artifacts.
  cache: []
  # uv reads the ID token from the variable named after the index: TESTPYPI_ID_TOKEN.
  id_tokens:
    TESTPYPI_ID_TOKEN:
      aud: testpypi
  script:
    - ls -la dist/
    # --check-url skips files that are already uploaded. You can rerun the job safely.
    - >
      uv publish --trusted-publishing always
      --publish-url https://test.pypi.org/legacy/
      --check-url https://test.pypi.org/simple/
      dist/*
  environment:
    name: testpypi
    url: https://test.pypi.org/project/PROJECT_NAME/
  rules:
    - if: $CI_COMMIT_TAG =~ /^\d+\.\d+\.\d+$/

# Publish to PyPI manually on version tags, after deploy-testpypi succeeds.
# Authenticate with Trusted Publishing (OIDC). No API token is stored.
# The PyPI trusted publisher must match this project's namespace, project name,
# workflow file (.gitlab-ci.yml), and environment (pypi).
# Publishing cannot be undone. Run this job by hand only after TestPyPI succeeds.
deploy-pypi:
  stage: deploy
  needs:
    - build-packages
    # Optional, so that the job still runs when deploy-testpypi is deleted.
    - job: deploy-testpypi
      optional: true
  interruptible: false
  cache: []
  id_tokens:
    PYPI_ID_TOKEN:
      aud: pypi
  script:
    - ls -la dist/
    - uv publish --trusted-publishing always dist/*
  environment:
    name: pypi
    url: https://pypi.org/project/PROJECT_NAME/
  rules:
    - if: $CI_COMMIT_TAG =~ /^\d+\.\d+\.\d+$/
      when: manual
```

GitLab CIの設定は、`.gitlab-ci.yml`で設定します。
上記サンプルは、`uv`を使ったPythonプロジェクトで使っている設定例です。
テストのコマンドやドキュメントのビルドコマンドは、プロジェクトに合わせて変えてください。
詳しい構文は、公式ドキュメントの[CI/CD YAML構文リファレンス](https://docs.gitlab.com/ci/yaml/)
もしくは[日本語版](https://docs.gitlab.com/ja-jp/ci/yaml/)を参照してください。

## 実行順序を設定したい（`stages` / `stage`）

```yaml
stages:
  - build
  - test
  - deploy

build-packages:
  stage: build  

test-python:
  stage: test  

deploy-testpypi:
  stage: deploy  

deploy-pypi:
  stage: deploy
```

`stages`キーワードで、パイプラインの実行順を指定できます。
デフォルトは`.pre` → `build` → `test` → `deploy` → `.post`の順に処理されます。
`.pre`と`.post`は特別なステージなので、ユーザーは直接使わなくてOKです。

`stage`キーで、ジョブごとにステージを指定できます。
1つのステージに複数のジョブを割り当てることができます。
`stage`がないジョブは`test`ステージに入ります。

`stages`および`stage`の設定は省略可能で必須ではありません。
しかし、パイプラインの構造を明示的にするために設定することをオススメします。

## 環境変数を設定したい（`variables`）

```yaml
variables:
  UV_CACHE_DIR: "$CI_PROJECT_DIR/.cache/uv"  
```

[variables](https://docs.gitlab.com/ci/yaml/#variables)キーワードで、パイプラインで使う環境変数（CI/CD変数）を定義できます。
環境変数の名前は使用するツールの仕様に合わせてください。
`CI_PROJECT_DIR`のようにGitLab CIが提供する環境変数もあります。

パイプライン全体で定義した場合は、すべてのジョブで使われます。
ジョブで同じ変数名を定義した場合は、ジョブの設定値が優先されます。

## 共通設定をまとめたい（`default`）

```yaml
default:
  image: ghcr.io/astral-sh/uv:python3.14-trixie-slim
  interruptible: true
  cache:
    key:
      files:
        - uv.lock
    paths:
      - .cache/uv/  
```

[default](https://docs.gitlab.com/ci/yaml/#default)キーワードで、すべてのジョブに共通する設定を定義できます。
`default`の設定は、ジョブ側の設定とマージされません。
ジョブ側に同じキーが存在する場合、キーの内容はマージされず、ジョブ側の設定で置き換えられます。

使えるキーは限られていて、`after_script`、`artifacts`、`before_script`、`cache`、`hooks`、`id_tokens`、`image`、`interruptible`、`retry`、`services`、`tags`、`timeout`です。

```yaml
default:
  image: python:3.14
  interruptible: true
  before_script:
    - python -m venv venv
    - source venv/bin/activate
    - pip install -U pip
```

パイプラインでPythonを使う場合は、まず仮想環境を作成することが推奨されています。
そのまま`pip`を使うと、以下のように`root`ユーザーで実行している警告が表示されます。
上のサンプルのように`before_script`で仮想環境を作成して、依存関係をインストールするのが一般的です。

```console
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager.
It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv
```

:::{note}

`before_script`や`image`、`cache`などを、トップレベル（`default`の外）に書くことは非推奨です。
`default`の中に書くか、ジョブの中に書くようにしてください。

:::

## イメージを設定したい（`image`）

```yaml
default:
  image: ghcr.io/astral-sh/uv:python3.14-trixie-slim
```

`image`キーワードで、ジョブを実行するDockerイメージを指定できます。
`default`で、すべてのジョブに共通するイメージを設定できます。

`uv`が同梱された公式イメージ（by Astral）もあります。
初期設定（`before_script`）が不要なので、`uv`を使うプロジェクトでは、こちらのイメージを使うと便利です。


```yaml
test-python313:
  stage: test  
  image: python:3.13
```

また、ジョブごとに個別のイメージを設定できます。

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

## GitLab Pagesに公開したい（`pages: true`）

```yaml
build-docs:
  stage: build
  script:
    - uv run --frozen --no-default-groups --group docs zensical build
    - mv site public
  artifacts:
    paths:
      - public
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH  

deploy-docs:
  stage: deploy
  needs:
    - build-docs
  # Do not let a newer pipeline cancel a deployment in progress.
  interruptible: false
  # Do not use the uv cache. The job only publishes the artifact.
  cache: []
  script:
    - echo "Publishing public/ to GitLab Pages"
  pages: true
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH  
```

GitLab Pagesに静的サイトを公開する設定です。
上記のサンプルでは、サイトをビルドする`build-docs`ジョブとサイト公開する`deploy-docs`ジョブの2段階に分けています。
`build-docs`ジョブでビルドした成果物は`artifacts`に保存されます。
`deploy-docs`ジョブで`pages: true`を設定し、`artifacts`に保存された成果物を公開しています。

:::{note}

以前はジョブ名に`pages`を指定しましたが、現在では公式で非推奨になっています。

:::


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
