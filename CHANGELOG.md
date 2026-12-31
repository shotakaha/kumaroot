# CHANGELOG.md

## v2027.1.1 (2027-01-01)

### Fix

- **git/git-gitlab-ci.md**: 自動テストの節を追記した
- **command/command-mise.md**: update read-only command outputs to current versions
- **preface/env**: update command outputs to current versions
- **command/command-glab.md**: PATの注意書きをトークン認証の節に整理した
- **command/command-glab.md**: ログインの推奨方法を--webに変更し、Token・Device認証を整理した
- **latex-bib**: clarify .bib formats and fix field and heading details
- **latex-bibliography**: clarify thebibliography numbering and build steps
- **latex-bibtex**: restructure to match biblatex page
- **latex-biblatex**: focus on biblatex and fix related command typo
- **latex-makeindex**: correct latexmk automation and custom commands
- **latex-geometry**: correct layout command and clarify newgeometry
- **latex-masterthesis**: correct commands, paths and directory layout

## v2026.12.1 (2026-12-15)

### Fix

- **git-config**: dedupe settings and add recommended user config
- **git-config**: clarify scope, fix typos and anonymize user examples
- **git-init**: retitle init page and correct rm -rf guidance
- **git-help**: retitle help page and normalize code formatting
- **git-install**: retitle install page and link Git LFS page
- **git-merge**: expand merge page with usage and conflict handling
- **git-checkout**: correct alias, git version and restore note
- **git/git-switch.md**: -cでの作成同時切り替えやリモート追跡・--detach・注意点を追記した
- **git/git-tag.md**: 誤字と記法を修正し、注釈付きタグ・確認・切り替え・注意点を追記した
- **git/git-log.md**: 冒頭説明と記法を整理し、主要なオプション例・出力例・seealsoを追記した
- **git/git-restore.md**: restoreの概要と注意点・主要オプション例・seealsoを追記した
- **git/git-commit.md**: 記法と文体を整理し、主要なオプション例・注意点・seealsoを追記した
- **git/git-add.md**: ステージの説明を修正し、主要なオプション例とseealsoを追記した
- **git/git-status.md**: 出力例を散文で説明し、短い表示とseealsoを追記した
- **git/git-branch.md**: branchの説明を修正し、名前変更・リモート一覧・詳細表示・現在のブランチ名を追記した
- **command/command-glab.md**: worktree片付け前にmainへ戻る手順とMR作成時のsource branch削除を追加
- **command/command-glab.md**: glabの誤ったコマンド・フラグを修正し標準構成に揃えた
- **python-marimo**: link to marimo sample apps and drop jupytext page
- **python-marimo**: update for marimo 0.26.1 and align headings with other pages
- **geant4/geant4-install.md**: show v11.4.0 alongside v11.4.3 and v11.5.0 in directory tree
- **geant4/geant4-examples.md**: re-verify examples, units, and physics lists against Geant4 11.5.0
- **geant4/geant4-install*.md**: update install steps to v11.5.0

### Refactor

- **examples**: convert docs/examples/python jupytext scripts to marimo apps

## v2026.12.0 (2026-12-08)

### Fix

- **geant4/geant4-versions.md**: add Geant4 11.5.0 to version table
- **git/git-gitlab-ci.md**: reorganize headings and use single backticks
- **git/git-gitlab-ci.md**: replace top sample with a concrete Python CI example
- **git/git-gitlab-ci.md**: align GitLab CI notes with official docs
- **hugo/hugo-gitlab.md**: explain cache for uv + hugo CI
- **hugo/hugo-gitlab.md**: add uv-derived settings to Hugo CI sample
- **hugo/hugo-gitlab.md**: add uv-based Hugo CI sample
- **hugo/hugo-gitlab.md**: simplify CI sample and explain its use case
- **hugo/hugo-gitlab.md**: pin Hugo image to v0.171.0
- **hugo/hugo-gitlab.md**: remove Docsy npm CI example
- **hugo/hugo-gitlab.md**: move image, before_script, cache under default keyword
- **gas-class**: inline toStringTag name instead of readonly property
- **gas-class**: add property section and readonly caution
- **gas-class**: simplify opening example and remove per-section cross-references

## v2026.11.4 (2026-11-27)

### Feat

- **geant4-physics-qbbc**: add QBBC physics list page
- **geant4-ios**: G4coutDestination によるログ出力の節を追加
- **geant4-ios**: G4ios.hh の出力ページを追加

### Fix

- **gas-namespace**: remove hedged wording and align sample indentation
- **gas-class**: restructure for beginners and align examples
- **gas-class**: add protected section with subclass example
- **gas-class**: explain readonly reassignment for PublicFrame and PrivateFrame
- **gas-class**: rename example classes to *Frame
- **gas-class**: validate column lengths in StaticClass.fromColumns
- **gas-class**: correct toStringTag note for GAS library boundaries
- **gas-class**: rewrite as one complete class per access modifier
- **gas-class**: restructure sections around goal-based headings
- **geant4-analysismanager**: correct class name and sample code errors
- **geant4-step-length**: remove extra blank line
- **geant4-step-length**: add charged-particle track length usage and fix seealso
- **geant4-step-totalenergydeposit**: simplify example and add ProcessHits usage
- **geant4**: point Doxygen reference links to Geant4 11.4.0
- **geant4-physics-scintillation**: align API names and defaults with Geant4 11.4.3
- **geant4-physics-cerenkov**: split StackPhotons and TrackSecondariesFirst into separate sections
- **geant4-physics-opticalphysics**: remove invalid Quasi* activation and clarify macro timing
- **geant4-physics-cerenkov**: align API names and defaults with Geant4 11.4.3
- **geant4-physics-opticalphysics**: refine G4Gamma/G4OpticalPhoton note and parameter descriptions
- **geant4-physics-opticalphysics**: code-first structure and align terminology with list/module/process
- **geant4-physics**: reorganize toctree into list/module/process/custom sections
- **geant4-physics-ftfp-bert**: annotate FTFP_BERT constructor excerpt
- **geant4-physics-ftfp-bert**: refine intro and section descriptions
- **geant4-physics-ftfp-bert**: code-first structure and model-specific sections
- **geant4-user-actioninitialization**: show SetUserAction sample from v9.6.4 in seealso
- **geant4-qe**: correct EFFICIENCY hint
- **geant4-material-propertiestable**: correct EFFICIENCY section
- **geant4-material-propertiestable**: add WLS, efficiency and reflectivity sections
- **geant4-material**: use Geant4 11.2 scintillation constant names in EJ200 example
- **geant4-material-propertiestable**: rewrite optical properties page in KumaROOT style
- **geant4-material**: rewrite water page in KumaROOT style
- **geant4-material**: rewrite vacuum page in KumaROOT style
- **geant4-material**: rewrite plastic scintillator page in KumaROOT style
- **geant4-material**: rewrite petroleum page in KumaROOT style
- **geant4-material**: rewrite glass page in KumaROOT style
- **geant4-material**: rewrite ethanol page in KumaROOT style
- **geant4-material**: simplify air section headings
- **geant4-material**: rewrite air page in KumaROOT style
- **geant4-material**: use wavelength-to-energy helper for acrylic optical properties
- **geant4-material**: rewrite acrylic page in KumaROOT style
- **geant4-calorimeter**: rewrite calorimeter page in KumaROOT style
- **geant4-hodoscope**: rewrite hodoscope page in KumaROOT style
- **geant4**: store QE wavelengths in descending order
- **geant4**: take QE in wavelength [nm] and convert to energy for EFFICIENCY
- **geant4**: rewrite QE page to set EFFICIENCY from a multi-point table
- **geant4**: build the PMT window with its photocathode inside
- **geant4**: set RINDEX and ABSLENGTH on the PMT window material
- **geant4**: use 光電面 instead of 感光面 in PMT page
- **geant4**: rewrite PMT page lead in plain Japanese
- **geant4**: rewrite PMT page around photocathode sensitive detector
- **geant4**: use G4_WATER name and add Construct example to tank page
- **geant4**: update Construct page to place World and tank
- **geant4**: align BuildTank page with geometry conventions
- **geant4**: align BuildWorld page with Geant4 examples
- **geant4**: add CLHEP reference to constants page
- **geant4**: fill in thin leaf pages
- **geant4**: add seealso references to leaf pages
- **geant4**: rename pages to kebab-case
- **geant4**: register orphan pages in toctree
- **geant4**: normalize page titles
- **git-remote**: reorganize sections and add all/remove examples
- **git-pull**: add command syntax and examples
- **git-fetch**: add command syntax and examples
- **git-push**: reorganize sections and add command examples
- **git-push**: restructure headings and add push options
- **geant4**: 型とユーザー向けの見出し・目次を整理
- **geant4-overview**: 解説を散文中心に書き直し、表と箇条書きを減らす
- **geant4-overview**: 内部処理のポイントを先に、自作アプリのポイントを後に再構成
- **geant4-overview**: 参加者名を略称に統一し、図の表記を整理
- **geant4-overview**: シーケンス図を先頭に移し、解説を整理

## v2026.11.3 (2026-11-23)

### Feat

- **geant4-install-cmakelists**: ビルドの流れの図と説明を修正
- **geant4-install-cmakelists**: grepとrgの検索例を併記
- **geant4-install-cmakelists**: CMakeListsの眺め方ページを追加

### Fix

- **geant4-cpp-google**: インクルードの順番の説明をGeant4本体の節と整理
- **geant4-cpp-geant4**: インクルードの順番の節を追加
- **geant4-cpp-google**: Geant4での使われ方とユーザーアプリでの取り入れ方を各節に追加
- **geant4-cpp-google**: インクルードの順番・所有権・出力引数の節を追加
- **geant4-cpp-google**: インクルードガードの見出しに対応するマクロを追記
- **geant4-cpp-google**: 変わりうる利用件数の記述を削除
- **geant4-cpp-google**: 名前空間の節を追加
- **geant4-cpp-google**: ソース調査に基づきGoogleスタイルの解説を整理
- **geant4-cpp-geant4**: 書式の説明をsource/の.clang-formatに合わせて修正
- **geant4-cpp-geant4**: 書式の節を冒頭に移動
- **geant4-cpp-geant4**: 出力の節にG4ios.hhのincludeと注記を追加
- **geant4-cpp-geant4**: 定数の例をサンプルB5に合わせて変更
- **geant4-cpp-geant4**: 自作クラスの名前にSD・Hitの例を追加
- **geant4-cpp-geant4**: クラス接頭辞の例をG4Trackから利用頻度の高いG4Stepに変更
- **geant4-cpp-geant4**: 命名の基本の表に説明列を追加
- **geant4-cpp-geant4**: 見出し直下にコード例を配置し、表の列順と注記を整理
- **geant4-cpp-geant4**: ソース調査に基づき初学者向けに記述を整理
- **geant4-versions**: パッチ版の番号と説明文を更新
- **geant4-versions**: 最新パッチ版の列を追加
- **geant4-uninstall**: 見出しにコマンド名を追加
- **geant4-install-cmakelists**: 図と説明の誤記を修正

### Refactor

- **geant4-shell**: rename install-shell page to geant4-shell
- **geant4-usage**: rename switch page to geant4-switch
- **geant4-usage**: move shell and switch pages to geant4-usage
- **geant4-usage**: move clean page to geant4-uninstall

## v2026.11.2 (2026-11-22)

### Feat

- **latex-history**: TeX配布（teTeX、TeX Live、MiKTeX、W32TeX、MacTeX）を表に追加
- **latex-physics**: 評価・誤差・汎関数微分・実部虚部の節を追加
- **latex-hepparticles**: 粒子・反粒子・共鳴状態・超対称性粒子の節を追加
- **geant4-install-switch**: add per-app Geant4 version switching guide
- **geant4-examples-wls**: add WLS example page
- **geant4-examples-lxe**: add LXe example page
- **geant4-examples-opnovice2**: add OpNovice2 example page
- **geant4-examples-opnovice**: add OpNovice example page

### Fix

- **README**: 冒頭の説明にROOT以外の扱う分野を追加
- **index**: 目次のキャプションを再編し、項目を組み替え
- **latex-renewcommand**: 誤字の修正と既存・未定義コマンドの説明、使用例を追加
- **latex-newcommand**: 引数番号の誤り、\hruleの表記、\renewcommandの注意を修正
- **latex-fancyhdr**: graphicxの誤字、ロゴの高さ、\thispagestyleの説明、\zhの説明を修正
- **latex-kanji**: 年号・字数の誤りを修正し、ISO-2022-JPを1993年に分離
- **latex-kanji**: 誤字（83JIS、Adobe-Japan1）を修正
- **latex-history**: 表の列名を名称・ベース・概要に変更
- **latex-history**: 表の列構成とエンジン名、ベースの記載を修正
- **latex-history**: 関係図をLegacy/Modernに分け、派生関係を修正
- **latex-history**: 表の列数とタイポを修正
- **latex-japanese**: 警告ブロックをMyST記法に修正し、関連ページへのリンクと文体を調整
- **latex-providespackage**: newenvironmentの終了引数と配置場所、TDSの説明を修正
- **latex-beamer**: モダンなテーマ(metropolis)を追加し、誤字とenumitem・テーマ一覧の説明を修正
- **latex-siunitx**: physicsと衝突する\qtyの扱いを明示的なコマンドの案内に修正
- **latex-siunitx**: round-modeの説明、\SIlistの名前、physics-patchとの案内を修正
- **latex-physics-patch**: 既定をデフォルトに統一
- **latex-physics-patch**: オプションを見出し形式に変更
- **latex-physics-patch**: 作者と派生の関係、\qtyの設定、オプションを修正
- **latex-physics**: 行列の長い形式と短い形式の説明を追記
- **latex-physics**: \qtyの説明を同名コマンドの衝突として修正
- **latex-hepparticles**: 表記の説明を追加し、見出しの表記を統一
- **latex-bibtex**: biblatexのコマンドを除去し、パス例の年を汎用化
- **latex-biblatex**: 既定の見出しの説明と title の例を修正
- **latex-bibliography**: 引数の説明・見出し・文献キーの例・\citeの注意を修正
- **latex-bib**: articleの例のコメント行を削除し、フィールド表と説明を修正
- **latex-fontenc**: エンコーディングの説明を正確にし、表記を統一
- **latex-inputenc**: UTF-8既定の説明を出典に合わせ、表記を統一
- **latex-plautopatch**: 例のコメントアウトを外し、読み込み位置と一覧の説明を修正
- **latex-uplatex**: .latexmkrcの各設定の説明を追記
- **latex-uplatex**: latexmkrcの設定に%Sと$pdf_mode=0を追加し、誤字を修正
- **latex-lualatex**: バージョン例を更新し、説明とコメント記号を修正
- **latex-latexmk, latex-latexmkrc**: 二重バッククォートを単一に統一
- **latex-latexmkrc**: @default_filesと-pvcの併用制限を理由付きで記述
- **latex-latexmkrc**: pvc設定のテンプレートの誤りとコメントの既定値を修正
- **latex-latexmk**: -shell-escapeが必要なパッケージの説明を修正
- **latex-latexmk**: バージョン例の更新と-f/nonstopmodeの説明・ファイル名省略の条件を修正
- **latex-minted**: minted v3のインストール要件を修正
- **latex-minted**: fontseriesをfontshapeに修正し、見出しと誤字を直す
- **latex-font-family**: 表に和文命令を追加し、誤字と見出しを修正
- **_static/css/heading.css**: 見出しの装飾を複数行対応・グレースケールに整える (#190)
- **latex-luatexja-fontspec**: 説明と依存パッケージの出力例を修正
- **latex-luatexja-preset**: 游フォントのプリセット節を追加
- **latex-luatexja-preset**: プリセットの説明とサンプルを修正
- **_static/css/heading.css**: 見出しの配色をグレースケールに統一
- **_static/css/heading.css**: 見出し内のインラインコードの装飾を見出しに合わせる
- **_static/css/heading.css**: 見出しの装飾を背景ハイライト案に変更し、複数行に対応
- **toctree**: fix broken toctree references in arduino-usage and root-usage
- **geant4-run-events**: fix method name, merge sample, explain processed vs requested counts
- **geant4-run-runid**: fix compile errors, add G4Track and G4Event sections
- **geant4-run**: add EndOfRunAction sample, use empty link text, update reference version
- **geant4-event**: improve sample with cached collection ID and hit loop, use empty link text, update reference version
- **geant4-track**: add code sample, use empty link text, update reference version
- **geant4-step**: fix sample, clarify PostStepPoint, use empty link text, update reference version
- **geant4-physics-opticalphysics**: fix sample, parameter setter names, and macro list
- **geant4**: empty internal link text so Sphinx fills it, fix material properties sample
- **geant4-visattributes**: fix method and command names, use geometry colour, reorder sections
- **geant4-vismanager**: add Initialize, fix sample and wording, add UI session example
- **geant4-source-particlegun-position**: fix sample, add macro example, document units and per-event position
- **geant4-source-particlegun-direction**: fix sample, add macro example, correct normalization note
- **geant4-source-particlegun-momentum**: fix sample, add macro example, document energy cases
- **geant4-source-particlegun-energy**: fix sample, add macro example, clarify kinetic energy
- **geant4-source-particlegun-definition**: clarify particle lookup and fix sample
- **geant4-source-particlegun**: fix random position sample and wording
- **geant4-source-geantino**: fix sample code and wording
- **geant4-run-manager**: correct default run manager types and fix code and markup
- **geant4-errors**: fix typos and collapse long error logs in dropdowns
- **geant4-install-configure**: show build.ninja instead of Makefile in tree
- **geant4-install**: clarify layout, add verification steps, and correct wording
- **geant4-install**: update prerequisites, archive names and toctree
- **geant4-install-configure-options**: split Qt options by version and correct option names
- **geant4-install-brew**: clarify Qt5/Qt6 default by Geant4 version
- **geant4-install-clean**: use v11.4.3 paths and split removal steps
- **geant4-install-build**: use v11.4.3 layout and remove make steps
- **geant4-install-ccmake**: use -S/-B paths and correct configure/generate steps
- **geant4-install-shell**: use GEANT4_INSTALLED_DIRECTORY and remove examples steps
- **geant4-install-configure**: fix CMakePresets binaryDir and install prefix
- **geant4-install-configure**: add -S source to step-wise cmake and show one-line form
- **geant4-install-download**: correct mv path after unzip
- **geant4-examples-b5**: use app/build layout for build steps
- **geant4-examples-b4**: use app/build layout for B4a to B4d
- **geant4-examples-b3**: use app/build layout for B3a and B3b
- **geant4-examples-b2**: use app/build layout for B2a and B2b
- **geant4-examples-b1**: use app/build layout for build steps
- **geant4-examples**: use app/build layout for single example build
- **geant4-install-configure**: link to options page and clarify cmake --define
- **geant4-install-configure**: move build options to a separate page
- **geant4-examples**: retitle page and auto-title its link in geant4-build
- **geant4-install-configure**: document Qt, OpenGL, VTK, GDML, and HDF5 options
- **geant4-install-configure**: document CMAKE_PREFIX_PATH, multithreading, and examples options
- **geant4-user-actioninitialization**: rename section headings for Build and BuildForMaster
- **geant4-user-actioninitialization**: restructure to match detectorconstruction
- **geant4-user-actioninitialization**: polish wording and clarify RunAction setup
- **geant4-user-actioninitialization**: fix links, BeamOn example, and BuildForMaster notes
- **geant4-command**: describe gun commands and their arguments
- **geant4-command**: show run/initialize in beamOn example
- **geant4-command**: reword beamOn section and use caution admonition
- **geant4-command**: list usable visualization drivers for /vis/open
- **geant4-command**: reword exit and vis/open sections
- **geant4-command**: rewrite interactive mode intro for beginners
- **geant4-command**: use single backticks for inline code
- **geant4-command**: correct headings, commands, and examples
- **geant4-command**: add minimal interactive main.cc example
- **geant4-macro**: mark standard and custom commands
- **geant4-macro**: correct analysis command to openFile
- **geant4-macro**: polish wording in macro guide
- **geant4-macro**: clarify verbose levels, alias usage, and startup macro example
- **geant4-singleton**: make app usage examples practical and rename variables
- **geant4-singleton**: add usage section and UIManager, correct G4UImanager name
- **geant4-singleton**: clarify SingletonManager is a custom wrapper
- **geant4-singleton**: keep user-facing singletons and use task-based headings
- **geant4-sensor-allocator**: explain allocator concept and correct API types
- **geant4-sensor-hit**: polish wording
- **geant4-sensor-hit**: fix code, class names, and new/delete explanation
- **geant4-logicalvolume-sensitivedetector**: polish wording and explain ConstructSDandField in MT
- **geant4-logicalvolume-sensitivedetector**: describe benefits of using SensitiveDetector
- **geant4-logicalvolume-sensitivedetector**: fix sample code and explain when SensitiveDetector is needed
- **geant4-examples-wls**: polish wording and sentence structure
- **geant4-examples**: link WLS page from optical row and LXe
- **geant4-examples-lxe**: polish wording and clarify energy deposition
- **geant4-examples-lxe**: add cerenkov and photon macro results
- **geant4-examples**: link LXe page from optical row and OpNovice2
- **geant4-examples-opnovice2**: polish wording and correct tracking verbose note
- **geant4-examples**: link OpNovice2 page and cross-link from OpNovice
- **geant4-examples-opnovice**: polish wording and fix geometry table
- **geant4-examples-opnovice**: add build steps for GDML-disabled Geant4
- **geant4-examples**: link OpNovice page from optical row
- **geant4-constants**: correct constant values and units, fix conversion sample
- **geant4-units**: correct unit names, fix code examples, and describe G4BestUnit and G4UnitDefinition
- **geant4-string**: simplify G4String page and describe G4StrUtil examples
- **geant4-examples-anaex03**: rewrite build steps and describe output formats
- **geant4-examples-b5**: add build steps and describe the detector, commands, and outputs
- **geant4-examples-b4**: split build steps into B4a-B4d and correct run options
- **geant4-examples-b3**: correct run2.mac description and proofread
- **geant4-examples-b3**: split build steps into B3a and B3b and correct code
- **geant4-examples-b2**: correct physics list, run1.mac, and fill missing sections
- **geant4-examples-b2**: split build steps into B2a and B2b sections
- **geant4-examples-b1**: correct particle, detector, directory, and main code
- **geant4-examples-b1**: align build steps with geant4-examples
- **geant4-examples**: rename headings and add batch build section
- **geant4-examples**: add clean steps after build and run
- **geant4-examples**: copy a single example to a work directory before building
- **geant4-examples**: rewrite as overview of bundled examples
- **geant4-build**: put commands first and run from app directory
- **geant4-build**: rewrite as generic procedure for user apps (#189)
- **geant4-usage**: rename section heading and reorder build before examples

### Refactor

- **g4examples**: generalize example tasks with EXAMPLE variable

## v2026.11.1 (2026-11-19)

### Feat

- **geant4-install-clean**: add uninstall page

### Fix

- **geant4-build**: build and install with cmake, install to project bin
- **geant4-install-brew**: add wget, reorganize sections by purpose
- **geant4-install-cmake**: switch Qt prefix examples from qt@5 to qt
- **geant4-install-cmake**: replace example version with v11.X.Y placeholder
- **geant4-install**: add g4setup link and update version to v11.4.3
- **geant4-install-mkdir**: update example version to v11.4.3
- **geant4-install-download**: add summary and unify archives workflow
- **geant4-install-brew**: add Qt6 install and clarify Qt5/Qt6 notes

### Refactor

- **geant4-usage**: remove spack mention from install section
- **geant4-install**: remove spack page
- **geant4-install**: remove taskfile page, point to g4setup repository
- **geant4-install**: rename env page to shell, update toctree
- **geant4-install**: replace summary with toctree of install steps
- **geant4-install**: rename make page to build, update toctree
- **geant4-install**: rename cmake page to configure, update toctree

## v2026.11.0 (2026-11-07)

### Feat

- **docker**: make MariaDB and Adminer ports configurable
- **docker**: make PostgreSQL and Adminer ports configurable
- **docker**: add PostgreSQL compose example
- **zed-agent**: add agent page, link from toctree
- **zed-git**: add git operations page, link from toctree
- **zed**: add zed section with install page, link from toctree

### Fix

- **command-mktemp**: replace script example with WordPress DB backup sample
- **command-mysql**: align code styling and clarify wording
- **docker**: add Adminer login section to PostgreSQL example
- **docker**: clarify PostgreSQL exec and down options
- **AGENTS**: sync deps:outdated command with Taskfile
- **Taskfile**: limit deps:outdated tree depth to 1
- **python-uv**: add token auth and GitLab CI trusted publishing to uv publish
- **python-pipx**: add references
- **python-pipx**: describe uv backend and update environment output
- **emacs-init**: make Emacs 31 the primary example, keep Emacs 30 and earlier as notes
- **emacs-init**: switch example from straight to package.el + use-package
- **emacs-anything**: clarify lineage from anything to helm, ivy, and vertico
- **emacs-which-key**: update Emacs 30 note and description
- **emacs-use-package**: update examples for Emacs 30, keep older setup as notes
- **emacs-builtins**: add descriptions and comments to examples
- **emacs-builtins**: unify code block language to emacs
- **emacs-builtins**: add C-c h as an alternative help key
- **emacs-builtins**: use use-short-answers instead of fset yes-or-no-p
- **emacs-builtins**: fix fill-column placement and comment syntax
- **conf**: remove unused doctest, ifconfig, and viewcode extensions
- **conf**: hoist latex_elements extrapackages/preamble to module-level vars
- **conf**: remove unused autodoc/coverage, pin intersphinx URL, bump googleanalytics minimum

## v2026.10.0 (2026-10-11)

### Fix

- **command-zed**: revise wording of diff, completions, settings, and agent sections
- **command-zed**: tighten wording in settings, git, and copilot sections
- **command-zed**: add GitHub Copilot section
- **command-zed**: add Claude Code section
- **command-zed**: add common git commands from the command palette
- **command-zed**: update version, add -a/-n short options, trim settings.json example
- **command-mise**: add use/ls/prune sections, reorder to match workflow
- **python-pyproject**: use app() as the project.scripts example function

## v2026.9.2 (2026-09-29)

### Feat

- **quarto-math**: add KaTeX and MathJax setup pages, link from toctree
- **zensical-mathjax**: add MathJax setup page and link from toctree
- **zensical-katex**: add KaTeX setup page and link from toctree
- **latex-physics-patch**: add physics-patch package page and link from toctree
- **html-picture**: add picture element page
- **css-grid**: add grid layout page and link from toctree
- **css-variables**: add color settings section
- **css-variables**: add font settings section
- **css-page**: add size example for slide aspect ratios

### Fix

- **zensical-mathjax**: note tex-chtml-full alternative for physics package notation
- **css-variables**: switch color tokens to surface/on-surface naming pattern
- **html-usage**: link html-picture in toctree
- **css-grid**: add reference links section
- **css-flexbox**: move item-scope note before display syntax, tighten wording
- **css-flexbox**: add flex-direction and float/inline-block examples, clarify item scope
- **vscode**: remove unused makefile settings, superseded by Taskfile.yml
- **css-flexbox**: add flex-direction section, reorder flex sizing content
- **css-variables**: scope example, add fallback section, and reference links

## v2026.9.1 (2026-09-16)

### Feat

- **zensical-frontmatter**: add page on title and description front matter
- **css-mathjax**: add MathJax page matching css-katex structure
- **gas-onformsubmit**: add minimal onFormSubmit page
- **gas-onedit**: add minimal onEdit page
- **gas-onopen**: add minimal onOpen page
- **gas-dopost**: add minimal doPost page
- **zensical-admonition**: add admonition syntax page

### Fix

- **zensical-frontmatter**: document icon and status properties, add reference
- **gas-properties**: cover full read/write API and value-type caveats
- **gas-quota**: tighten title and wording
- **gas-quota**: correct quota targets, split by account type, add retry
- **gas-doget**: use したい-form headings
- **zensical-admonition**: unify section format, drop bogus critical alias
- **zensical-admonition**: use real MkDocs Material types, note color families

### Refactor

- **gas-doget**: reduce to minimal doGet with e/response concepts

## v2026.9.0 (2026-09-03)

### Feat

- **html-a**: add @media print URL expansion section
- **command-sleep**: flesh out sleep guide, cross-link with until
- **command-until**: add until control-flow guide
- **css-katex**: add KaTeX guide (loading, auto-render, delimiters, katex.render)
- **css-container**: add container query guide (container-type, container-name, cq units)
- **css-import**: add @import rule guide (conditions, layer, vs link)
- **css-page**: add @page rule guide (size, margin, :first/:left/:right, named pages)
- **html-meta-ogp**: add OGP and X Card guide
- **html-head**: add head element page
- **html-body**: add body element page
- **html-html**: add html root element page
- **html-a11y**: add accessibility guide (alt, button vs link, headings, label, keyboard, aria)
- **html-hgroup**: add hgroup element page
- **html-search**: add search element page
- **html-aside**: add aside element page
- **html-section**: add section element page
- **html-article**: add article element page
- **html-header**: add header element page
- **css-flexbox**: add flexbox guide; link it from css-display
- **css-border**: add border guide; move border sections out of css-box
- **css-box**: add box model guide covering box-sizing, border, border-radius
- **css-color**: add color guide covering color, background-color, hex/rgb/hsl/named
- **css-cascade**: add cascade guide covering specificity, source order, !important, inheritance
- **css-media**: add media query guide with @media, @import, and @container
- **command-git**: add command-git page with config and reference sections
- **command-peco**: add page for peco incremental search, register in toctree
- **command-port**: add new page for port command
- **command-mosh**: add new page for mosh command
- **command-fzf**: add new page for fzf command

### Fix

- **Taskfile**: use bare 'code .' instead of 'uv run code .'
- **html-a**: move base link CSS to intro, drop empty CSS section
- **html-a**: add target=_blank icon CSS to 別タブ section, dedupe CSS section
- **docs**: move in-body internal links to seealso blocks, drop reference sentences
- **command**: drop command-until, fold until into command-bash; repoint command-sleep links
- **css-gutenberg**: pin version to 0.7.0, add maintenance note and theme list
- **css-gutenberg**: rename from webdev-css-gutenberg, expand print-CSS framework guide
- **webdev-browser**: expand into a browser-support guide (Can I use, Baseline, @supports, feature detection)
- **webdev-rss**: rewrite as task-oriented Atom feed guide, add feed discovery and validation
- **html-jsonld**: rewrite with valid JSON, correct types, add BreadcrumbList and references
- **html-htaccess**: rewrite around Apache 2.4 Require, fix broken CIDR examples and typos
- **css-layer**: rewrite around layer ordering vs specificity, fix marign/text typos
- **css-media**: delegate @import and @container details to their own pages
- **css-media**: delegate @page details to css-page
- **html-usage**: add maxdepth to the CSS toctree for consistency
- **html-meta**: move OGP/X Card sections to html-meta-ogp, link via seealso
- **html-meta**: keep a single seealso to html-head
- **html-meta**: remove title section, fix description/prefix/redirect accuracy, update links, X rebrand
- **css-font**: rename sections, move fallback and em details into notes
- **css-font**: drop font shorthand section, limit units to px/rem, fix rem baseline to html
- **html-body**: rename sections, add seealso, tighten wording
- **html-html**: rename font-size/background sections, tighten wording
- **css-font**: rewrite with working samples for font-family/size/weight/line-height/font
- **html-semantic**: apply the semantic-first/div-before/seealso pattern to all sections
- **html-semantic**: rework ヘッダー section - semantic first, div as before, seealso
- **html-semantic**: condense intro, add a11y seealso
- **html-semantic**: fold intro sections into flowing prose
- **html-semantic**: define semantics from its meaning, add the HTML5 history of nav/header/etc
- **html-semantic**: align opening sample aside classes with scope (related vs sidebar)
- **html-semantic**: refocus on the semantics philosophy, drop the huge sample, add div-vs-semantic pairs per section
- **html-nav**: split into use-case sections, add aria-label guidance and seealso
- **html-footer**: expand reference list with address, time, ARIA contentinfo role
- **html-footer**: split into サイトフッター/記事フッター, add seealso, fix nav class name
- **html-aside**: add ARIA complementary/landmark role references
- **html-aside**: add seealso for main, article, section, header, footer
- **html-aside**: add 関連記事/用語説明 sections, show inside/outside article scope
- **html-article**: add seealso for section, header, footer
- **html-article**: expand reference list with section, time, content categories
- **html-article**: note header/footer inside article in the intro
- **html-article**: restructure around use cases (list, comments, cards, timeline)
- **html-article**: stress why article needs a heading, mirror the div fallback
- **html-section**: replace comparison table with prose, add hint callout
- **html-section**: simplify flowchart labels, refine comparison table
- **html-section**: add div/section/article decision flowchart
- **html-section**: tighten prose, rename use-case headings
- **html-section**: add non-article use cases (landing page, list page, sidebar)
- **html-footer**: update MDN link to current Reference path
- **html-nav**: update MDN link to current Reference path
- **html-main**: correct the one-per-page rule, soften article/aside wording, update MDN link
- **css-flexbox**: explain two-value syntax preference in the intro note
- **css-flexbox**: switch to two-value display syntax, keep single-value note in the lead
- **css-display**: move flexbox cross-link into a seealso admonition
- **css-flexbox**: lead flex-wrap section with the wrap behavior
- **css-flexbox**: tighten justify-content/align-items wording, unify 配置 phrasing
- **css-flexbox**: add note on typical use and float/inline-block history
- **css-flexbox**: rename page title to フレックスボックスしたい
- **css-box**: lead with content-box/border-box comparison, move diagram after
- **css-box**: fold box-model diagram into the lead, drop the section
- **css-box**: restructure around box-sizing, drop redundant sections
- **css-box**: focus page on box-sizing, move internal links to a single seealso
- **css-box**: add box-sizing to page title
- **css-box**: drop border section, link css-border from seealso
- **css-box**: use seealso admonition for padding/margin cross-links
- **css-box**: flesh out opening sample with a concrete .card box
- **css-box**: rewrite lead as definition of box model
- **css-cascade**: smooth section intros into natural Japanese
- **css-cascade**: frame !important section as the third cascade rule
- **css-cascade**: tie sections to cascade rules explicitly, fix typo
- **css-selectors**: explain descendant combinator with parent/child/grandchild wording
- **css-selectors**: refine headings, add term labels, warning callouts, and fuller descendant-combinator example
- **css-selectors**: rewrite as task-oriented guide covering type/class/id, combinators, attribute, pseudo, and specificity
- **css-responsive**: rewrite around responsive-specific topics, delegate media queries to css-media
- **css-media**: add reference section with MDN links
- **css-media**: expand print prose and add note on print-CSS adoption
- **css-media**: make print section practical with @page A4 portrait and break control
- **css-media**: add feature names to section headings and clarify orientation values
- **css-media**: expand min-width/max-width section with 3 breakpoints and HTML example
- **command-bash**: rewrite control-flow sections with practical use cases
- **command-bash**: split test/file-check sections and add test command overview
- **command-bash**: add set -euo pipefail section
- **command-bash**: expand intro and shebang sections, fix macOS/Ubuntu shell facts
- **command-bash**: fix shebang, elif syntax, and align headings to したい form
- **command-asdf**: correct deprecated global/local commands to asdf set
- **command-mise**: move mise install after mise.toml, explain config reproduction, add uninstall section
- **command-mise**: replace Go example with Hugo, an asdf plugin-backed tool
- **command-mise**: mention plugin format in lead paragraph
- **command-mise**: add mise registry section explaining backend lookup
- **command-mise**: rewrite plugins install/ls/update/uninstall sections with verified examples
- **command-mise**: reorganize sections into core/advanced/examples, add install and Go sections
- **command-mise**: use "ユーザー設定" instead of "個人設定"
- **command-mise**: unify terminology to "ランタイム" across sections
- **command-mise**: note formula name, add filtering tips for plugin/version lists
- **command-mise**: explain how mise coexists with Homebrew packages
- **command-mise**: simplify Node section, remove mystmd anecdote
- **command-mise**: replace poetry/pipx example with uv
- **command-mise**: note activate/deactivate subcommands in section title
- **command-mise**: add config file overview section after install
- **command-mise**: correct config filename, ls output column, and drop stale pipx example
- **command-mise**: reorder sections to follow user workflow
- **command-mise**: use long-form subcommand names, note short aliases
- **command-mise**: update stale rtx examples and unify backtick style
- **command-curl**: add install script section for -fsSL option
- **command-peco**: add query/filter, multi-select, and exec sections
- **command-fzf**: fix fuzzy search to fuzzy find
- **html-footer**: add content footer CSS example
- **html-footer**: add footer-nav class and mega footer CSS example
- **html-footer**: rewrite lead paragraph, fold note into prose
- **html-semantic**: fix invalid header/footer nesting in mega footer sample
- **html-footer**: add mega footer section, note header/footer nesting restriction
- **css-margin**: clarify inline margin behavior, add auto centering and reference
- **css-display**: merge trailing note into reference section
- **css-display**: split block/inline sections, merge tag lists inline
- **css-display**: restructure sections by use case, 2-value syntax first
- **css-display**: fix flow/flex mismatch, add inline-block note, simplify reference
- **html-a**: split rel section into pager (prev/next) and other values
- **html-a**: rephrase rel attribute intro sentences
- **html-a**: extract rel="noopener noreferrer" into its own section
- **html-a**: note that modern browsers auto-apply noopener
- **html-a**: add recommended a CSS with external-link icon
- **html-a**: fix ref/rel typo, clarify noopener, remove unverified SEO claim
- **html-figure**: add recommended figure/figcaption CSS
- **html-figure**: add figcaption, clarify figure isn't img-only, add reference
- **html-img**: add reference links
- **html-img**: add recommended img CSS (max-width, height auto, display block)
- **html-img**: clarify alt attribute, add width/height and lazy-loading caveat
- **html-p**: explain p element content model, fix sentence and backticks
- **html-meta**: add reference links
- **html-meta**: unify key/content/default explanation format across sections
- **html-meta**: add robots meta section
- **html-meta**: reorder sections by required/recommended/custom
- **html-meta**: fix property typo, unify backticks, add heading tags
- **html-doctype**: explain DOCTYPE, add HTML5/HTML4 sections and reference
- **html-semantic**: 誤字修正とバックティック統一、空節への加筆
- **root-pyroot**: remove deprecated MacPorts section and unify backtick style
- **preface-kuma**: mark dead link to Geant4 lecture doc
- **preface-env**: reframe as writing-tools memo and reorder Node after Python
- **preface-env**: switch python environment section from Poetry to uv
- **preface-env**: update local dev environment snapshot to 2026/08/23
- **preface**: remove completed todo list
- **root-install-macports**: retitle page and add to toctree, dedupe caution note
- **root-install-macports**: unify heading style and add port select section
- **command-port**: reorganize install/variants notes and lead description
- **command-port**: add variants section after install
- **command-port**: add install/search/info/upgrade/uninstall/clean sections and history note
- **command-rsync**: add seealso link to fnb backup tool
- **command-rsync**: add --checksum section, rename --itemize-changes heading
- **command-rsync**: split -auvz options into individual sections, add --progress and -i
- **command-rsync**: restructure default-options section as --no-option exclusion
- **command-rsync**: expand descriptions for file and directory sync sections
- **command-rsync**: clarify section headings
- **command-rsync**: use single backticks consistently
- **command-mosh**: note UDP-based stability and SSH relationship
- **command-fzf**: add shell integration section for fish/bash/zsh
- **command-fzf**: add sections for --preview and --multi options
- **command-tig**: clarify intro with TUI term expansion
- **command-tig**: restore removed sections, align format, fix version command typo
- **command-ping**: merge gping page into ping, remove stale references
- **command-curl,command-httpie,command-xh**: unify titles to HTTPリクエストしたい
- **command-wget**: use single backticks, add prompt, reorder seealso
- **command-xh**: add usage example, split install into own section
- **command-httpie**: document both CLI formula and GUI cask install options
- **command-httpie**: add usage example, split install into own section
- **command-ping**: use single backticks, unify code blocks to console
- **command-dig**: use single backticks, remove stray blank line
- **command-texdoc**: restructure page, fix --list short option typo
- **command-usage**: add documentation section, dedupe pandoc/texdoc/jsdoc entries
- **command-open**: add section for -R option
- **command-open**: add xdg-open for Linux, unify code blocks to console
- **command-usage**: move exa into daily-use section, rename two section titles
- **command-tree**: add new page for tree command
- **command-curl**: split -O/-o sections, use long option names, fix --I typo
- **command-curl**: fix title typo, add -L section, use real release URLs
- **command-shasum**: add algorithm/check sections and GitHub Release example
- **command-shasum**: add new page for shasum command
- **command-exa**: restructure exa page and adjust lsd seealso placement
- **command-lsd**: note Nerd Fonts requirement for folder icons
- **command-lsd**: describe icon/color improvements over ls, bump version example
- **command-lsd**: align -a and -ltr sections with command-ls format
- **command-lsd**: restructure to match command-ls layout, add install section
- **command-ls**: add section for -l option
- **command-ls**: add sections for -G and -F options
- **command-ls**: restructure with subsections for -a, -ltr, -1 options
- **command-stat**: add seealso links to ls, lsd, and du
- **command-stat**: add new page for stat command
- **command-xargs**: add before/after permission diff examples with find -ls and stat
- **command-xargs**: use -print0/-0 instead of GNU-only -d in chmod examples
- **command-xargs**: add sections for -p/--interactive and -r/--no-run-if-empty
- **command-xargs**: add null-delimiter section for --null/-0
- **command-find**: add print0 section with byte-level details
- **command-xargs**: add file-based confirmation flow for bulk delete
- **command-xargs**: correct intro to describe stdin-to-argument conversion
- **command-xargs**: note -d/--delimiter is GNU-only, unify backtick style
- **command-goaccess**: add gzcat section for compressed log files
- **command-goaccess**: add missing --log-format to intro examples
- **command-goaccess**: add intro usage, lead with long option names

## v2026.8.3 (2026-08-22)

### Feat

- **ci**: add release workflow to create GitHub Release on tag push

## v2026.8.2 (2026-08-22)

### Feat

- **command-zcat**: add page for viewing gzip contents without extracting
- **command-uv**: add uv package management page, register in toctree
- **command-pip**: add pip package management page, register in toctree

### Fix

- **command-tee**: reframe as a redirect-splitting tool, link to command-stdout
- **command-stdout**: add stdin section with heredoc and herestring
- **command-stdout**: add seealso note on stdout/stderr design rationale
- **command-stdout**: restructure around 1>/2> and clarify /dev/null usage
- **command-zcat**: add ripgrep variant for status code aggregation
- **command-zcat**: note streaming memory behavior, split examples per block
- **command-zcat**: add Apache log aggregation examples
- **command-tar**: switch comparison table to reduction rate
- **command-tar**: pair long/short compression flags, add zstd
- **command-tar**: add section on switching compression formats
- **command-gzip**: restructure into separate compress/decompress sections
- **command-tar**: add -C directory option and plain cf/xf archiving
- **command-tar**: use czvf/xzvf option order convention
- **command-tar**: switch to console code blocks and unify markup style
- **command-sd**: lead section headings with long option names
- **command-sd**: consolidate preview/overwrite guidance into one section
- **command-sd**: document default regex mode and -F fixed-strings
- **command-sd**: clarify default overwrite behavior and safe usage
- **command-sed**: add substitution, -i, line-targeting, and backreference sections
- **command-sed**: clarify description, add note on the s/// idiom
- **command-pip**: align section order with npm/tlmgr
- **command-tlmgr**: dedupe sections, verify search/info/option commands
- **command-spack**: update --variants-by-name and compiler output to current spack
- **command-poetry**: remove page, no longer used (migrated to uv)
- **command-rye**: remove page, no longer used (migrated to uv)
- **command-npm**: add search/view sections, caution about supply-chain attacks
- **command-npm**: move package.json/scripts sections before command sections
- **command-jq**: rename sample array key from tags to fruits
- **command-jq**: add key access, -r/-c/-S, select, map, --arg, -e sections
- **command-jq**: add install section, unify フィルタ to フィルター
- **command-mdfind**: add -onlyin/-name/-count sections
- **command-dnf**: expand to match command-apt.md structure
- **command-apt**: lead each example with apt, show apt-get/apt-cache as comments
- **command-apt**: dedupe repeated apt vs apt-get note, tighten intro wording
- **command-apt**: add aptitudeしたい section
- **command-apt**: fix stale sources.list path, wrong install-record path, reorder by frequency
- **command-brew**: consolidate zsh/fish sections into シェル設定したい (brew shellenv)
- **command-brew**: reorder sections by expected usage frequency
- **command-brew**: rewrite パスを知りたい around brew --prefix, verify version output
- **command-ps**: add grep/-o/-c/-r-m/-p sections
- **command-ps**: add title, fix inaccurate {command} role on aux
- **command-usage**: reorder エディターしたい and システム管理・その他したい
- **command-usage**: reorder ネットワークしたい by functional category
- **command-usage**: reorder 環境構築したい by functional category
- **command-brew**: add list/uninstall/cleanup/doctor/leaves/deps sections
- **command-brew**: add intro description and install section
- **command-nushell**: add reference links
- **command-nushell**: add commands/stdin/no-config/table-mode/no-newline sections
- **command-nushell**: add intro description
- **command-zed**: add --completions section and reference links
- **command-zed**: add path:line/wait/existing/diff sections
- **command-zed**: add intro example, install section, update version
- **command-vim**: add intro example, install section
- **command-helix**: restructure intro/install sections, normalize table separators
- **command-emacs**: add version check commands and reference links
- **command-emacs**: add minimal daemon start/connect example, fix typo
- **command-emacs**: fix brew install typo, restructure, dedupe repeated anecdote
- **command-code**: add wait/goto/diff/install-extension sections, reference link
- **command-code**: fix brew upgrade cask name
- **command-code**: restructure sections, update version output, normalize backticks
- **command-zoxide**: restructure sections, add version output, reference link
- **command-tldr**: restructure sections, add version output, fix typo
- **command-nkf**: restructure sections, add install and guess/overwrite examples
- **command-ripgrep**: update version, clarify -n default is tty-only
- **command-screen**: fix unterminated hardstatus string, clarify %f, add reference
- **command-pwgen**: add install section, normalize backticks, trim blank lines
- **command-pwd**: restructure into per-option sections, clarify logical vs physical path
- **AGENTS**: replace stale hardcoded version with a live reference

## v2026.8.1 (2026-08-20)

### Feat

- **gas-gform**: document response-limit and deadline patterns
- **hugo-config-params**: add theme params configuration page

### Fix

- **hugo-config-permalinks**: fix duplicate TOML key errors, wrong yearday padding
- **hugo-config-menu**: fix invalid array table syntax, add per-language menus
- **hugo-config-languages**: fix deprecated config keys, broken examples, dead link
- **hugo-config-format**: fix undefined "defaut" function typo
- **hugo-partials-head**: fix template syntax errors preventing build
- **hugo-layouts-list**: fix unterminated quote, split into sections with explanations
- **hugo-layouts-single**: fix broken date example, fill in unfinished sections
- **hugo-layouts-baseof**: fix invalid define syntax and deprecated language fields
- **hugo-printf**: fix range over .Page which errors, normalize backticks
- **hugo-layouts**: close unterminated bold markdown syntax
- **latex-siunitx**: fix broken commands and examples, split base/derived units
- **command-awk**: fix typo, unused variable, and incomplete examples
- **command-grep**: restructure into per-option sections
- **command-fd**: fix -e/--d errors and mirror command-find structure
- **command-find**: reorder sections by usage frequency
- **command-find**: split option list into per-condition sections
- **command-find**: correct inaccurate examples and clarify options
- **command**: update command descriptions
- **python-nodeenv**: document deactivate_node, -n, and -p options
- **python-pip**: clarify xargs trailing pip arg, add 3.14, add --version
- **python-pipx**: update list/environment output, add completions subcommand
- **python-pre-commit**: use uv run pytest in the local hook entry
- **python-pre-commit**: fix broken pytest local hook config
- **python-pre-commit**: remove nbstripoutしたい section
- **python-pre-commit**: bump bandit rev, add missing explanation
- **python-pre-commit**: fix poetry-export hook repo, bump poetry rev
- **python-pre-commit**: unify heading style with command name in parens
- **python-ruff**: use ruff-check instead of legacy ruff hook id
- **python-pre-commit**: update pre-commit-hooks rev in 事前チェックしたい
- **python-pre-commit**: fix typo in フックを確認したい section
- **python-pre-commit**: update basic commands to current pre-commit
- **python-commitizen**: add commitizen-branch hook, bump rev to v4.17.1
- **python-commitizen**: fill in cz init dialog subsections
- **python-commitizen**: show real cz init dialog transcript
- **python-commitizen**: split scheme/provider into dedicated subsections
- **python-commitizen**: document version_scheme/provider/changelog/zero options
- **python-commitizen**: fold version_files into 設定したい, fix --sep mixup
- **python-commitizen**: add 設定したい section, fix stale version/flag info
- **python-tox**: add 複数の自動テストを組み合わせたい section
- **python-tox**: update version, add 設定したい (tox.toml) section
- **python-pyright**: rewrite 設定したい section around [tool.pyright]
- **python-pyright**: split Pylance config into its own VS Code section
- **python-pyright**: fix version, poetry add syntax, config key, and modes
- **python-ty**: add standalone ty guide, link from mypy page
- **python-mypy**: fix [mypy] vs [tool.mypy], broken --strict list, version
- **python-venv**: document --system-site-packages and --prompt
- **python-venv**: fix version output, copy-paste comment, and pipenv history
- **python-ruff**: update version, simplify rule list, fix pre-commit rev
- **python-pytest**: add 設定したい section, separate config from markers
- **python-pytest**: fix plugin install commands and xfail marker typo
- **python-pyproject**: add note on TOML tooling gap before Python 3.11
- **python-pyproject**: fix typo 同情 -> 登場
- **python-pyproject**: correct pyproject.toml adoption history
- **python-pyproject**: unify headings to したい form, reorganize sections
- **python-pyproject**: add [project.urls] and classifiers sections
- **python-pyproject**: add CLI command name subsection, fix table order
- **python-pyproject**: add ツールの設定したい（tool.ツール名）section
- **python-pyproject**: add それぞれの特徴 subsection comparing build backends
- **python-pyproject**: note that uv works with non-default build backends
- **python-pyproject**: split build-system section into per-backend subsections
- **python-pyproject**: update sample dependencies to current daily tools
- **python-pyproject**: fill in empty [project]/dependencies sections
- **python-hatch**: rewrite to match python-uv.md structure and verify against Hatch 1.18.0
- **python-poetry**: rewrite to match python-uv.md structure and verify against Poetry 2.4.1
- **python-uv**: add explicit venv-creation commands to comparison table
- **python-uv**: note poetry install vs poetry sync distinction
- **python-uv**: rework comparison tables around uv/poetry/hatch/pip and uvx/pipx
- **python-uv**: consolidate duplicate pipx PATH-conflict warning
- **python-uv**: correct PATH claim in uv tool install note
- **python-uv**: move install-location note into uv tool install subsection
- **python-uv**: note install locations in uvx/uv tool lead-in
- **python-uv**: note character-count difference between uvx and uv tool run
- **python-uv**: add lead-in explaining uvx vs uv tool install
- **python-uv**: split uvx and uv tool install into subsections
- **python-uv**: use actually-used tools in uv tool install example
- **python-uv**: correct uvx/uv tool install/list/upgrade output
- **python-uv**: correct uv python install/uninstall/list output
- **python-uv**: document uv run --with with a Git repository
- **python-uv**: correct uv publish output and add --dry-run
- **python-uv**: correct uv build flags and output order
- **python-uv**: document uv run --with
- **python-uv**: fix missing source in venv activate example
- **python-uv**: reorganize uv sync/uv lock sections
- **python-uv**: clarify uv lock vs uv lock --upgrade
- **python-uv**: document uv lock --upgrade-package and --check
- **python-uv**: reorganize uv sync section and fix default-group claim
- **python-uv**: document uv sync --all-groups and --dry-run
- **python-uv**: reorganize uv init section structure
- **python-uv**: reorganize uv add/remove section structure
- **python-uv**: split --group and --optional into subsections
- **python-uv**: rename section to 依存パッケージを追加・削除したい
- **python-uv**: document uv sync --extra / --all-extras
- **python-uv**: document uv add --optional
- **python-uv**: correct uv add/remove output and pyproject.toml section
- **python-uv**: fix typo in --bare description
- **python-uv**: add subsections for uv init option combinations
- **python-uv**: correct uv init generated file layout
- **python-uv**: note VIRTUAL_ENV precedence for uv pip
- **python-uv**: document uv check internals and --fix option
- **python-uv**: document uv format options
- **python-uv**: document uv audit options
- **python-uv**: update uv version in install example
- **python-uv**: remove stray closing directive
- **AGENTS**: document deps:update procedure
- **taskfile**: use built-in uv audit instead of pip-audit
- **taskfile**: use uv tree --outdated for deps:outdated
- **gas-gform**: implement notifyToGroup with MailApp.sendEmail
- **gas-gform**: promote form settings section, rename to applySettings
- **gas-gform**: promote setConfirmationMessage section, fix naming
- **gas-gform**: reorder around GAS-only/useful operations vs UI-doable ones
- **gas-gform**: fix duplicate/missing headings, note incomplete sample
- **gas-spreadsheet-pivottable**: fix empty link, add missing explanations
- **gas-spreadsheet-create**: align structure with sibling Spreadsheet pages
- **gas-spreadsheet-sheet**: add explanation and usage example to findDuplicateRow
- **gas-spreadsheet-sheet**: clarify why appendRowsSafe batches writes
- **gas-spreadsheet-sheet**: add one-line summary before appendRowSafe code
- **gas-spreadsheet-sheet**: split appendRowSafe into single/multi-row sections
- **gas-spreadsheet-sheet**: rename append wrapper functions to avoid shadowing
- **gas-spreadsheet-sheet**: split column-index helpers into two sections
- **gas-spreadsheet-range**: make Range the consistent subject across sections
- **gas**: cross-link getDataRange/getValues basics with 2D array page
- **gas-spreadsheet**: move Range.protect example to Range page
- **gas-spreadsheet**: move clearContent to Range page, expand copyTo example
- **gas-spreadsheet-sheet**: consolidate getRange sections, drop header-skip note
- **gas-spreadsheet**: move getRange/getDataRange sections to Sheet page
- **gas-spreadsheet-sheet**: move appendRow wrapper functions to page end
- **gas-spreadsheet-sheet**: add column operation section, indexOf lookup example
- **gas-spreadsheet-sheet**: split info-check section into three
- **gas-spreadsheet-range**: prefix methods, expand references, reorder activate
- **gas-spreadsheet-sheet**: reorder sections by class and usage frequency
- **gas-spreadsheet-sheet**: prefix method references with class name
- **gas-spreadsheet-sheet**: fix mismatched reference links, split duplicate headings
- **gas-spreadsheet-book**: tighten prose and add SpreadsheetApp prefixes
- **gas-spreadsheet-book**: reorder sections, book ops before sheet ops
- **gas-spreadsheet-book**: unify terminology to book, note standalone caveat
- **gas-spreadsheet**: simplify intro sample and add reference section
- **gas-spreadsheet**: define book/sheet/cell terminology
- **gas**: document standalone vs container-bound script types
- **hugo-config-environment**: dedupe code blocks, add googleAnalytics diff example
- **hugo-config-environment**: restructure around development/production/GitLab Pages sections
- **hugo-config-environment**: rewrite around minimal buildDrafts and baseURL examples
- **hugo-config-markup**: add highlight and goldmark extensions sections
- **hugo-config-environment**: document production default and env override
- **hugo-config-hugo**: trim duplicated sections, add outputFormats section
- **hugo-config**: fix heading typo, add params page to toctree
- **command-fish**: add bash/zsh comparison section
- **command-fish**: normalize backticks, add and/or/not and wildcard sections
- **gas-npm**: annotate intro command example with what each script runs
- **gas-npm**: trim general npm explanations now covered by command-npm.md
- **command-npm**: add package.json and scripts configuration sections
- **command-npm**: normalize backticks, update versions, add missing basic commands
- **gas-npm**: align install commands and package.json with each subpage
- **gas-npm**: add npm usage page for GAS dev workflow, link from hub toctree

## v2026.8.0 (2026-08-12)

### Fix

- **gas-trigger**: fix missing return in getProjectTriggers, template literal syntax, logger typo
- **gas-request**: fix syntax errors, undefined variables, and typos across examples
- **gas-doget**: fix missing const declarations, broken placeholder functions, complete JSON example
- **gas-spreadsheet-chart**: add histogram section
- **gas-spreadsheet-chart**: add bar chart and scatter chart sections
- **gas-spreadsheet-chart**: replace placeholders with runnable examples, fix sheet.newChart() calls
- **gas-spreadsheet-pivottable**: replace placeholders with runnable examples, fix Sheet/Range mixup and off-by-one index
- **gas-spreadsheet-filter**: fix broken examples, add createFilter/getFilter section
- **gas-spreadsheet-create**: fix Sheet vs Spreadsheet method mixup, dedupe const book
- **gas-spreadsheet-range**: fix syntax errors and wrong API method names
- **gas-spreadsheet-sheet**: fix broken findDuplicateRow example and other bugs
- **gas-spreadsheet-book**: fix typos, dedupe getSheetByName/insertSheet pattern
- **gas-logger**: correct Logger/console Cloud Logging claim, note official guidance
- **gas-filter**: add Object and Map filtering sections
- **gas-filter**: fix broken age-filter example, refocus on object-array patterns
- **gas-date**: fix month-end example that actually computed next-month-start
- **gas-version**: split V8/Node.js explanations into their own sections
- **gas-version**: fix broken table, add ES2023-ES2025 rows
- **gas-namespace**: frame the page as a GAS-editor-only workaround
- **gas-namespace**: fix ReferenceError in ns3 example, add TS namespace syntax
- **gas-class**: rewrite around gaslamp's DataFrame class pattern
- **gas-function**: trim closing section that repeated the page's intro
- **gas-variables**: fix broken examples, break up the type-conversion block
- **gas-exports**: separate local TS export/import from GAS-editor-direct style
- **gas-globalthis**: add type-safe registration and trigger/stub patterns
- **gas-jest**: drop gaslamp-specific mention from the intro note
- **gas-jest**: update to current jest APIs, restructure JS-first with TS as an add-on
- **gas**: add gas-vitest.md documenting the actual vitest setup
- **gas**: rename js-jest.md and js-biome.md to gas-jest.md / gas-biome.md
- **js-biome**: update biome.json to 2.x schema, add package.json section
- **gas-typedoc**: align section order with gas-typescript/gas-rollup
- **gas-typedoc**: lead with the standalone HTML setup, mark Markdown as optional
- **gas-typedoc**: expand config example, add docs-site integration
- **gas-primitives**: add explanatory text to each primitive type
- **gas-set**: flesh out gas-set.md to match sibling pages' depth
- **gas-map**: fix runtime/syntax errors across nearly every section
- **gas-object**: fix for...of loop that doesn't work on plain objects
- **gas-array**: trim duplicated method explanations
- **gas-array**: move 1D array operations before the 2D array section
- **gas-array**: split object/Map conversion into their own sections
- **gas-array**: add sheet-oriented 2D array operations
- **gas-array**: fix case-mismatched function call in reduce example
- **gas-usage**: split GAS操作したい into JS/TSしたい and GAS操作したい
- **gas-usage**: describe the actual tsc + rollup + clasp workflow
- **gas-clasp**: remove duplicated explanations
- **gas-clasp**: preview .clasp.json's structure before the commands that create it
- **gas-clasp**: restructure around the tsc + rollup + clasp workflow
- **AGENTS**: document CLI Tool Chains page pattern (tsc/rollup/clasp)
- **gas-rollup**: reorder sections to match gas-typescript.md's flow
- **gas-typescript**: reorder sections toward practical-first flow
- **gas-typescript**: explain GoogleAppsScript namespace structure
- **gas-typescript**: note outDir's default and why this page uses gas
- **gas**: align ts+rollup+clasp docs with a real working example
- **gas-rollup**: fix missing comma in rollup.config.js sample
- **gas-clasp**: note TypeScript auto-transpile removal near push workflow
- **gas-typescript**: fix build script conflicting with rollup, add tsc --noEmit
- **gas-clasp**: use canonical command names only in body text
- **gas-clasp**: add clasp 3.x-only commands to the mapping table
- **gas-clasp**: add command name mapping table for clasp 2.x to 3.x
- **gas-clasp**: update clasp usage to current 3.x command set
- **python-pytest**: fix stale info and add newer commands/config options
- **python-pytest**: fix uv install command and add pip/pipx/uv tool sections
- **python-pytest**: fix typos and TOML section name
- **python-rich**: add installation section
- **python-typer**: add structured installation section
- **python-pipx**: normalize double backticks to single backticks
- **python-pipx**: update pipx environment output and note migration to uv tool
- **python-ruff**: expand installation section with pip/pipx/uv tool/poetry/uv options
- **python-uv**: fix inaccurate options and add missing uv tool install
- **python-ruff**: update version output and fix verified command errors
- **python-ruff**: fix typos and incorrect config section path
- **python-poetry**: fix punctuation, clarify -D option, and correct check/system-site-packages descriptions
- **python-jupytext**: add uv add --group dev installation option
- **python-jupytext**: fix invalid YAML entry and suspicious version tag
- **python-pip**: fix typo and inaccurate poetry description
- **python-uv**: add missing sections for format, check, and audit commands
- **python-rich**: add table and progress bar sections
- **python-rich**: add missing context on markup syntax and other features
- **python-pyserial**: explain decode() errors option (ignore vs replace)
- **python-pyserial**: fix typos and inaccurate type hints
- **python-pexpect**: add missing context on terminate(force=True) and encoding
- **python-pexpect**: fix missing imports and undefined variables
- **python-typer**: fix syntax errors and typos in CLI examples
- **python-tomllib**: add missing context on writing, tables, and inline tables
- **python-tomllib**: fix missing import, TOML syntax error, and wrong heading
- **python-time**: add missing context on _ns variants and process_time
- **python-time**: fix typo, reduce loop count, and localize comments
- **python-subprocess**: add missing context on shell=True, input, timeout, and text
- **python-platformdirs**: add missing context on _dir/_path, appauthor, and user_config_dir
- **python-platform**: add missing context on common functions and platform.sys caveat
- **python-platform**: fix incorrect attribute calls and misleading comment
- **python-pendulum**: add missing context on datetime compatibility and add/subtract
- **python-pendulum**: fix backtick mismatch and stale example date
- **python-pathlib**: add missing context on glob/rglob and path checks
- **python-pathlib**: fix typos and undefined variables
- **python-exception**: fix typos and syntax errors
- **python-dunder**: add comparison, arithmetic, and length dunder sections
- **python-dunder**: add dunder method sections matching page title
- **python-dunder**: fix syntax and misleading access-control description
- **python-decorator**: fix syntax errors in decorator examples
- **python-datetime**: add missing context on tz-aware/naive and timedelta
- **python-datetime**: fix inaccurate descriptions
- **python-argparse**: fix empty if block and non-flag debug option
- **python-install**: add section on managing Python versions with uv
- **python-install**: fix uv add --docs to --group docs

### Refactor

- **gas-trigger**: consolidate duplicated create/confirm examples, clarify section roles
- **gas-spreadsheet**: move copy/copyTo to book/sheet subpages, fix hub page issues

## v2026.7.1 (2026-07-16)

### Fix

- **geant4-cpp-google**: explain when to use forward declaration vs #include
- **geant4-cpp-google**: add missing context on include guards and forward declarations
- **geant4-cpp-google**: fix missing return type and misleading comment
- **geant4-geometry-pmt**: add note on more advanced PMT designs
- **geant4-geometry-pmt**: move SD registration to ConstructSDandField
- **geant4-geometry-pmt**: add PMTSD sensitive detector example
- **geant4-geometry-pmt**: fix syntax errors and unify naming
- **geant4-geometry-tank**: fix syntax errors and unify naming
- **geant4-geometry-world**: unify variable declarations to auto
- **geant4-geometry-world**: fix syntax errors and inconsistencies
- **geant4-physics-scintillation**: fix undefined variable and add GetNumPhotons description
- **geant4-material-propertiestable**: add explanation for scintillation light setup
- **geant4-material-propertiestable**: add explanation for Cherenkov light setup
- **geant4-material-propertiestable**: fix API errors and unify code style
- **geant4-material-nistmanager**: fix syntax errors and unify auto style
- **geant4-material-table**: add missing context and explanations
- **geant4-material-table**: fix GetMaterial -> G4Material class name
- **geant4-singleton**: fix G4MaterialTable API and add G4UIManager description
- **geant4-drivers**: revert RayTracer and ASCIITree result to -
- **geant4-drivers**: fix typos and improve driver descriptions
- **geant4-cpp-geant4**: fix grammar and C++ syntax errors
- **geant4-cpp-geant4**: fix typos in stream names and std namespace

## v2026.7.0 (2026-07-16)

### Fix

- **README**: update task name and reference to AGENTS.md

### Refactor

- **CLAUDE**: make AGENTS.md canonical, CLAUDE.md references it

## v2026.6.1 (2026-06-27)

### Fix

- **python-uv**: update uv documentation and improve descriptions
- **docs**: use --group docs to run sphinx-autobuild in project venv
- **Taskfile**: update task definitions and descriptions
- **taskfile**: remove dead var, fix jupytext sync, add --follow-tags to push

## v2026.6.0 (2026-06-24)

### Fix

- **root-th1-sumw2**: clarify Sumw2 behavior difference between ROOT5 and ROOT6
- **root-groot-setrgb**: replace raw color indices with TColor enum constants
- **root-groot-setrgb**: add TColor enum table and color vision accessibility section
- **python-uv**: update uv documentation with version info and new options
- **root-th1-sumw2**: add detailed C++ examples and error propagation explanation
- **root-th1-draw**: simplify documentation and remove verbose sections
- **root-ttree**: add TTree reader documentation and update RNTuple reference
- **root-rint**: update RInt documentation and toctree
- **root-ttree**: add AutoSave documentation and update TFile/TTree references
- **deps**: update uv.lock
- **root-usage**: increase RNTuple toctree maxdepth for better navigation
- **root-rntuple**: add comprehensive RNTuple documentation pages for importer, model, reader, and writer
- **pyproject**: correct Python version requirement to match tooling
- **root-rntuple**: add RNTupleImporter documentation for TTree conversion
- **root-rntuple**: improve reader documentation with GetView pattern and clearer structure
- **root-rntuple**: add Fill() method documentation and ownership explanation
- **root-rntuple**: clarify RNTupleModel schema definition and TTree comparison
- **root-rntuple**: improve RNTuple documentation with modern API examples
- **taskfile**: add examples:sync task for jupytext synchronization
- **project-review**: update Phase 2 completion - Python examples & Jupyter notebooks
- **docs-notebooks**: setup Jupyter notebook generation in docs/notebooks/
- **docker-examples**: update title and description to focus on getting started
- **docker-examples**: remove hugo and mystmd from toctree, reorder by template
- **docker**: remove wordpress-mariadb example from old examples directory
- **docker**: remove ubuntu example from old examples directory
- **docker**: remove ssh example from old examples directory
- **docker**: remove python3 example from old examples directory
- **docker**: remove nginx example from old examples directory
- **docker**: remove mariadb example from old examples directory
- **docker**: remove httpd example from old examples directory
- **docker**: remove debian example from old examples directory
- **docker-example-mariadb**: correct literalinclude format with --- delimiters
- **docker-example-wordpress**: use literalinclude for compose.yaml
- **docker-example-wordpress-bitnami**: use literalinclude for compose.yaml
- **docker-example-texlive**: use literalinclude for compose.yaml
- **docker-example-rockylinux**: use literalinclude for compose.yaml
- **docker-example-raspi**: use literalinclude for compose.yaml
- **docker-example-busybox**: use literalinclude for compose.yaml
- **docker-example-almalinux**: use literalinclude for compose.yaml
- **docker**: update httpd and python3 examples to use literalinclude
- **docker-example-postgresql**: use literalinclude for YAML config
- **docker-example-nginx**: use literalinclude for YAML config
- **docker-example-mariadb**: use literalinclude for YAML config
- **docker-example-ubuntu**: use literalinclude for YAML config
- **deps**: update ipython to v9.14.0
- **pyproject**: update Python version requirement to >=3.14
- **root-rdataframe-define**: add documentation for RDataFrame::Define
- **root-rdataframe**: restructure documentation with clearer examples
- **root-usage**: increase TFile toctree depth to show subpages
- **root-usage,root-ttree,root-tchain**: reorganize TChain documentation placement
- **root-tchain**: improve documentation and remove redundant sections
- **root-ttree-write**: improve comments explaining gDirectory behavior
- **root-tfile**: update example to use modern Get<T> template method
- **root-tfile-get**: expand with template method and casting examples
- **root-tfile-cd**: extract directory operations documentation to dedicated guide
- **root-tfile-get**: extract TFile::Get documentation to dedicated guide
- **root-tfile-open**: extract TFile::Open documentation to dedicated guide
- **root-tfile**: improve documentation with better examples and clarity
- **root-ttree**: use TFile::Open static method consistently
- **root-ttree-fill**: use TFile::Open with proper capitalization
- **root-ttree-fill**: expand with complete example showing event loop
- **root-ttree-branch**: simplify code example to focus on Branch method
- **root-ttree-setbranchaddress**: add documentation for reading branches
- **root-ttree-branch**: add clarifying comments and improve description
- **root-ttree**: reorganize documentation and improve clarity
- **root-tcanvas**: restructure documentation and improve clarity
- **root-tcanvas-update**: add real-time update patterns and sampling example
- **root-tcanvas**: improve documentation structure and clarity
- **root-usage**: improve ROOT TTree section structure
- **root-ttree**: improve documentation structure and code examples
- **root-ttree-readfile**: improve documentation clarity
- **root-ttree-draw**: improve documentation clarity
- **root-ttree-write**: improve documentation structure
- **root-ttree-print**: add basic documentation
- **root-ttree-fill**: improve documentation structure
- **root-ttree-entry**: improve documentation structure
- **root-ttree-entries**: improve documentation structure
- **root-ttree**: improve documentation structure and code examples
- **root-ttree-branch**: improve Python examples and fix function naming
- **root-ttree-branch**: improve documentation with clearer examples and explanations
- **deps**: update dependencies
- **build**: configure setuptools to prevent package auto-discovery
- **root-command**: add documentation for rootls and rootbrowse commands
- **root-macro**: improve documentation with clearer examples and explanations
- **root-macro**: rename from root-rint-macro to clarify scope
- **root-rint**: consolidate quit section into main RINT documentation
- **root-rint**: update version and simplify example
- **root-pyroot**: update version and improve description
- **root-config**: update version and features information
- **root-install**: update title and version information
- **root-usage**: reorganize ROOT setup documentation

### Refactor

- **docker-example-wordpress-bitnami**: simplify to unified template structure
- **docker-example-wordpress**: simplify to unified template structure
- **docker-example-python3**: simplify to unified template structure
- **docker-example-busybox**: simplify to unified template structure
- **docker-example-raspi**: simplify to unified template structure
- **docker-example-texlive**: simplify to unified template structure
- **docker-example-postgresql**: simplify to unified template structure
- **docker-example-mariadb**: simplify to unified template structure
- **docker-example-rockylinux**: simplify to unified template structure
- **docker-example-almalinux**: simplify to unified template structure
- **docker-example-httpd**: simplify to unified template structure
- **docker-example-nginx**: simplify to unified template structure
- **docker-example-ubuntu**: simplify to unified template structure
- **examples**: consolidate code examples into docs/examples/

## v2026.5.2 (2026-05-26)

### Feat

- **AGENTS**: add agent and Claude Code guidance for developers

### Fix

- **root-groot-setstyle**: simplify and improve style documentation
- **root-groot**: update title and add gROOT class explanation
- **root-pyroot**: add PyROOT virtual environment setup with uv venv
- **root-tfile**: simplify variable names in file open examples
- **root-tfile**: split file creation modes into separate sections and use std::filesystem
- **root-tfile**: use TFile::Open with error check and improve explanations
- **root-ttree-draw**: separate 1D/2D histogram sections and pre-create TH1/TH2 objects
- **deps**: update uv.lock
- **latex-amsmath**: reorder align section and add mathrm/units section

## v2026.5.1 (2026-05-06)

### Fix

- **copilot**: remove outdated dirhtml references and add deps:audit command
- **CLAUDE**: remove outdated directions and fix deps:setup command
- **README**: update setup command to use --all-groups
- **CLAUDE**: update setup command and deps section for dependency-groups migration
- **Taskfile**: add docs:clean task and improve deps tasks
- **quarto-format**: add output format guide for html, typst, revealjs, pptx, and docx
- **typst-let**: add alias section with hr and pagebreak examples
- **typst-build**: add --root option and /tmp output directory examples
- **typst-figure**: update figure and caption spacing settings
- **pyproject**: restore `[tool.setuptools]` py-modules = []

### Refactor

- **deps**: remove build-system config to treat project as virtual
- **deps**: migrate optional-dependencies to dependency-groups

## v2026.5.0 (2026-05-04)

### Fix

- **typst-tidy**: add typst-tidy package for API documentation
- **typst-usage**: add typst-measure to toctree and add measure documentation
- **typst-columns**: add columns layout documentation
- **typst-grid**: add grid layout documentation
- **typst-page**: add custom header example using grid function
- **typst-page**: add caution note about columns affecting title layout
- **typst-show**: rewrite with clearer structure and add comprehensive set/show examples
- **typst-label**: clarify note on label markup recommendation
- **typst-label**: remove extra blank line
- **typst-link**: add link decoration section with show rule example
- **typst**: improve footnote decoration example and fix link description
- **typst-math**: update show rule syntax from text.with to set text
- **typst-table**: expand header bold section and fix figure label syntax
- **typst-set**: expand list settings with shared variables and add enum and term configs
- **typst-title**: add external package section for title page alternatives
- **typst-func**: move unnamed function section earlier and expand with inline example
- **typst-func**: simplify explanations and remove boilerplate sections
- **typst-let**: add explanations for array and dictionary usage
- **typst-align**: expand alignment explanation with direction and note blocks
- **typst-list**: improve code block comments for clarity
- **typst-raw**: add figure usage example to language label section
- **typst-raw**: simplify language label show rule using named block variables
- **typst-raw**: reorganize sections and add monospace font and language label examples
- **typst-list**: add explanations for marker, numbering, and separator options
- **typst-list**: add commented-out optional parameters for list, enum, and terms
- **typst-list**: normalize indent values and fix trailing commas
- **typst-heading**: simplify show rule examples and add level-specific decoration section
- **typst-title**: improve section title clarity and conciseness
- **typst-title**: simplify show rule examples and add border section
- **typst-heading**: expand show rule examples and add font size section
- **typst-heading**: expand numbering options and add show rule examples
- **typst-show**: update show rule documentation with closure section
- **typst-color**: Update color documentation
- **zensical-readthedocs**: Update documentation links and add new blog post
- **typst-heading**: update heading syntax
- **typst-figure**: correct syntax based on TypstApp testing
- **typst-figure**: refactor grid layout examples and add placeholder section
- **typst**: refactor reference and bibliography documentation
- **typst-figure**: refactor structure and add cross-references
- **typst**: add label and citation documentation
- **typst-usage**: reorganize toctree structure and add typst-image documentation
- **typst-raw**: add simple markup examples alongside function markup
- **typst-strong**: add simple markup examples alongside function markup
- **typst-usage**: add typst-table to toctree and create table documentation
- **typst-list**: add simple markup examples alongside function markup
- **typst-heading**: add section header and improve set heading explanation
- **typst-document**: improve document metadata documentation with context example
- **typst-text**: reorganize text documentation with set text section
- **typst-heading**: reorganize heading documentation structure
- **typst-show**: simplify show documentation with focused examples
- **typst-with**: restructure with method documentation with practical examples
- **typst-set**: simplify set documentation with consolidated examples
- **deps**: update dependencies to latest versions

## v2026.4.2 (2026-04-27)

### Fix

- **typst-with**: improve template documentation with with method details
- **typst-heading**: improve heading documentation and decoration examples
- **typst-with**: improve template documentation with with method details
- **typst-heading**: improve heading documentation and decoration examples
- **typst-text**: improve text element documentation and font sections
- **typst-par**: improve par element documentation with examples
- **typst-page**: improve margin, numbering, and background sections
- **typst-page**: improve page layout documentation
- **root-trandom**: add TRandom event generation documentation
- **root-grandom**: add gRandom documentation
- **root-trandom**: add TRandom distribution documentation
- **root-trandom**: add TRandom documentation
- **root-tcanvas-log**: simplify SetLogy documentation for first-year students
- **root-tlegend**: update TLegend documentation
- **root-th2**: update TH1/TH2 histogram documentation
- **root-tbrowser**: add TBrowser/RBrowser documentation
- **root-tcanvas-update**: simplify for first-year students
- **root-tcanvas-print**: simplify for first-year students
- **root-th1-draw**: merge root-tcanvas-draw into root-th1-draw
- **root-tcanvas-saveas**: simplify for first-year students
- **root-tcanvas-divide**: improve section structure and pad numbering diagrams
- **root-tcanvas-divide**: simplify for first-year students
- **root-tcanvas**: update section titles to 「〇〇したい（method）」 format
- **root-tcanvas**: add 「名前を変えたい」 and 「タイトルを変えたい」 sections
- **root-tcanvas**: simplify for first-year students
- **root-usage**: flatten sections to 「〇〇したい」 format per class/topic
- **root-usage**: reorder sections for first-year students
- **root-usage**: reorganize root-usage.md
- **quarto-create**: add quarto create command documentation
- **sphinx-build**: update sphinx-build doc to use uv and task commands
- **index**: update toctree captions to use したい format
- **python**: update python-audit to use uv
- **python**: update marimo and streamlit install docs to use uv
- **streamlit**: update streamlit-install to use uv
- **sphinx**: update sphinx-install title to include package name
- **sphinx**: update sphinx-config and sphinx-install to use uv
- **sphinx**: rename sphinx-conf files to sphinx-config and update toctree
- **hugo**: update hugo-install to mention uv and remove npm section
- **myst**: update myst-install to use uv instead of npm/pipx
- **myst**: add myst-config page and update toctree
- **zensical**: add zensical-install and zensical-config pages and update toctree
- **quarto**: add quarto-config page and update toctree
- **quarto**: add Quarto documentation section
- **command-task-bump**: fix indentation in bump:patch task example
- **command-task-bump**: update bump task documentation with version task and improved examples
- **command-task**: rename command-task-version to command-task-bump and update toctree
- **command-task**: rename command-task-doc to command-task-docs and update toctree
- **command-task-doc**: update task docs with Sphinx, MkDocs, and Zensical examples
- **deploy**: replace poetry with uv for build commands
- update README formatting, Taskfile docs:build command, and copyright year
- **index**: restructure toctree into 8 focused sections
- **python-uv**: reorganize uv python and uv tool sections
- **python-uv**: add venv activation examples and package management notes
- **python-uv**: reorganize uv documentation structure and improve clarity
- **python-uv**: update uv documentation with improved examples and explanations
- **pandas**: add overview description for Pandas, NumPy, and SciPy
- **ci**: add git config and tag list diagnostic for changelog workflow
- **ci**: add fetch-tags option to checkout action for commitizen changelog generation
- **pandas-dataframe**: enhance documentation with practical examples and clearer explanations
- **matplotlib-figure-subplots**: enhance documentation with practical examples and improved explanations
- **python-uv**: clarify uv tool capabilities and add distinction between project and pip modes
- **python-install**: improve documentation title and add package management section
- **zensical-readthedocs**: update documentation with local build confirmation and typo fix
- **root-tfile**: add comprehensive TTree data saving example
- **root-tfile**: remove duplicate code block
- **root-tfile**: simplify and reorganize TFile documentation
- **root-tchain**: reorganize and improve TChain documentation
- **root-ttree-draw**: improve Python example with complete usage patterns
- **root-ttree-draw**: simplify and reorganize Draw documentation
- **root-rdataframe**: improve documentation with better explanations and context
- **root-ttree**: enhance documentation with better explanations and historical context
- **root-ttree-branch**: simplify and consolidate Branch documentation
- **root-ttree-readfile**: add note about TTree::ReadFile advantages
- **root-ttree-readfile**: simplify and improve ReadFile documentation
- **root-ttree**: improve documentation with file I/O examples
- **root-th1-stats**: simplify and improve SetStats documentation
- **root-th1-scale**: simplify and improve Scale documentation
- **root-th1-integral**: add note about bin numbers vs X-axis values
- **root-th1-integral**: simplify and improve Integral documentation
- **root-th1-fill**: simplify and improve Fill method documentation
- **root-th1**: improve TH1 histogram documentation with comprehensive examples
- **altair-errorbars**: improve documentation with comprehensive examples and better organization
- **matplotlib-scatter**: reorganize seealso references
- **plotly-scatter**: expand documentation with marker and colormap sections
- **plotly-histogram**: improve documentation with code examples and better references
- **hvplot-hist**: expand documentation with advanced histogram options
- **matplotlib-hist**: add seealso section with cross-references
- **hvplot-scatter**: improve documentation with marker and colormap sections
- **plotly-scatter**: improve documentation with better examples and references
- **altair-scatter**: improve documentation with code examples and better references

## v2026.4.1 (2026-04-12)

### Feat

- **pandas-plot-box**: add box plot documentation

### Fix

- **pandas-plot-area**: add area plot documentation
- **pandas-plot-errorbars**: add comprehensive example with errorbar usage
- **pandas-plot-scatter**: improve documentation with colormap and bubble plot sections
- **pandas-plot-hist**: remove duplicate code and add hbar usage example
- **pandas-plot-hist**: expand with cumulative, normalization, and grouping options
- **pandas-plot-hist**: improve histogram documentation with better examples and explanations
- **pandas-plot**: improve documentation with better formatting and matplotlib equivalents
- **matplotlib-pandas**: add pandas integration guide with multi-panel layouts
- **python-rich**: add Rich library documentation for styled console output
- **python-audit**: add pip-audit security vulnerability checking guide
- **matplotlib-funcanimation**: add note about alternative frameworks for dashboards
- **matplotlib-funcanimation**: add real-time monitor example with threading
- **matplotlib**: add FuncAnimation documentation and improve subplot_mosaic guide
- **matplotlib-subplots**: restructure documentation with better examples
- **matplotlib-figure**: improve documentation with structure and hierarchy explanation
- **matplotlib-legend**: add legend documentation
- **matplotlib-pie**: add pie chart documentation
- **matplotlib-boxplot, matplotlib-violinplot**: add statistical distribution plot documentation
- **matplotlib-bar**: add bar chart documentation
- **matplotlib-plot**: add line plot documentation
- **matplotlib-contour**: add contour plot documentation
- **matplotlib-hist**: add comprehensive histogram documentation
- **matplotlib-errorbar**: improve code example and add asymmetric error documentation
- **matplotlib-imshow**: add image display documentation
- **matplotlib-scatter**: improve title, fix typos, and add marker/colormap sections
- **matplotlib-rcparams**: add colormap configuration section
- **matplotlib-rcparams**: add use-case examples for papers, presentations, and dashboards
- **altair-usage**: refine introduction and improve clarity
- **matplotlib**: add matplotlib-rcparams doc and update usage
- **matplotlib**: reorganize usage documentation with clearer introduction
- **matplotlib**: update scatter and subplots documentation
- **matplotlib**: update documentation for figure, import, install, and usage

## v2026.4.0 (2026-04-07)

### Feat

- **python-time**: add time module
- **emacs-web**: add web-mode config
- **emacs-frame**: add frame size operation
- **zensical-readthedocs**: add zensical readthedocs support
- **emacs-consult**: add consult package
- **emacs-marginalia**: add marginalia package
- **emacs-flymake**: add flymake package
- **emacs-evil**: add evil-mode
- **emacs-guru**: add guru-mode usage
- **emacs-doom-modeline**: add doom-modeline config
- **emacs-modeline**: add modeline customization
- **emacs-eval**: add eval commands
- **emacs-recentf**: add recentf package
- **emacs-anything**: add anything as legacy package
- **emacs-ivy**: add ivy usage
- **emacs-ido**: add ido usage
- **emacs-orderless**: add oderless usage
- **emacs-corfu**: add corfu usage
- **emacs-dired**: add dired, dired-x, wdired packages
- **emacs-straight**: add straight package manager
- **emacs-init**: add emacs init/early-init usage
- **emacs-shell**: add eshell and vterm usage
- **emacs-vertico**: add vertico package
- **emacs-which-key**: add which-key package

### Fix

- **python-time**: updated timeout detection
- **gas**: clarify Date format table and timezone usage
- **gas-form**: update FormApp.getResponses
- **emacs-builtins**: updated builtins config
- **emacs-twitter**: add deprecation message
- **emacs-usage**: update introduction
- **emacs-init**: update init config
- **emacs-icomplete**: add icomplete package
- **emacsclient**: add emacsclient usage
- **emacs-usage**: add placeholders for Spacemacs and Doom Emacs
- **emacs-prelude**: removed outdated description
- **emacs-yatex**: update YaTeX config
- **emacs-org**: updated org-mode config
- **emacs-magit**: updated Magit config
- **emacs-use-package**: update use-package usage
- **emacs-install**: update Emacs install methods
- **emacs-package**: update Emacs package examples
- **gas-properties**: add user/document property sections and improve code examples
- **gas-exports**: add TypeScript export pattern with entry point example
- **gitignore**: ignore auto-generated sphinx-tags output directory

## v2026.3.2 (2026-03-21)

### Fix

- **geant4-singleton**: expand singleton pattern documentation with detailed examples
- **geant4-drivers**: reorganize and improve visualization driver documentation
- **geant4-overview**: remove outdated Manager class descriptions
- **geant4-overview**: rewrite overview and replace flowchart with sequence diagram
- **gas-map**: convert to TypeScript syntax and add JSON serialization note
- **gas-object**: add section for converting Object to Map type
- **gas-object**: convert to TypeScript and reorganize Object.keys/values/entries section
- **gas-function**: add note about arrow function and this binding behavior in GAS
- **gas-function**: improve explanations for function expression and arrow function sections
- **gas-function**: convert code examples to TypeScript with type annotations
- **gas-globalthis**: add globalThis documentation for GAS TypeScript bundling
- **gas-clasp**: update commands for clasp v3 and simplify Git management section
- **gas-spreadsheet-sheet**: add TypeScript examples for appendRow, column index, and duplicate row detection
- **gas-spreadsheet-book**: fix getUrl() call and add hint for spreadsheet URL format
- **gas-drive**: convert code examples to TypeScript with type annotations and fix bugs
- **gas-iterator**: add new page for GoogleAppsScript iterator utilities
- **conf**: sort myst_number_code_blocks list alphabetically
- **gas-date**: convert code examples to TypeScript and fix table formatting
- **gas-variables**: reorganize sections and improve initialization examples with TypeScript types
- **gas-version**: add Node.js column to table and notes about ECMAScript implementations and runtimes
- **gas-variables**: reorder declarations to prefer const/let and add note about V8 runtime
- **gas-function**: rename js-function.md to gas-function.md, remove js-usage.md, and update toctree
- **gas-logger**: reorganize and improve Logger and console documentation
- **gas-typescript**: improve descriptions and add note about @types auto-recognition
- **gas-logger**: merge gas-console.md content into gas-logger.md and delete gas-console.md
- **gas-console**: rename js-console.md to gas-console.md and update toctree
- **gas-array**: improve 2D array documentation with hints and empty row filtering
- **gas-array**: add TypeScript types and 2D array examples for spreadsheet data
- **gas-builtins**: rename js-array/object/map/set.md to gas-* and update toctree
- **gas-primitives**: add primitive types documentation for GAS/TypeScript
- **gas-builtins**: rename js-builtins.md to gas-builtins.md and move to gas section
- **gas-usage**: reorganize toctree into 環境構築 and GAS操作 sections
- **gas-usage**: remove ts-usage.md and its toctree entry
- **gas-typedoc**: rename ts-typedoc.md to gas-typedoc.md and move to gas section
- **gas-rollup**: rename ts-rollup.md to gas-rollup.md and move to gas section
- **gas-typescript**: rename ts-tsc.md to gas-typescript.md and move to gas section
- **gas-usage**: rewrite introduction to describe local development workflow with TypeScript, rollup, and clasp

## v2026.3.1 (2026-03-17)

### Fix

- **gas-gform**: add FormApp documentation with getItems and getId examples
- **html-htaccess**: improve Basic authentication and RequireAny documentation
- **html-htaccess**: reorganize Require directive documentation for clarity
- **gas-ts-tsc**: add npm scripts example for tsc, rollup, and clasp workflow
- **gas-ts-tsc**: improve tsc usage and installation instructions
- **gas-ts-tsc**: update tsconfig.json example for GAS with rollup
- **gas-clasp**: add npm scripts section for push and pull
- **gas-ts**: add rollup bundler documentation
- **gas-clasp**: update clasp 3.x info and reorganize content
- **gas-triggers**: add setupTriggers example

## v2026.3.0 (2026-03-08)

### Fix

- **geant4-material-propertiestable**: improve optical properties docs
- **geant4-material-acrylic**: modernize code examples and clarify explanations
- **geant4-material**: fix class name, toctree, and code snippet
- **geant4-material-nistmanager**: improve clarity and modernize code examples
- **geant4-physics-opticalphoton**: rewrite with ProcessHits example for optical sensor
- **geant4-physics-opticalphysics**: restructure guide with quick reference and clearer sections
- **geant4-physics-ftfp_bert**: correct terminology from 物理リスト to 物理モジュール
- **geant4-physics-ftfp_bert**: improve description and add context
- **geant4-physics**: add introductory description of physics list selection
- **raspi-capslock**: restructure keyboard config guide with purpose-driven sections
- **geant4-sensor-allocator**: fix typos and remove duplicate code block
- **geant4-sensor-allocator**: improve G4Allocator explanation and clarity
- **geant4-sipm**: add SiPM photosensor implementation guide
- **geant4-install-taskfile**: improve Taskfile.yml documentation and update to v11.4.0
- **geant4-examples-b1**: add directory structure section and clean up formatting
- **geant4-examples-b2**: improve documentation structure and add component sections
- **geant4-examples-b1**: enhance primary generator section explanation
- **geant4-examples-b1**: add sections for detector, physics list, and particle generation
- **geant4-examples-b1**: improve documentation structure and explanations
- **geant4-examples**: improve documentation and formatting
- **command-dnf**: add dnf package manager documentation

### Refactor

- **geant4**: rename geant4-sipm.md to geant4-sensor-photon.md

## v2026.2.0 (2026-02-07)

### Fix

- **python-pathlib**: fix syntax errors in path resolution example
- **vscode-keybind**: enhance keyboard shortcuts documentation with setup instructions
- **command-ssh**: improve SSH documentation with key management and configuration examples
- **command-systemctl**: add SSH service management documentation
- **git-fork**: enhance upstream sync documentation and rebase alternatives
- **git-fork**: improve fork setup documentation with gh command and safety notes
- **command-systemctl**: improve service management documentation

## v2026.1.6 (2026-01-25)

### Fix

- **command-openssl**: consolidate CSR creation documentation and remove duplication
- **command-openssl**: move x509 certificate verification earlier in workflow
- **command-openssl**: reorganize sections for logical workflow order
- **command-openssl**: reorder key algorithms and add ECDSA example
- **command-openssl**: add quick reference examples and improve genpkey documentation
- **command-mkcert**: improve documentation of local CA and HTTPS development
- **command-openssl**: update self-signed certificate with -noenc and add step-by-step example
- **command-openssl**: comprehensive CSR and key generation documentation improvements
- **command-openssl**: update OpenSSL version to 3.6.0
- **command-**: add cross-references between cryptography tools
- **command-ssh-keygen**: add seealso section about public key cryptography tools
- **command-ssh-keygen**: add cross-platform public key copying examples
- **command-ssh-keygen**: enhance ssh-copy-id documentation with security notes
- **command-ssh-keygen**: enhance ssh-add workflow and macOS KeyChain documentation
- **command-ssh-keygen**: improve examples and section organization
- **command-ssh-keygen**: update key length recommendations and examples
- **command-ssh-keygen**: update algorithm recommendations for modern OpenSSH
- **command-ssh-keygen**: enhance security explanations and terminology
- **command-ssh-keygen**: improve clarity of introductory section
- **command-ssh-keygen**: refine ssh-add section title and explanation
- **command-ssh-keygen**: improve ssh-add documentation with passphrase and KeyChain details
- **command-ssh-keygen**: expand documentation with practical examples and security guidelines
- **geant4-install**: update Qt version compatibility notes for Geant4
- **geant4-versions**: add Geant4 11.4.0 version information

## v2026.1.5 (2026-01-22)

### Feat

- **typst-simple-plot**: add documentation for simple-plot package
- **typst-import**: add documentation for local packages and Typst Universe packages
- **typst-align**: add documentation for content alignment
- **typst-bibliography**: add documentation for citations and bibliography
- **typst-ref**: add comprehensive documentation for cross-referencing
- **typst-footnote**: add documentation for footnote element

### Fix

- **typst-physica**: add free field Lagrangian examples
- **typst-physica**: update physica package version and add derivative examples
- **typst-math**: add examples for time derivatives and mathematical symbols
- **typst-page**: improve column layout examples and documentation
- **typst-math**: expand documentation with equation configuration
- **typst-raw**: restructure with purpose-driven organization
- **typst-where**: update title syntax to show rule format
- **typst-with**: update title syntax to show rule format
- **typst-title**: expand documentation with additional styling examples
- **typst-figure**: add note about block styling scope
- **typst-where**: restructure documentation with purpose-driven organization
- **typst-where**: update title syntax to show rule format
- **typst-text**: improve documentation clarity and add reference section
- **typst-func**: correct type comparison to use type value instead of string
- **typst-func**: correct method syntax to function call syntax

## v2026.1.4 (2026-01-18)

### Feat

- **typst-syntax**: add comprehensive guide to Typst's three core modes
- **typst-type**: add documentation for type checking function
- **typst-figure**: add comprehensive documentation for figure element
- **typst-datetime**: add documentation for #datetime() function

### Fix

- **typst-heading**: reorganize heading documentation and add show rule examples
- **typst-show**: refactor figure styling and reorganize sections
- **typst-figure**: improve terminology and refine documentation
- **typst-styling**: add section on markup vs styling separation
- **typst-show**: improve titles and show rule examples
- **typst-set**: improve documentation clarity and add cross-references
- **typst-styling**: expand content with practical examples and clear explanations
- **typst-page**: reorganize and improve numbering, header, and footer sections
- **typst-page**: improve formatting and add new sections for fill and background options
- **typst-let**: simplify variable definition examples and improve formatting
- **typst**: standardize titles with function notation and reorganize toctree
- **typst**: reorganize and improve documentation with clearer examples and structure
- **typst-figure**: fix colbreak syntax and add LaTeX comparison note
- **typst-strong**: improve documentation with delta option and clearer examples
- **typst-block**: add comprehensive documentation for block element options
- **typst-heading**: refactor with improved organization and examples
- **typst-usage**: reorganize toctree sections for better navigation
- **typst-document**: add section for referencing document metadata
- **typst-document**: refactor to document #set document() function
- **typst-title**: refactor to document built-in #title() function
- **typst-func**: add anonymous functions section with practical examples
- **typst-func**: remove incomplete anonymous function section
- **typst-page**: refactor chapter-based header and footer with improved structure
- **typst-page**: refactor header and footer example with clearer structure
- **typst-page**: simplify page function example with clearer defaults
- **typst-text**: add note about language setting for Japanese documents
- **typst-page**: fix page counter final() method usage

## v2026.1.3 (2026-01-16)

### Fix

- **typst-func**: refactor loop processing section with purpose-driven format
- **typst-func**: improve code formatting and refactor conditional branching section
- **typst-func**: use raw() function for code display in content
- **typst-func**: reorganize variadic and content block sections with improved examples
- **typst-func**: update code examples with consistent cover function theme
- **typst-func**: refactor parameter types section with purpose-driven organization
- **typst-func**: reorganize content blocks section with purpose-driven placement
- **typst-func**: improve positional and named arguments documentation with examples
- **typst-func**: refactor parameter types section with purpose-driven organization
- **typst-func**: simplify function definition section
- **typst-func**: update loop control section with purpose-driven organization

## v2026.1.2 (2026-01-14)

### Fix

- **python-jupyter**: improve jupyter command usage and add VS Code integration
- **python-jupyter**: simplify installation instructions and improve formatting
- **README**: migrate remaining poetry references to uv
- **root-notebook**: improve setup instructions and error handling

## v2026.1.1 (2026-01-13)

### Fix

- **.pre-commit-config**: update hook versions
- **Taskfile**: reorganize and expand task definitions with better documentation
- **python-marimo**: add comparison section for Marimo and Jupyter
- **python-marimo**: update section headers and add check section
- **python-marimo**: expand export section with more format examples
- **python-marimo**: add convert and export sections
- **python-marimo**: expand tutorial section with command examples
- **python-marimo**: add tutorial section with command examples
- **python-marimo**: add tutorial section with command examples
- **python-commitizen**: reorganize installation methods
- **python-poetry**: simplify installation instructions
- **python-pipx**: add installation method guidance
- **python-venv**: improve documentation clarity and formatting

## v2026.1.0 (2026-01-12)

### Fix

- **python-marimo**: add marimo notebook tool documentation

## v2026.0.0 (2026-01-05)

### Feat

- **python-pyproject**: add pyproject.toml configuration guide with examples

## v2025.12.1 (2025-12-24)

### Fix

- **python-loguru**: add comprehensive logging examples with platformdirs support

## v2025.12.0 (2025-12-08)

### Fix

- **mkdocs-site**: add MkDocs site, markdown, and material configuration guides
- **mkdocs-usage**: add toctree for MkDocs documentation
- **mkdocs-plugins**: add built-in plugin documentation
- **mkdocs-theme**: add comprehensive theme configuration guide
- **command-usage**: add DVC documentation to toctree
- **command-dvc**: add comprehensive DVC documentation with Google Drive support

## v2025.11.12 (2025-11-26)

### Fix

- **python-poetry**: rewrite for beginners with improved structure and clarity
- **python-poetry**: rewrite for beginners with simplified structure and examples
- **python-uv**: rewrite for beginners with improved structure and clarity
- **python-hatch**: add comprehensive hatch guide for beginners
- **python-pyproject**: expand build tools evolution and add tool adoption rationale
- **python-pyproject**: update introduction and add specification evolution
- **update-changelog-workflow**: use cz executable from commitizen
- **update-changelog-workflow**: use uvx for commitizen installation
- **command-task-git**: add git management tasks documentation
- **command-task-version**: update documentation to reflect new task namespace
- **taskfile**: add git management tasks and improve comment formatting

### Refactor

- **taskfile**: reorganize dependency management tasks with namespace grouping

## v2025.11.11 (2025-11-25)

### Feat

- **arduino**: add FreeRTOS Queue documentation
- **arduino**: add Serial data reception documentation
- **arduino**: add WiFi connection documentation with mode switching
- **arduino**: add comprehensive LittleFS documentation
- **arduino**: add JSON serialization documentation with JSONL format examples
- **arduino**: add Serial.print documentation with practical examples
- **arduino**: add Arduino usage documentation with setup and loop guides
- **root-tf1-crystalball**: add Crystal Ball function fitting documentation
- **root-tf1-pol**: add polynomial fitting documentation with TGraphErrors examples
- **root-tf1-draw**: add TF1::Draw documentation
- **root-tf1-derivative**: add TF1::Derivative documentation
- **root-tf1-integral**: add TF1::Integral documentation
- **root-tf1-getchisquare**: add TF1::GetChiSquare documentation
- **root-tf1-getparameter**: add TF1::GetParameter documentation
- **root-tf1-fixparameter**: add TF1::FixParameter documentation
- **root-tf1-setparameter**: add TF1::SetParameter documentation
- **root-ttree-entry**: add TTree::GetEntry documentation

### Fix

- **arduino**: add millis timing documentation and improve loop documentation
- **arduino**: add millis timing documentation and improve loop documentation
- **arduino**: improve Queue documentation with detailed explanations
- **python-jupytext**: add format and metadata filter documentation
- **root-ttree-entry**: improve documentation clarity and organization
- **root-tf1**: reorganize TF1 documentation and update toctree
- **root-tf1-gaus**: correct Gaussian function formula
- **root-usage**: add newly reorganized ROOT documentation files to toctree
- **root-th1-draw**: restructure documentation following root-th1-fill pattern
- **root-th1-fit**: restructure documentation following root-th1-fill pattern
- **root-tf1-gaus**: restructure documentation following root-th1-fill pattern
- **root-tf1**: create comprehensive TF1 documentation with JTF style corrections
- **root-notebook,root-ttree-entries,root-usage**: update package names and references
- **root-rntuple**: restructure documentation with practical examples
- **root-ttree-write**: restructure documentation following root-th1-fill pattern
- **root-ttree-branch**: restructure documentation following root-th1-fill pattern
- **root-ttree-fill**: restructure documentation following root-th1-fill pattern
- **root-ttree-fill**: restructure documentation with purpose-driven subsections
- **root-notebook**: add TCanvas examples and clarify drawing in Jupyter
- **root-notebook**: restructure documentation with purpose-driven subsections
- **CLAUDE**: update subsection pattern documentation to purpose-driven format
- **root-ttree-draw**: reorganize documentation with purpose-driven subsections
- **root-usage**: restructure table of contents for better organization

### Refactor

- **arduino**: split LittleFS documentation into focused modules

## v2025.11.10 (2025-11-14)

Migrated project-wide build system to pyproject-based configuration and unified dependency management from Poetry to uv.

### Refactor

- **ci**: migrate remaining GitHub Actions workflows from poetry to uv
- **ci**: migrate GitHub Actions workflow from poetry to uv
- **readthedocs**: remove requirements.txt dependency
- **docs/Makefile**: migrate from poetry to uv
- **pre-commit**: remove poetry-check hook after uv migration
- **pyproject**: disable package discovery in setuptools
- **pyproject**: use setuptools as build backend
- **pyproject**: add hatchling wheel configuration
- **taskfile**: migrate commands from poetry to uv
- **pyproject**: migrate build system from poetry-core to hatchling

## v2025.11.9 (2025-11-14)

### Feat

- **root-th1-stats**: add SetStats method documentation for histogram statistics box display
- **root-th1-rms**: add GetRMS method documentation for histogram root mean square calculation
- **root-th1-mean**: add GetMean method documentation for histogram mean value calculation
- **root-th1-binerror**: add SetBinError method documentation for custom bin error assignment
- **root-th1-sumw2**: add comprehensive Sumw2 method documentation for weighted histogram error tracking
- **python-uproot**: add uproot documentation for reading ROOT files in Python

### Fix

- **root-notebook**: add virtual environment setup instructions
- **root-notebook**: enhance documentation with comprehensive notebook usage guide
- **root-usage**: update tutorial section with ROOT official resources
- **root-tutorial**: remove obsolete reStructuredText tutorial files
- **root-usage**: add Cling and CINT documentation to interactive mode section
- **root-cling, root-cint**: add C++ interpreter documentation
- **root-tcanvas**: add DrawColorTable documentation
- **root-tcanvas**: add SetLogy documentation with comparison to gStyle
- **root-tcanvas**: add Draw documentation and reorganize canvas guide
- **root-tcanvas**: add Update documentation and reorganize canvas guide
- **root-tcanvas**: create TCanvas::Print documentation
- **root**: reorganize canvas documentation structure
- **root-tcanvas**: reorganize SaveAs documentation into separate file
- **root-tcanvas**: reorganize canvas documentation
- **root-tcanvas**: add section explaining why 'new' should be used for canvas creation
- **root-tcanvas**: add note about automatic canvas generation
- **root-tcanvas**: organize and expand Canvas documentation following CLAUDE.md format
- **root-tgraph**: reorganize and split graph documentation
- **root-th2**: organize 2D histogram documentation following CLAUDE.md standards
- **root-usage**: reorganize histogram and graph documentation structure
- **root-rdataframe**: improve examples and add csv loading reference
- **root-tfile**: move method signature section to follow opening code examples
- **root-tfile**: reorganize TFile documentation with comprehensive examples
- **root-rdataframe-csv**: add comprehensive CSV loading documentation
- **root-hist**: add integral and scale documentation to index
- **root-th1-scale**: add comprehensive normalization documentation
- **root-th1-integral**: add comprehensive integral documentation
- **root-th1-mean**: reorganize documentation with comprehensive examples
- **root-hist, root-th1**: update documentation with cross-references to new statistical methods
- **CLAUDE**: establish concise ROOT method documentation style as basic reference
- **root-th1-fill**: add comprehensive Fill method documentation
- **root-th1-title**: reorganize with comprehensive style guidelines
- **root-th1**: add error management section explaining weights vs errors
- **root-th1**: add explanation of when and why to use weights in Fill method
- **root-th1**: add concise explanation for weight parameter in Fill method
- **root-th1**: add constructor signatures and detailed parameter documentation
- **root-th1**: reorganize TH1 documentation with comprehensive style guidelines
- **root-tstring**: enhance TString documentation with benefits and C++ std::string comparison
- **root-tstring**: reorganize TString documentation with style guidelines
- **root-ttree**: simplify TTree creation documentation focused on new TTree constructor
- **root-history**: organize ROOT development history from PAW through modern features including TTree as core design and RDataFrame evolution
- **root-ttree-entries**: reorganize TTree entry counting documentation with comprehensive examples and practical use cases
- **root-ttree-readfile**: reorganize text file to TTree conversion documentation with comprehensive examples and practical use cases

### Refactor

- **CHANGELOG**: split changelog by release year for better maintainability

## v2025.11.8 (2025-11-14)

### Feat

- **root-rdataframe**: split histogram visualization into separate documentation
- **root-rdataframe**: split statistics computation into separate documentation
- **root-rdataframe**: split filtering into separate documentation

### Fix

- **root-rootrc**: reorganize ROOT user configuration documentation with .rootrc and rootlogon.C examples
- **root-groot-setstyle**: reorganize graphics style documentation with style comparison table and practical examples
- **root-gstyle-font**: add warning admonition for CJK font limitations
- **root-gstyle-font**: reorganize font configuration documentation with precision and font family examples
- **root-gstyle-canvas**: reorganize canvas configuration documentation with size and position examples
- **root-gstyle-settimedisplay**: reorganize time display documentation with epoch explanation and practical examples
- **root-gstyle-setpadgrid**: reorganize grid line documentation with practical examples and customization options
- **root-gstyle-setoptlog**: reorganize logarithmic scale documentation with practical examples and use cases
- **root-gstyle-setoptstat**: reorganize statistics display documentation with comprehensive bit structure and practical examples
- **root-gstyle-setoptfit**: reorganize fit result display documentation with detailed bit structure and practical examples
- **root-gstyle-setndivisions**: reorganize axis division documentation with detailed parameter explanations and practical examples
- **root-gstyle-sethistlinewidth**: reorganize histogram styling documentation with comprehensive parameter documentation and practical examples
- **root-groot-setrgb**: reorganize and add recommended color palettes
- **root-rdataframe**: add headers, restructure, and explain TChain relationship
- **docker**: auto-format by pre-commit hooks
- **docker-example-nginx**: improve documentation for beginners and add version information
- **docker-example-httpd**: improve documentation for beginners and add version information
- **CLAUDE**: add custom versioning scheme documentation
- **CLAUDE**: improve formatting and update commit type conventions
- **CLAUDE**: add CLAUDE.md developer guidance file
- **docker**: add AlmaLinux and RockyLinux to toctree
- **docker-example-busybox**: add characteristics section
- **docker-example-raspi**: add emulation characteristics section
- **docker-example-rockylinux**: add characteristics section
- **docker-example-almalinux**: add characteristics section
- **docker-ubuntu**: add characteristics section
- **docker-example-rockylinux**: add RockyLinux container documentation
- **docker-example-almalinux**: add AlmaLinux container documentation
- **command**: add GPG encryption documentation
- **typst**: improve tyler documentation by splitting local-build and local-install sections

### Refactor

- **root-rdataframe**: rename statistics documentation and expand content
- **root**: split global configuration documentation
- **docker**: update Ubuntu version information with latest releases
- **docker-example**: reorganize example files with docker-example- prefix

## v2025.11.7 (2025-11-12)

### Feat

- **raspi-config**: create comprehensive reverse lookup reference documentation

### Fix

- **python-venv**: update tool comparison with recommendation levels
- **python-venv**: improve for beginners and add system vs venv explanation
- **python-pyserial**: add more configuration options and troubleshooting tips
- **python-pyserial**: add beginner-friendly note about serial communication options
- **python-pyserial**: fix continuous reading section syntax and improve explanation
- **python-pyserial**: remove corrupted section added by linter
- **sphinx-latex-lualatex**: add luatex packages and hyperref settings
- **python-commitizen**: reorganize for beginners with detailed bump options
- **docs/Makefile**: correct sphinx-autobuild ignore option syntax
- **docs/Makefile**: add poetry integration for sphinx-build
- **command-mkcert**: restructure with reverse lookup style and Docker integration
- **docker-wordpress-bitnami**: split Bitnami WordPress configuration into separate document
- **docker-wordpress**: add Bitnami image examples and comparison guide
- **docker-wordpress**: restructure with compose-first approach and reverse lookup style
- **docker-mariadb**: add environment variables and adminer configuration
- **docker-postgresql**: reorganize structure and add Adminer with env variables
- **docker-mariadb**: reorganize structure and add Adminer with env variables
- **docker-nginx**: reorganize structure and update to Compose format
- **raspi-date**: add NTP synchronization note and improve documentation
- **raspi-packages**: update Python environment setup to include pipx and uv
- **raspi-python**: focus on uv tool install for ruff and pre-commit
- **raspi-capslock**: restructure as reverse lookup reference with improved documentation
- **raspi-usage**: reorganize table of contents with new configuration files
- **raspi-packages**: restructure as reverse lookup reference with expanded documentation
- **raspi-ssh**: restructure to prioritize CLI setup and improve organization
- **raspi-vnc**: restructure VNC client setup and add macOS compatibility info
- **raspi-vnc**: update documentation for Raspberry Pi 4/5 with modern VNC setup

### Refactor

- **Taskfile**: simplify bump task name
- **command-usage**: reorganize items into logical categories
- **raspi**: split configuration docs into focused files

## v2025.11.6 (2025-11-09)

### Feat

- **raspi-config**: create comprehensive reverse lookup reference documentation

### Fix

- **raspi-date**: add NTP synchronization note and improve documentation
- **raspi-packages**: update Python environment setup to include pipx and uv
- **raspi-python**: focus on uv tool install for ruff and pre-commit
- **raspi-capslock**: restructure as reverse lookup reference with improved documentation
- **raspi-usage**: reorganize table of contents with new configuration files
- **raspi-packages**: restructure as reverse lookup reference with expanded documentation
- **raspi-ssh**: restructure to prioritize CLI setup and improve organization
- **raspi-vnc**: restructure VNC client setup and add macOS compatibility info
- **raspi-vnc**: update documentation for Raspberry Pi 4/5 with modern VNC setup

### Refactor

- **raspi**: split configuration docs into focused files

## v2025.11.5 (2025-11-09)

### Fix

- **docker-dockerfile-cmd**: expand documentation with comprehensive examples and best practices
- **docker-dockerfile-run**: add Python + venv environment setup example
- **docker-dockerfile-run**: expand documentation with comprehensive examples
- **docker-dockerfile-copy**: clarify .dockerignore placement in build context
- **docker-dockerfile-copy**: expand documentation with comprehensive examples and best practices
- **docker-dockerfile**: improve documentation with sample and reorganize toctree order
- **docker-dockerfile-shell**: improve documentation quality and completeness
- **docker-dockerfile-workdir**: improve documentation quality and completeness
- **docker-dockerfile-from**: improve documentation quality and completeness
- **docker-compose.md**: reorder commands by usage frequency and add introduction
- **docker-compose-run.md**: expand documentation with practical examples
- **docker-compose-ps.md**: restructure and expand documentation
- **docker-compose-ls.md**: improve documentation clarity
- **docker-compose-logs.md**: improve clarity and documentation
- **docker-compose-cp.md**: improve clarity and documentation
- **docker-compose-exec.md**: improve clarity and documentation
- **docker-compose-down.md**: improve clarity and documentation
- **docker-compose-up.md**: improve clarity and documentation
- **docker-compose-yaml.md**: improve clarity with version key note and workflow
- **docker-compose-yaml.md**: reorganize introduction for clarity

### Refactor

- **docker**: split ls and inspect commands into separate files

## v2025.11.4 (2025-11-09)

### Fix

- **pandas-usage.md**: correct toctree reference
- **conf.py**: add unicode-math package for LuaLaTeX \mathscr support

### Refactor

- **conf.py**: improve configuration organization

## v2025.11.3 (2025-11-09)

### Feat

- **Taskfile.yml**: add pre-commit task

### Fix

- **README.md**: Correct typos and URLs

### Refactor

- **README.md**: Improve virtual environment activation instructions

## v2025.11.2 (2025-11-09)

### Refactor

- **Taskfile.yml**: Rename livehtml task to docs

## v2025.11.1 (2025-11-09)

### Feat

- **Taskfile.yml**: Add incremental changelog generation task

## v2025.11.0 (2025-11-09)

### Feat

- Switch to calendar-based versioning (YYYY.MM.PATCH)
- **Taskfile.yml**: Add cz bump commands for patch and minor versions

### Fix

- **python/python-platformdirs.md**: platformdirsを追記した
- **command/command-wget.md**: wgetを追記した
- **command/command-curl.md**: curlの使い方を整理した
- **python/python-ruff.md**: ruffの設定を追記した
- **command/command-ansible.md**: ansibleを追加した
- **typst/typst-with.md**: テンプレートの使い方を追加した
- **python/python-esptool.md**: esptoolを追加した
- **python/python-pytest.md**: マーカーなどを追加した

## v2.0.0 (2025-10-26)

ひさびさにbumpしたらv2になってしまいました

### Feat

- **command/specify**: specify（スペック駆動開発）を追加した
- **numpy/numpy-ndarray.md**: NumPyを追加した
- **python/python-pyserial.md**: PySerialの使い方を追加した

### Fix

- **command/command-lmstudio.md**: LM Studioを追加した
- **command/command-ollama.md**: Ollamaを追加した
- **command/command-claude.md**: Claude Codeを追加した
- **command/command-claude.md**: vimモード切り替えを追加した
- **command/command-cmake.md**: CMakeを追加した
- **command/command-glab.md**: glabを追加した
- **command/command-screen.md**: screenを追加した
- **command/command-task.md**: タスクのサンプルを追加した
- **command/command-zed.md**: Zedを追加した
- **docker**: MariaDBの使い方を更新した
- **docker**: サブコマンドの使い方を更新した
- **gas/gas-drive.md**: DriveAppを追記した
- **gas/gas-exports.md**: エクスポートを追加した
- **gas/gas-groups.md**: グループの使い方を追記した
- **gas/gas-trigger.md**: トリガー設定を追記した
- **gas/js-biome.md**: biomeを追加した
- **gas/ts-tsc.md**: tscを追加した
- **gas/ts-typedoc.md**: TypeDocを追加した
- **geant4-sensor-allocator.md**: G4Allocatorを整理した
- **geant4/geant4-cpp-geant4.md**: Geant4のコーディング規約を整理した
- **geant4/geant4-errors.md**: エラーの対処方法を追加した
- **geant4/geant4-event.md**: イベント情報を追記した
- **geant4/geant4-geometry.md**: ジオメトリの設定を追記した
- **geant4/geant4-install-cmake.md**: インストール手順を修正した
- **geant4/geant4-install-taskfile.md**: タスクを整理した
- **geant4/geant4-install.md**: Geant4のインストール手順を改訂した
- **geant4/geant4-material-plastic-scintillator.md**: プラシンのサンプルを改良した
- **geant4/geant4-physics-opticalphysics.md**: 光学物理の設定を整理した
- **geant4/geant4-scoring-accumulable.md**: G4Accumlableを追記した
- **geant4/geant4-singleton.md**: シングルトンパターンを追加した
- **geant4/geant4-user-actioninitialization.md**: ユーザーアクションの設定を整理した
- **geant4/geant4-user-physicslist.md**: 物理モデルを整理した
- **geant4/geant4-versions.md**: バージョン情報を整理した
- **git/git-fork.md**: フォーク開発のワークフローを追記した
- **hvplot/hvplot-options.md**: hvplotのオプション設定を追記した
- **hvplot/hvplot-scatter.md**: hvplotの散布図を追記した
- **jupytext**: JupyTextを修正した
- **notebooks/python-histogram.ipynb**: Pythonでヒストグラムを作成する方法を比較した
- **numpy/numpy-arange.md**: np.arangeを追加した
- **numpy/numpy-column_stack.md**: column_stackを追加した
- **numpy/numpy-linspace.md**: np.linspaceを追加した
- **numpy/numpy-usage.md**: numpyの位置付けを追記した
- **opencode**: OpenCodeを追加した
- **pandas**: Pandasの使い方の分類を整理した
- **pandas/pandas-groupby.md**: groupbyを整理した
- **pandas/pandas-lmfit.md**: lmfitを追加した
- **pytest**: テスト用のディレクトリ構造を整理した
- **python/python-mypy.md**: mypyの使い方を追記した
- **python/python-pip.md**: パッケージ管理ツール選択フローチャートを追加した
- **python/python-pydantic.md**: 設定ファイルを管理するクラスの手順を追記した
- **python/python-pyright.md**: pyrightを追記した
- **python/python-pyserial.md**: ファイルに保存する方法を追記した
- **python/python-pyserial.md**: 複数デバイスのシリアル通信を追加した
- **python/python-pyserial.md**: 複数デバイス処理を追記した
- **python/python-pytest.md**: pytestを追記した
- **python/python-ruff.md**: ruffを追記した
- **python/python-typing.md**: typingを追記した
- **python/python-uv.md**: uvを追記した
- **python/python-venv.md**: venvを追加した
- **python/python-virtualenv.md**: virtualenvを削除した
- **raspi/raspi-python.md**: Python環境のセットアップを追加した
- **raspi/raspi-usage.md**: GoとNode環境のセットアップを追加した
- **specify**: SpecKitの使い方を追記した
- **task**: added poetry export task
- **task**: updated Taskfile
- **task**: タスク（code）を修正した
- **tyler**: Tylerの使い方を確認した
- **typst**: page設定を追記した
- **typst**: raw要素を追記した
- **typst**: showの使い方を整理した
- **typst**: stateを追加した
- **typst**: tylerの使い方を追加した
- **typst**: Typstの使い方を更新した
- **typst**: ブロック要素とインライン要素を追加した
- **typst**: 色の設定を追加した
- **typst**: 関連ツール（typstyleとtinymist）を追加した
- **typst/typst-page.md**: ページ設定を追記した
- **typst/typst-set.md**: Typstの使い方を追記した
- **wp-cli**: wp-cliを追加した

## v1.44.3 (2025-04-15)

### Fix

- **.gitignore**: ignored vscode 設定
- **.mise.toml**: miseを削除した
- **command/command-1password.md**: opコマンドを追記した
- **command/command-awk.md**: 空白とカンマ区切りできるようにした
- **command/command-jq.md**: よく使われるワンライナーを追記した
- **command/command-vim.md**: vimのキーバインドを追加した
- **docker/docker-cli.md**: 新旧コマンド対応表を追加した
- **docker/docker-compose-down.md**: upとdownを分割した
- **docker/docker-compose-exec.md**: compose execの例を追記した
- **docker/docker-compose-run.md**: compose runを追記した
- **docker/docker-compose-up-down.md**: downのオプションを追記した
- **docker/docker-compose-up.md**: stopとstartをまとめた
- **docker/docker-compose-up.md**: 設定ファイルを変更できることを追記した
- **docker/docker-compose-yaml.md**: ボリューム設定を追加した
- **docker/docker-mariadb.md**: MariaDBを整理した
- **docker/docker-texlive.md**: TeX LiveのDocker composeを追記した
- **docker/docker-usage.md**: Dockerの使い方の導入を修正した
- **docs/source/python/python-pre-commit.md**: pre-commitで設定できるフックの種類を追記した
- **gas/gas-spreadsheet-book.md**: ブック操作を追記した
- **gas/gas-spreadsheet-range.md**: range操作を追加した
- **gas/gas-spreadsheet-sheet.md**: シート操作を修正した
- **gas/gas-spreadsheet.md**: spreadsheetを修正した
- **gas/js-jest.md**: jestを追加した
- **geant4/geant4-install-brew.md**: WSL2でのインストールを追加した
- **geant4/geant4-install-download.md**: ダウンロードリンクを修正した
- **git/git-branch.md**: ブランチ名を整理した
- **git/git-config.md**: リポジトリ設定を整理した
- **git/git-ignore.md**: gitignoredを整理した
- **git/git-local.md**: 目次を整理した
- **git/git-review.md**: レビューの手順を整理した
- **git/git-setup.md**: 目次を整理した
- **git/git-worktree.md**: worktreeを追記した
- **hugo/hugo-setup.md**: 目次を整理した
- **python/python-coverage.md**: coverageを追加した
- **python/python-pip.md**: pip/pipxを追記した
- **python/python-pydantic.md**: 再代入時のバリデーションを追記した
- **python/python-pyproject.md**: キャレットが使えなくなったことを追記した
- **python/python-uv.md**: uvを追加した
- **sphinx/sphinx-html-css.md**: CSSのレイヤー機能を追加した

## v1.44.2 (2025-03-03)

### Fix

- **docker/docker-container-run.md**: docker container runを修正した
- **docker/docker-dockerfile-copy.md**: COPYを追記した
- **docker/docker-dockerfile-from.md**: マルチステージビルドを追記した
- **docker/docker-dockerfile-run.md**: RUNコマンドを追記した
- **docker/docker-dockerfile-shell.md**: シェルの設定を追記した
- **docker/docker-dockerfile-workdir.md**: ディレクトリ名のサンプルを追記した
- **docker/docker-examples.md**: 目次を整理した
- **docker/docker-python3.md**: Python3イメージを追記した
- **docker/docker-setup.md**: 目次を整理した
- **docker/docker-texlive.md**: TeX LiveのDockerfileを追加した
- **docker/docker-usage.md**: 目次を整理した
- **docs/source/_static/latex/examples/main.tex**: tex-fmtした
- **latex/latex-docker.md**: DockerでTeXLiveする方法を追記した
- **latex/latex-font-family.md**: フォント要素を整理した
- **latex/latex-fonts.md**: udpmapを確認する方法を追記した
- **latex/latex-glossaries-extra.md**: glossaries-extraを追加した
- **latex/latex-glossaries.md**: glossariesを追加した
- **latex/latex-imakeidx.md**: imakeidxを追加した
- **latex/latex-makeglossaries.md**: makeglossariesを追加した
- **latex/latex-makeidx.md**: makeidxに修正した
- **latex/latex-makeindex.md**: makeindexを追加した
- **latex/latex-masterthesis.md**: 全体を修正した
- **latex/latex-siunitx.md**: S列を追加した
- **latex/latex-tex-fmt.md**: tex-fmtを追加した
- **latex/latex-usefont.md**: エンコーディングを表に整理した
- **pyproject.toml**: PEP621準拠に修正した
- **pyproject.toml**: poetry-plugin-exportを追加した
- **python/python-pyproject.md**: pyprojectを整理した
- **root/root-config.md**: 設定確認を追記した
- **root/root-genv.md**: gEnvを追加した
- **root/root-notebook.md**: ROOT Notebookを追加した
- **root/root-rdataframe.md**: RDataFrameを追加した
- **root/root-rint.md**: Rintを整理した
- **root/root-rntuple.md**: RNTupleを追加した
- **root/root-th1-title.md**: タイトルの設定方法を別ページに整理した
- **root/root-th1.md**: TH1を整理した
- **root/root-th1.md**: タイトルを変更する方法を追加した
- **root/root-th1.md**: 平均値、RMSを取得する方法を追記した
- **root/root-th1.md**: 統計ボックスを表示した
- **root/root-th1.md**: 軸タイトルの変更方法を追記した
- **root/root-th2.md**: TH2を整理した
- **vscode/vscode-devcontainer.md**: devcontainerを追加した

## v1.44.1 (2025-02-10)

LaTeX強化リリース

### Fix

- **.gitignore**: LaTeX関係の補助ファイルを除外した
- **docs/source/_static/latex/beamer/main.tex**: beamerのサンプルを更新した
- **docs/source/_static/latex/examples/latexmkrc**: latexmkの設定を変更した
- **docs/source/_static/latex/examples/main.tex**: サンプルを更新した
- **docs/source/_static/latex/poster/latexmkrc**: pvcを無効にした
- **docs/source/_static/latex/slides/main.tex**: ltjsarticleでスライドを作成するサンプルを追加した
- **docs/source/_static/latex/templates/lualatex-jlreq/main.tex**: このファイルの内容は別のファイルに移行することにした
- **geant4/geant4-sensor.md**: 目次のリンクを修正した
- **geant4/geant4-usage.md**: 目次のリンクを修正した
- **git/git-usage.md**: git-cliffを追加した
- **latex/beamer/main.tex**: 確認済みの内容はバックアップに移動した
- **latex/examples/latexmkrc**: LaTeXのサンプルの設定を修正した
- **latex/latex-amsmath.md**: 同位体コマンドを追記した
- **latex/latex-amsmath.md**: 数式の使い方を整理した
- **latex/latex-beamer.md**: beamerの使い方を追加した
- **latex/latex-beamer.md**: モード設定を追記した
- **latex/latex-booktabs.md**: booktabsを整理した
- **latex/latex-changes.md**: changesを追加した
- **latex/latex-changes.md**: 色の変更を追加した
- **latex/latex-documentclass-beamer.md**: パスを整理した
- **latex/latex-draftwatermark.md**: draftwatermarkを追加した
- **latex/latex-fncychap.md**: fncychapを整理した
- **latex/latex-font-family.md**: 数式フォントの操作も追記した
- **latex/latex-font-series.md**: シリーズを整理した
- **latex/latex-fonts.md**: フォント設定の目次を整理した
- **latex/latex-fontsetup.md**: fontsetupを追加した
- **latex/latex-fontspec.md**: フォント設定の参考を追加した
- **latex/latex-geometry.md**: スライドサイズの設定を追記した
- **latex/latex-japanese.md**: 日本語LaTeXについて追記した
- **latex/latex-kanji.md**: AdobeJapan1を追記した
- **latex/latex-latexdiff.md**: latexdiffを追加した
- **latex/latex-latexpand.md**: latexpandを追加した
- **latex/latex-lmodern.md**: LatinModernを追記した
- **latex/latex-ltjsclasses.md**: englishオプションを追加した
- **latex/latex-luatexja-fontspec.md**: luatexja-fontspecを整理した
- **latex/latex-luatexja-otf.md**: luatexja-otfとotfの内容をまとめた
- **latex/latex-luatexja-preset.md**: luatexja-presetを整理した
- **latex/latex-luatexja-ruby.md**: latexja-rubyを整理した
- **latex/latex-luatexja.md**: luatexjaを整理した
- **latex/latex-markdown.md**: hybridオプションに関する警告を追記した
- **latex/latex-minted.md**: 背景色のサンプルコードを変更した
- **latex/latex-misc.md**: 雑談を整理した
- **latex/latex-needstexformat.md**: NeedsTeXFormatを追加した
- **latex/latex-newcommand.md**: NewDocumentCommandを追加した
- **latex/latex-otf.md**: 削除した
- **latex/latex-package.md**: パッケージを作成するためのセクションを作成した
- **latex/latex-polyglossia.md**: 方言の設定を追記した
- **latex/latex-requirepackage.md**: バージョン指定を追記した
- **latex/latex-section.md**: 見出しの使い方を整理した
- **latex/latex-table.md**: 図表の使い方を整理した
- **latex/latex-tabularray.md**: tabularrayのサンプルを追加した
- **latex/latex-tcolorbox.md**: tcolorboxを追加した
- **latex/latex-titlepage.md**: 表紙のパターンを追加した
- **latex/latex-titlesec.md**: 標準タイトルの設定を追加した
- **latex/latex-tlmgr.md**: tlmgrを更新した
- **latex/latex-unicode-math.md**: unicode-mathを追加した
- **latex/latex-usage.md**: 目次を整理した
- **latex/latex-usefont.md**: フォント要素の簡単な説明を追加した
- **latex/latex-xcolor.md**: pagecolorを追加した
- **latex/latex-xcolor.md**: 使うとよさそうな色名を追記した
- **latex/latex-xcolor.md**: 透過度を追記した

## v1.44.0 (2025-01-27)

LaTeX 強化リリース

### Feat

- **command/command-fc-list.md**: fc-listを追加した
- **command/command-openssl.md**: OpenSSLを追加した

### Fix

- **command/command-openssl.md**: CSR生成のコマンドを追記した
- **command/command-openssl.md**: 暗号化アルゴリズムを追記した
- **command/command-openssl.md**: 自己署名証明書の作成手順を追記した
- **conf.py**: copyright year を更新した
- **docs/source/conf.py**: luatexjaパッケージを追加した
- **latex-documentclass-twocolumn.md**: 2段組を整理した
- **latex/fonts**: フォント設定の構成を整理した
- **latex/latex-bib.md**: bibファイルの作り方を追記した
- **latex/latex-biblatex.md**: biblatexの使い方を整理した
- **latex/latex-bibliography.md**: thebibliographyの使い方を整理した
- **latex/latex-bibtex.md**: bibtexを追加した
- **latex/latex-bibunsho.md**: LaTeX美文書を追加した
- **latex/latex-booktabs.md**: booktabsを整理しました
- **latex/latex-caption.md**: captionを追記した
- **latex/latex-chktex.md**: chktexを追加した
- **latex/latex-classes.md**: 欧文クラスを追加した
- **latex/latex-cleveref.md**: cleverefを追加した
- **latex/latex-detex.md**: detexを追加した
- **latex/latex-documentclass-options.md**: クラスオプションを別ページにした
- **latex/latex-documentclass-tate.md**: 見出しを修正した
- **latex/latex-documentclass-twoside.md**: 両面印刷を追加した
- **latex/latex-documentclass.md**: ドキュメントクラスを整理した
- **latex/latex-documentclass.md**: 和文クラスの説明を整理した
- **latex/latex-documentclass.md**: 早見表を追加した
- **latex/latex-feynman.md**: ファインマン図を追加した
- **latex/latex-font-dotgothic16.md**: ドット文字の設定を追加した
- **latex/latex-font-family**: 書体の特徴を追加した
- **latex/latex-font-hiragino.md**: ヒラギノを追加した
- **latex/latex-font-kiwi-maru.md**: KiwiMaruを追加した
- **latex/latex-font-zen-maru-gothic.md**: Zen丸ゴシックを追加した
- **latex/latex-fonts.md**: フォント設定を整理した
- **latex/latex-geometry.md**: geometryの設定を追記した
- **latex/latex-group.md**: ローカルスコープを追加した
- **latex/latex-heading.md**: 見出し用のコマンドを整理した
- **latex/latex-history.md**: TeXの系譜を整理した
- **latex/latex-hyperref.md**: hyperrefを整理した
- **latex/latex-install.md**: MacTeXのインストールを整理した
- **latex/latex-jlreq.md**: jlreqのオプションを確認中
- **latex/latex-kanji-config-udpmap-sys.md**: いまは不要なことを明記した
- **latex/latex-kpsewhich.md**: kpsewhichを追加した
- **latex/latex-latexmk.md**: latexmkを追記した
- **latex/latex-link.md**: 参照系の項目を整理した
- **latex/latex-list.md**: 箇条書きの環境を整理した
- **latex/latex-lualatex.md**: biberを追加した
- **latex/latex-lualatex.md**: lualatexの使い方を整理した
- **latex/latex-maketitle.md**: 表紙の設定を整理した
- **latex/latex-markdown.md**: markdownパッケージを追加した
- **latex/latex-masterthesis.md**: 修論の書き方を整理した
- **latex/latex-minted.md**: mintedの使い方を整理した
- **latex/latex-misc.md**: 雑談スペースを作成した
- **latex/latex-newcommand.md**: codeコマンドを追加した
- **latex/latex-online.md**: Zoteroの使い方を追記した
- **latex/latex-page.md**: ページ設定の目次を整理した
- **latex/latex-par.md**: テキスト編集の目次を整理した
- **latex/latex-preamble.md**: 目次を整理した
- **latex/latex-providespackage.md**: パッケージかする手順を追加した
- **latex/latex-ref.md**: 相互参照を整理した
- **latex/latex-setlength.md**: 長さ指定を追記した
- **latex/latex-setup.md**: 目次を整理した
- **latex/latex-siunitx.md**: siunitxのコマンドを整理した
- **latex/latex-subcaption.md**: subcaptionを追加した
- **latex/latex-texdoc.md**: texdocを追加した
- **latex/latex-tikz-feynman.md**: tikz-feynmanを追記した
- **latex/latex-titlepage.md**: titlepageを追加した
- **latex/latex-tlmgr.md**: tlmgrを別ページにした
- **latex/latex-uplatex.md**: uplatexの使い方を整理した
- **latex/latex-usage.md**: 目次を整理した
- **latex/latex-xcolor.md**: カラーパレットを追加した
- **pandas/pandas-fit-curve_fit.md**: pmatrixの誤記を修正した
- **python/python-poetry.md**: poetry shell -> poetry env activate への移行が必要
- **sphinx/sphinx-autobuild.md**: autobuildの設定を整理した
- **sphinx/sphinx-latex-docclass.md**: ドキュメントクラスを整理した
- **sphinx/sphinx-latex-engine.md**: lualatexをオススメした

## v1.43.1 (2025-01-05)

### Fix

- **command/command-softwareupdate.md**: softwareupdateを追加した
- **command/command-xcode.md**: Command Line Toolsのインストールを追記した
- **docs/source/gas/gas-spreadsheet-pivottable.md**: ヒストグラムを追記した
- **gas/gas-namespace.md**: 名前空間を追記した
- **gas/gas-properties.md**: PropertiesServiceを追加した
- **gas/gas-spreadsheet-chart.md**: グラフの作り方を追加した
- **gas/gas-spreadsheet-pivottable.md**: ピボットテーブル操作を追記した
- **gas/gas-spreadsheet-range.md**: 範囲選択を整理した
- **gas/js-function.md**: 関数宣言を整理した
- **gas/js-map.md**: Map型の操作を追記した
- **geant4/geant4-scoring-accumulable.md**: G4AccValueに変更されたことを追記した
- **geant4/geant4-versions.md**: CMakeのミニマムバージョンを追記した
- **geant4/geant4-versions.md**: Geant4 11.3.0 がリリースされた
- **latex/latex-luatexja-otf.md**: latexja-otfを追記した
- **latex/latex-luatexja-ruby.md**: ルビの振り方を追記した
- **latex/latex-luatexja.md**: 和文フォントを追記した
- **latex/latex-minipage.md**: minipage環境を追加した
- **latex/latex-pmatrix.md**: 行列の追加した
- **latex/latex-showframe.md**: showframeパッケージを追加した
- **latex/latex-usepackage-geometry.md**: geometryパッケージを整理した
- **notebooks/scipy-interpolate.ipynb**: 補間の使い方を確認中
- **pandas/pandas-interpolate-spline.md**: スプライン補間を追加した
- **python/python-uv.md**: upgrade --all を追記した
- **scripts/pexpect.py**: 更新した
