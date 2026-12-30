# ドキュメント環境

DokuWikiの引っ越し先をあれこれ検討した結果、いちから作り直すことにして、
[GitHub](https://github.com/shotakaha/kumaroot)でソースを管理、
[Sphinx](https://www.sphinx-doc.org/ja/master/)で文書を作成、
[Read the Docs](https://kumaroot.readthedocs.io/ja/latest/)で公開することにしました。

## ローカルの執筆環境

このドキュメントを執筆・ビルドするときに使っているローカル環境です。
各ページのサンプル出力を作るときに使ったツールも含めて、まとめて記録しています。

> 2026/12/30時点

## macOS環境

```console
$ fastfetch
                     ..'          shotakaha@orca
                 ,xNMM.           --------------
               .OMMMMo            OS: macOS Golden Gate 27.2.1 (26B131) arm64
               lMM"               Host: MacBook Air (M2, 2022)
     .;loddo:.  .olloddol;.       Kernel: Darwin 27.2.0
   cKMMMMMMMMMMNWMMMMMMMMMM0:     Uptime: 11 days, 22 hours, 49 mins
 .KMMMMMMMMMMMMMMMMMMMMMMMWd.     Packages: 366 (brew), 144 (brew-cask)
 XMMMMMMMMMMMMMMMMMMMMMMMX.       Shell: zsh 5.9.3
;MMMMMMMMMMMMMMMMMMMMMMMM:        Display (Color LCD): 3420x2224 @ 2x in 14", 60 Hz [Built-in] *
:MMMMMMMMMMMMMMMMMMMMMMMM:        Display (HDMI): 2560x1080 in 29", 60 Hz [External]
.MMMMMMMMMMMMMMMMMMMMMMMMX.       Window Manager: Quartz Compositor 1.600.0 (with Rectangle 2.0.7)
 kMMMMMMMMMMMMMMMMMMMMMMMMWd.     WM Theme: Orange (Light)
 'XMMMMMMMMMMMMMMMMMMMMMMMMMMk    Theme: Liquid Glass
  'XMMMMMMMMMMMMMMMMMMMMMMMMK.    Font: .AppleSystemUIFont [System], Helvetica [User]
    kMMMMMMMMMMMMMMMMMMMMMMd      Cursor: Fill - Orange, Outline - #424242FF (79px)
     ;KMMMMMMMWXXWMMMMMMMk.       Terminal: claude
       "cooc*"    "*coo'"         CPU: Apple M2 (4+4) @ 3.50 GHz
                                  GPU: Apple M2 (10) @ 1.40 GHz [Integrated]
                                  Memory: 15.92 GiB / 24.00 GiB (66%)
                                  Swap: 2.84 GiB / 4.00 GiB (71%)
                                  Disk (/): 901.68 GiB / 926.35 GiB (97%) - apfs [Read-only]
                                  Local IP (en0): 192.168.0.11/24
                                  Battery (bq40z651): 100% [AC Connected]
                                  Power Adapter: 20W
                                  Locale: C
```

`neofetch`は開発が止まってしまったので、後継の[fastfetch](https://github.com/fastfetch-cli/fastfetch)を使っています。

## Homebrew環境

```console
$ brew --version
Homebrew 7.0.24-18-g5bcb881
Homebrew/homebrew-cask (git revision 28e8aaebf12; last commit 2026-12-30)
```

macOS上のツール（ソフトウェアやフォント）は[Homebrew](https://brew.sh/)で管理しています。

## シェル環境

```console
$ brew info fish
==> fish: stable 4.10.0 (bottled), HEAD (Formula)
User-friendly command-line shell for UNIX-like operating systems
https://fishshell.com
Installed (on request)
From: https://github.com/Homebrew/homebrew-core/blob/HEAD/Formula/f/fish.rb
License: GPL-2.0-only
```

```console
$ fish --version
fish, version 4.10.0
```

## Git環境

```console
$ brew info git
==> git: stable 2.98.0 (bottled), HEAD (Formula)
Distributed revision control system
https://git-scm.com
Installed (on request)
From: https://github.com/Homebrew/homebrew-core/blob/HEAD/Formula/g/git.rb
License: GPL-2.0-only AND GPL-2.0-or-later AND LGPL-2.1-or-later AND BSD-3-Clause AND MIT
```

```console
$ git --version
git version 2.98.0
```

```console
$ git lfs --version
git-lfs/3.8.1 (GitHub; darwin arm64; go 1.27.3)
```

## Python環境

```console
$ brew info python@3.12
==> python@3.12: stable 3.12.16 (bottled) (Formula)
Interpreted, interactive, object-oriented programming language
https://www.python.org/
Installed (on request)
From: https://github.com/Homebrew/homebrew-core/blob/HEAD/Formula/p/python@3.12.rb
License: Python-2.0
```

```console
$ brew info pipx
==> pipx: stable 1.22.0 (bottled), HEAD (Formula)
Execute binaries from Python packages in isolated environments
https://pipx.pypa.io
Installed (on request)
From: https://github.com/Homebrew/homebrew-core/blob/HEAD/Formula/p/pipx.rb
License: MIT
```

```console
$ which python3
~/.local/share/mise/shims/python3

$ python3 --version
Python 3.15.3
```

```console
$ which pipx
/opt/homebrew/bin/pipx

$ pipx --version
1.22.0
```

```console
$ brew info uv
==> uv: stable 0.14.0 (bottled), HEAD (Formula)
Extremely fast Python package installer and resolver, written in Rust
https://docs.astral.sh/uv/
Installed (on request)
From: https://github.com/Homebrew/homebrew-core/blob/HEAD/Formula/u/uv.rb
License: Apache-2.0 OR MIT
```

```console
$ which uv
~/.local/share/mise/installs/uv/0.13.12/uv-aarch64-apple-darwin/uv

$ uv --version
uv 0.13.12 (093e301bd 2026-12-01 aarch64-apple-darwin)
```

```console
$ uv python find
~/repos/github.com/shotakaha/kumaroot/.venv/bin/python

$ .venv/bin/python --version
Python 3.13.18
```

Python環境は[uv](https://docs.astral.sh/uv/)で管理しています。

## Node環境

```console
$ brew info node
==> node: stable 26.15.1 (bottled), HEAD (Formula)
Open-source, cross-platform JavaScript runtime environment
https://nodejs.org/
Aliases: node.js, node@26, nodejs, npm
Installed (on request)
From: https://github.com/Homebrew/homebrew-core/blob/HEAD/Formula/n/node.rb
License: MIT
```

```console
$ node --version
v26.15.1
```

```console
$ npm --version
11.21.3
```

`mystmd`を使うページのビルドに、Node環境を使うことがあります。

## Hugo環境

```console
$ brew info hugo
==> hugo: stable 0.173.2 (bottled), HEAD (Formula)
Configurable static site generator
https://gohugo.io/
Installed (on request)
From: https://github.com/Homebrew/homebrew-core/blob/HEAD/Formula/h/hugo.rb
License: Apache-2.0
```

```console
$ hugo version
hugo v0.172.1-77f0acdca6d0c446357e00272b8ab1c89b5e1e09+withdeploy darwin/arm64 BuildDate=2026-12-11T15:33:54Z VendorInfo=hugo-python-distributions
```

## ROOT環境

```console
$ brew info root
==> root: stable 6.42.00 (bottled), HEAD (Formula)
Analyzing petabytes of data, scientifically
https://github.com/root-project/root
Installed (on request)
From: https://github.com/Homebrew/homebrew-core/blob/HEAD/Formula/r/root.rb
License: LGPL-2.1-or-later
```

```console
$ root --version
ROOT Version: 6.42.00
Built for macosxarm64 on Nov 25 2026, 17:55:59
From tags/6-42-00@6-42-00
```

## LaTeX環境

``Homebrew``を使ってMacTeXをインストールしています。

```console
$ brew info --cask mactex
==> mactex (MacTeX): 2026.0324 (Cask)
Full TeX Live distribution with GUI applications
https://www.tug.org/mactex/
Installed (as dependency)
From: https://github.com/Homebrew/homebrew-cask/blob/HEAD/Casks/m/mactex.rb
==> Artifacts
mactex-20260324.pkg (Pkg)
```

```console
$ tlmgr --version
tlmgr revision 81709 (2026-12-24 16:39:43 +0100)
tlmgr using installation: /usr/local/texlive/2026
TeX Live (https://tug.org/texlive) version 2026
```

```console
$ lualatex --version
This is LuaHBTeX, Version 1.24.0 (TeX Live 2026)
Development id: 7724
```

## Docker環境

```console
$ brew info --cask docker-desktop
==> docker-desktop (Docker Desktop, Docker Community Edition, Docker CE): 4.103.0,249122 (auto updates) (Cask)
App to build and share containerised applications and microservices
https://www.docker.com/products/docker-desktop
Installed (on request)
From: https://github.com/Homebrew/homebrew-cask/blob/HEAD/Casks/d/docker-desktop.rb
==> Artifacts
Docker.app (App)
/Applications/Docker.app/Contents/Resources/etc/docker.bash-completion (Bash Completion)
/Applications/Docker.app/Contents/Resources/etc/docker-compose.bash-completion (Bash Completion)
/Applications/Docker.app/Contents/Resources/etc/docker-compose.zsh-completion (Zsh Completion)
/Applications/Docker.app/Contents/Resources/etc/docker.zsh-completion (Zsh Completion)
```

```console
$ docker --version
Docker version 29.10.2, build 57d3ebd
```

``Homebrew``のCask名が``docker``から``docker-desktop``に変わりました。
