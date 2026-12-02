# GitLab CIしたい（``.gitlab-ci.yml``）

```yaml
# Set this if you intend to use Git submodules
variables:
  GIT_SUBMODULE_STRATEGY: recursive
  HUGO_ENV: production

default:
  image: registry.gitlab.com/pages/hugo/hugo_extended:latest
  before_script:
    - git submodule update --init --recursive

test:
  script:
    - hugo
  rules:
    - if: $CI_COMMIT_REF_NAME != $CI_DEFAULT_BRANCH

pages:
  script:
    - hugo
  artifacts:
    paths:
      - public
  rules:
    - if: $CI_COMMIT_REF_NAME == $CI_DEFAULT_BRANCH
```

## npmしたい

[Docsy](https://www.docsy.dev/)テーマのサイトで使っているCIです。

```yaml
variables:
  GIT_SUBMODULE_STRATEGY: recursive

default:
  image: node:18-buster-slim
  before_script:
    # - apt-get update && apt-get install -y git --no-install-recommends
    - git submodule update --init --recursive
    - npm install
  cache:
    paths:
      - node_modules/
      - public/

test:
  script:
    - node --version
    - npm --version
    - npm run build
  rules:
    - if: $CI_COMMIT_REF_NAME != $CI_DEFAULT_BRANCH

pages:
  script:
    - npm run build
  artifacts:
    paths:
      - public
  rules:
    - if: $CI_COMMIT_REF_NAME == $CI_DEFAULT_BRANCH
```

ベースイメージはNodeにします。
``image``・``before_script``・``cache``はトップレベルに書くと非推奨なので、``default:``の下に書きます（詳しくは[GitLab CIしたい](../git/git-gitlab-ci.md)を参照）。

``npm run コマンド名``はすべて``package.json``で設定してあります。

```json
"scripts": {
    "prepare": "cd themes/docsy && npm install",
    "test": "echo \"Error: no test specified\" && exit 1",
    "develop": "hugo server",
    "build": "hugo",
}
```
