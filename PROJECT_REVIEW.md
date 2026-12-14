# KumaROOTプロジェクトレビュー

**レビュー日**: 2026年5月30日 → 2026年12月14日更新
**対象**: ドキュメント設計、サンプルコード配置、コード管理設計
**前回**: 2026年5月30日（Docker Example・Pythonサンプル統合の作業ログ。完了分は本稿から削除し、[AGENTS.md](./AGENTS.md)の *Sample Code Management* 節に反映済み）

---

## 1. 現状サマリー

| 指標 | 値（2026年12月14日時点） |
| --- | --- |
| Git管理ファイル数 | 約1,567 |
| ドキュメントページ（`.md`/`.rst`） | 約1,309 |
| カテゴリ（`docs/source/*/`） | 40 |
| ROOTリファレンスページ | 106 |
| 画像資産 | 58 |
| ビルド | Sphinx + MyST Parser |
| 公開先 | Read the Docs（正）、GitHub Pages（`static.yml`、ミラーとして併存） |

### 確立済みの強み

- **「逆引き形式」の一貫性**——「〇〇したい」ベースの構成が全カテゴリで徹底されている
- **日本語スタイル規約**——JTF準拠、[AGENTS.md](./AGENTS.md)に体系化
- **開発プロセスの成熟**——Conventional Commits + Commitizen、カレンダーベース版番号（YYYY.MM.PATCH）、pre-commit（Ruff・JSON・TOML・YAML検証）、`uv`による依存統一
- **リリース自動化**——`v*`タグのpushで`release.yml`がGitHub Releaseを作成する（本文はCHANGELOG.mdの該当バージョン節を切り出す）。週次の`update_changelog.yml`がCHANGELOGを追従更新する
- **コード例のSingle Source of Truth（Docker・Python完了）**——`docs/examples/`に実ファイルを集約し、`literalinclude`で参照する

### 完了済み（前回レビューからの成果）

- **Docker Example**: 13ドキュメントをテンプレート統一（平均215行→32行）、YAML16個を`docs/examples/docker/`に集約、旧`docker/examples/`サブディレクトリを削除
- **Pythonサンプル**: `docs/examples/python/`に21スクリプト（jupytext light形式）、`docs/notebooks/`に`.ipynb`を自動生成（`.gitignore`済み）
- **設定反映済み**: `jupytext.toml`は`docs/examples/python/`・`docs/notebooks/`・`mystmd/`の3フォーマット構成。`.gitignore`に`docs/examples/**/*.ipynb`と`docs/notebooks/**/*.ipynb`
- **旧ディレクトリの位置づけを明記**（2026年12月）: [AGENTS.md](./AGENTS.md)の *Directory Organization* 節で`scripts/`・`notebooks/`を「legacy、編集しない」と記載

---

## 2. 未解決の課題

### 🔴 2.1 `scripts/`・直下`notebooks/`が旧版のまま残存している

- `scripts/`は**2024年12月が最後の更新**。以降jupytext管理外（`jupytext.toml`にエントリなし）。
- `docs/examples/python/`と**ファイル名は21個すべて一致**し、中身も**実質同一**。13ファイルの差分は`jupytext_version`の1行（`1.16.4` → `1.19.3`）のみで、`scripts/`に生きた変更は残っていない。
- 直下`notebooks/`は旧jupytext出力先で、`.ipynb`のほか`myst.yml`・phyphox由来のCSV（`_static/`配下）・`python-histogram.ipynb`を含む。`docs/examples/python/`に対応しないファイルがあるため、削除前に参照の有無を確認する必要がある。
- 両ディレクトリは[AGENTS.md](./AGENTS.md)で「legacy、編集しない」と明記済み。ただし実体はまだ残っている。

**推奨**:

1. `notebooks/`内の`myst.yml`・phyphox CSV・`python-histogram.ipynb`を`grep`で参照確認し、生きた用途があれば退避先を決める
2. 確認後、`git rm -r scripts/ notebooks/`で削除する
3. 削除を1コミットにまとめる（`refactor(examples): drop legacy scripts/ and notebooks/ dirs`）

### 🟡 2.2 `python-jupytext.md`が旧ディレクトリ構成を例示している

[docs/source/python/python-jupytext.md](docs/source/python/python-jupytext.md)に旧構成の記述が残っている。

- 87行目: `jupytext --set-formats notebooks//ipynb,markdowns//md:myst notebooks/*.ipynb`
- 120–122行目の`jupytext.toml`サンプル:

```toml
"notebooks/" = "ipynb"
"markdowns/" = "md:myst"
"scripts/" = "py:light"
```

実リポジトリの構成（`docs/examples/python/`・`docs/notebooks/`・`mystmd/`）と食い違っている。読者がこの例を真似ると旧構成を再現してしまう。

**推奨**: リポジトリ実物の`jupytext.toml`に合わせて書き換える（`fix(python-jupytext): align jupytext.toml sample with repo layout`）。

### 🟡 2.3 `docs/examples/root/`が空のまま（フェーズ3未着手）

ディレクトリだけ存在し中身はゼロ。ROOTリファレンスは106ページあり、C++/Pythonコードはすべて`.md`に埋め込まれている。Docker・Pythonで確立したパターンをROOTに広げる作業が止まっている。

**推奨**（着手する場合の最小ステップ）:

1. `root-th1-fill.md`のC++/Python例を`docs/examples/root/th1-fill.cpp`・`.py`に切り出す
2. 同ページを`literalinclude`に置換し、ビルドを確認する（`task docs:build`）
3. 1ページで運用感を確かめてから横展開の可否を判断する
4. ROOT例は**実行にビルド環境が必要**なため、pre-commit・CIでの構文チェックは「コンパイルせずlintのみ」に留めるのが現実的

### 🟢 2.4 Read the DocsとGitHub Pagesの二重公開（対応済み）

`static.yml`がpushごとにGitHub Pagesへデプロイする一方、Read the Docsを正とする方針を取る。

- **対応**: [AGENTS.md](./AGENTS.md)の *Building and Deploying* 節で、Read the Docsを「canonical」、GitHub Pagesを「mirror（正ではない）」と明記した。
- 二重公開自体は意図的な冗長化として維持する。

---

## 3. コード例配置の設計（現行）

```
kumaroot/
├── docs/
│   ├── source/
│   │   ├── docker/docker-example-*.md   ← literalinclude で参照（統一テンプレート）
│   │   ├── root/root-*.md               ← 現状はコード埋め込み（フェーズ3で切り出し予定）
│   │   └── <40 categories>/
│   ├── examples/                        ← 実行可能コードの集約先（RTD 配下、literalinclude 対象）
│   │   ├── docker/   … 16 YAML          ✅ 完了
│   │   ├── python/   … 21 .py (jupytext) ✅ 完了
│   │   └── root/                        ⬜ 空（フェーズ3）
│   └── notebooks/   … .ipynb 自動生成（.gitignore）
├── mystmd/                              ← MyST Markdown、Node.js ツールチェーン用に独立継続
├── scripts/                            ⚠️ legacy（2024-12 以降放置の旧複製、2.1 で削除提案）
└── notebooks/                          ⚠️ legacy（旧 jupytext 出力先、2.1 で削除提案）
```

**配置ルール**（[AGENTS.md](./AGENTS.md)の *Sample Code Management* に準拠）:

| コード種別 | 方式 | 配置 |
| --- | --- | --- |
| Docker Compose | `literalinclude`参照 | `docs/examples/docker/*.yaml` |
| Pythonスニペット | jupytext `.py`（`--sync`で`.ipynb`生成） | `docs/examples/python/*.py` |
| C++/Python（ROOT） | 当面は埋め込み、順次`literalinclude`へ | `docs/examples/root/`（予定） |
| テキストのみの説明 | ドキュメント内に直接記述 | —— |

---

## 4. 次のステップ（優先順）

1. **`notebooks/`内の参照確認と`scripts/`・`notebooks/`の削除**——2.1。`scripts/`は実質同一の複製なので取り込みは不要。`notebooks/`のみ参照確認が必要。
2. **`python-jupytext.md`の修正**——2.2。87行目と120–122行目を実物に合わせる。読者が旧構成を再現しないよう即時対応。
3. **ROOTパターン適用のパイロット**——2.3。`root-th1-fill.md`1ページで試し、横展開の判断材料にする。
4. ~~公開先の「正」の明記~~——2.4。対応済み。

CIでの実行テスト・出力キャッシュ・ビルド時間最適化は、上記が片付いてから改めて検討する。

---

**参考**: レビュー方針はauto-memory（`memory/`配下）に保存。
