import marimo

__generated_with = "0.26.1"
app = marimo.App()


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # GitLab APIの確認
    """)


@app.cell
def _():
    import os
    import requests
    import time

    return os, requests


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    テスト用のリポジトリを作成した

    - https://gitlab.com/jacst/api-test
    """)


@app.cell
def _(mo, os):
    PROJECT_ID = "62069387"
    ENDPOINT = "https://gitlab.com/api/v4"
    TOKEN = os.environ.get("GITLAB_TOKEN")
    mo.stop(TOKEN is None, mo.md("`GITLAB_TOKEN`を環境変数に設定すると実行できます。"))
    # scope: api
    # expires: 2024-10-27
    return ENDPOINT, PROJECT_ID, TOKEN


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    プロジェクト情報を取得

    - `GET`
    - `https://gitlab.com/api/v4/projects/{プロジェクトID}`
    """)


@app.cell
def _(ENDPOINT, PROJECT_ID):
    _url = f"{ENDPOINT}projects/{PROJECT_ID}/"
    _url


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # ブランチAPI

    - https://gitlab-docs.creationline.com/ee/api/branches.html
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## ブランチを確認する

    - エンドポイント

    ```console
    GET
    /projects/:id/repository/branches/:branch
    ```

    - リクエストの例

    ```console
    $ curl
    --header "PRIVATE-TOKEN: <your_access_token>"
    "https://gitlab.com/api/v4/projects/:id/repository/branches/:branch"
    ```

    - 引数
      - `:id` = `project_id`
      - `:branch` = `branch_name`
    - レスポンス（ステータスコードを確認）
      - ブランチがある: 200
      - ブランチがない: 404 `{'message': '404 Branch Not Found'}`
    """)


@app.cell
def _(ENDPOINT, PROJECT_ID, TOKEN, requests):
    # 必要な引数
    _project_id = PROJECT_ID
    _branch_name = "main"
    _branch_name = "test_branch"
    _url = f"{ENDPOINT}/projects/{_project_id}/repository/branches/{_branch_name}"
    # エンドポイント
    _headers = {"PRIVATE-TOKEN": TOKEN}
    try:
        # ヘッダー
        response = requests.get(_url, headers=_headers, timeout=20)
        response.raise_for_status()
    except Exception as e:
        print(e)
    print(response.ok)
    print(response.status_code)
    response.json()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## ブランチを作成する

    - エンドポイント

    ```console
    POST
    /projects/:id/repository/branches
    ```

    - リクエストの例

    ```console
    $ curl
    --request POST
    --header "PRIVATE-TOKEN: <your_access_token>"
    "https://gitlab.com/api/v4/projects/:id/repository/branches?branch=newbranch&ref=main"
    ```

    引数

    - `:id` = `project_id`
    - `:branch` = `new_branch`
    - `:ref` = `base_branch`

    レスポンス

    - 成功: 201
    - 失敗: 400 `{'message': 'Branch already exists'}`
    """)


@app.cell
def _(ENDPOINT, PROJECT_ID, TOKEN, requests):
    _project_id = PROJECT_ID
    new_branch = "test_branch8"
    base_branch = "main"
    _url = f"{ENDPOINT}/projects/{_project_id}/repository/branches"
    _headers = {"PRIVATE-TOKEN": TOKEN}
    _data = {"branch": new_branch, "ref": base_branch}
    try:
        response_1 = requests.post(_url, headers=_headers, data=_data, timeout=10)
        response_1.raise_for_status()
    except Exception as e:
        print(e)
    print(response_1.ok)
    print(response_1.status_code)
    response_1.json()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## ブランチを削除する

    エンドポイント

    ```
    DELETE /projects/:id/repository/branches/:branch
    ```

    リクエストの例

    ```console
    $ curl
    --request DELETE
    --header "PRIVATE-TOKEN: <your_access_token>"
    "https://gitlab.example.com/api/v4/projects/:id/repository/branches/:branch"
    ```

    引数

    - `:id` = `project_id`
    - `:branch` = `branch_name`

    レスポンス

    - 削除した: 204
    - 失敗した: 404 `{'message': '404 Branch Not Found'}`
    """)


@app.cell
def _(ENDPOINT, PROJECT_ID, TOKEN, requests):
    _project_id = PROJECT_ID
    _branch_name = "test_branch5"
    _url = f"{ENDPOINT}/projects/{_project_id}/repository/branches/{_branch_name}"
    _headers = {"PRIVATE-TOKEN": TOKEN}
    response_2 = requests.delete(_url, headers=_headers)
    response_2.raise_for_status
    print(response_2.ok)
    print(response_2.status_code)
    response_2.text


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # コミットAPI

    https://gitlab-docs.creationline.com/ee/api/commits.html
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## コミットを確認する

    エンドポイント

    ```
    GET /projects/:id/repository/commits
    ```

    リクエストの例

    ```console
    $ curl
    --header "PRIVATE-TOKEN: <your_access_token>"
    "https://gitlab.com/api/v4/projects/:id/repository/commits"
    ```

    引数

    - `:id` = `project_id`
    - `ref_name` = ブランチ名、タグ名、リビジョンの範囲
    - `since` =
    - `until` =
    - `path` = ファイルパス
    - `author` = コミット作成者
    """)


@app.cell
def _(ENDPOINT, PROJECT_ID, TOKEN, requests):
    _project_id = PROJECT_ID
    _url = f"{ENDPOINT}/projects/{_project_id}/repository/commits"
    _headers = {"PRIVATE-TOKEN": TOKEN}
    _data = {"since": "2024-09-28"}
    response_3 = requests.get(_url, headers=_headers, data=_data, timeout=10)
    response_3.raise_for_status()
    print(response_3.url)
    print(response_3.ok)
    print(response_3.status_code)
    response_3.text


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## コミットを作成する

    エンドポイント

    ```
    POST /projects/:id/repository/commits
    ```

    リクエストの例

    ```console
    $ curl
    --request POST
    --header "PRIVATE-TOKEN: <your_access_token>"
    --header "Content-Type: application/json"
    --data "$PAYLOAD"
    "https://gitlab.example.com/api/v4/projects/1/repository/commits"
    ```

    レスポンス

    - 成功 201
    - 失敗 400
      - ペイロードが間違っている場合
        - `'{"error":"actions is invalid"}'`
      - 既存のファイルに対して`action: create`した場合
        - `'{"message":"A file with this name already exists"}'`
      - 存在しないファイルに対して`action: update`した場合
        - `'{"message":"A file with this name doesn\'t exist"}'`

    メモ

    - `file_path`に作成／更新するファイルパスを指定する
      - 拡張子も指定する
      - 深い階層のパスを指定しても、作成してくれる
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### コミットでできること

    - `id`: プロジェクトID
    - `branch`: コミットするブランチ名（既存のブランチが対象）
    - `commit_message`: コミットメッセージ
    - `start_branch`: 新しいブランチにコミットする場合
    - `author_email`: コミット作成者のメールアドレス
    - `author_name`: コミット作成者の名前
    - `stats`: `true`。コミットの統計情報
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### アクションでできること

    - `action`:
      - `create` : ファイルを作成（必須: `file_path` / `content`）
      - `update` : ファイルを更新（必須: `file_path` / `content`）
      - `move` : ファイルを移動（必須: `file_path` / `previous_path`）
      - `delete` : ファイルを削除
      - `chmod` : 権限を変更
    - `file_path`: 対象ファイルのパス
    - `previous_path`: 移動する前のファイルのパス。`move`で考慮。
    - `content`: ファイルの内容
    - `encoding`: `content`のエンコーディング（`text` or `base64`）
    - `last_commit_id`: 最後コミットID。`update` / `move` / `delete` で考慮
    - `execute_filemode`: `true` or `false`。`chmode`で考慮
    """)


@app.cell
def _(ENDPOINT, PROJECT_ID, TOKEN, requests):
    _project_id = PROJECT_ID
    _branch_name = "test_branch"
    _url = f"{ENDPOINT}/projects/{_project_id}/repository/commits"
    header = {"PRIVATE-TOKEN": TOKEN, "Content-Type": "application/json"}
    _actions = [
        {
            "action": "create",
            "file_path": "test_branch.md",
            "content": "subdirectory content",
            "author_name": "gitlab-api",
        }
    ]
    payload = {
        "branch": _branch_name,
        "commit_message": "commit to test_branch",
        "actions": _actions,
    }
    response_4 = requests.post(_url, headers=header, json=payload)
    response_4.raise_for_status()
    print(response_4.ok)
    print(response_4.status_code)
    response_4.json()
    return (response_4,)


@app.cell
def _(response_4):
    response_4.text


@app.cell
def _(PROJECT_ID, TOKEN, create_commit):
    _branch_name = "test_branch2"
    _actions = {
        "action": "create",
        "file_path": "test_file.md",
        "content": "GitLab APIで作成したファイル",
    }
    create_commit(
        project_id=PROJECT_ID,
        branch_name=_branch_name,
        commit_message="test commit",
        actions=_actions,
        private_token=TOKEN,
    )


if __name__ == "__main__":
    app.run()
