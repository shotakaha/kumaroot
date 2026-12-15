# 参考文献を出力したい（`biblatex`）

```latex
% プリアンブル
\usepackage[style=authoryear]{biblatex}
% 文献リストを読み込む
\addbibresource{文献リスト1.bib}
\addbibresource{文献リスト2.bib}

\begin{document}

本文中で文献を参照する\cite{参照キー}。

% 本文の末尾
\printbibliography[title={文献リスト}]

\end{document}
```

`biblatex`は参考文献を出力するパッケージです。
`biber`と組み合わせて使うことが推奨されています。

`\addbibresource`コマンドで、文献リストのファイルを読み込みます。
文献リストは複数指定でき、ファイルごとに`\addbibresource`を書きます。

`\cite`コマンドで本文中の文献を参照し、`\printbibliography`で参考文献リストを出力します。
`title`オプションで、見出しを変更できます。
デフォルトは`\bibname`で、`jsarticle`などの日本語クラスでは「参考文献」になります。

:::{note}

`biber`は、従来のBibTeXの代替として設計されたツールです。
`BibTeX`形式のファイルをそのまま読み込んだり、
ソートやフィルタリング機能が利用できたり、
Unicodeに対応していたりと
より簡単で柔軟な利用が可能になっています。

:::

## ビルドしたい（`latexmk`）

```console
$ latexmk -lualatex ファイル名.tex
```

`latexmk`は`biber`を自動で実行します。
`latexmkrc`に`$pdf_mode = 4;`を書いておけば、`-lualatex`は省略できます。

手動でビルドする場合は、次の順番でコンパイルします。

```console
$ lualatex ファイル名.tex
$ biber ファイル名
$ lualatex ファイル名.tex
$ lualatex ファイル名.tex
```

`biber`で参考文献のデータを作成したあと、`lualatex`を2回実行すると参照が反映されます。

## 引用コマンドを使い分けたい（`\textcite`）

```latex
\textcite{参照キー}   % Doe (2020) のように著者名を本文に含める
\parencite{参照キー}  % (Doe 2020) のように括弧で囲む
```

`authoryear`スタイルでは、`\cite`の代わりに`\textcite`や`\parencite`を使うと、著者名と年の表示を切り替えられます。

## 参照スタイルしたい

```latex
\usepackage[style=numeric]{biblatex}  % デフォルト
\usepackage[style=authoryear]{biblatex}
```

`style`オプションで、参照スタイルを変更できます。
利用可能な設定値は次のコマンドでドキュメントを確認してください。

```console
$ texdoc biblatex
```

## バックエンドを切り替えたい（`backend`）

```latex
\usepackage[backend=biber]{biblatex}  % デフォルト
\usepackage[backend=bibtex]{biblatex}
```

`backend=bibtex`オプションで、従来のBibTeXを利用できます。
この場合は`biber`の代わりに`bibtex`を実行します。

```console
$ lualatex ファイル名.tex
$ bibtex ファイル名
$ lualatex ファイル名.tex
$ lualatex ファイル名.tex
```
