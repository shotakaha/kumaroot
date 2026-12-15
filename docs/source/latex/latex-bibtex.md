# 参考文献を出力したい（`bibtex`）

```latex
% 参考文献の表示形式を設定
\bibliographystyle{plain}

\begin{document}

本文中で文献を参照する\cite{参照キー}。

% 本文の末尾
\bibliography{参考文献}

\end{document}
```

`BibTeX`を使って参考文献を生成する方法です。
表示形式は`.bst`ファイルで定義されています。

:::{note}

このページは従来のBibTeXを使った方法です。
新しく文書作成する場合は
[biblatex](./latex-biblatex.md)の利用をオススメします。

:::

## ビルドしたい（`latexmk`）

```console
$ latexmk -lualatex ファイル名.tex
```

`latexmk`は`bibtex`を自動で実行します。
`latexmkrc`に`$pdf_mode = 4;`を書いておけば、`-lualatex`は省略できます。

手動でビルドする場合は、次の順番でコンパイルします。

```console
$ lualatex ファイル名.tex
$ bibtex ファイル名
$ lualatex ファイル名.tex
$ lualatex ファイル名.tex
```

`bibtex`で参考文献のデータを作成したあと、`lualatex`を2回実行すると参照が反映されます。

## 表示形式したい（`\bibliographystyle`）

```latex
\bibliographystyle{plain}
```

`\bibliographystyle`コマンドで、表示形式を変更できます。
表示形式は`スタイル名.bst`で定義されています。

```console
$ kpsewhich plain.bst
/path/to/texmf-dist/bibtex/bst/base/plain.bst
```

[kpsewhich](./latex-kpsewhich.md)で`スタイル名.bst`を検索してパスを確認できます。
表示される内容は、このファイルを開いて確認すると（なんとなく）分かります。

:::{caution}

```latex
! Package biblatex Error:
 '\bibliographystyle' invalid
 for 'biblatex'.
```

`\bibliographystyle`コマンドは
[biblatexパッケージ](./latex-biblatex.md)と一緒には使えません。

:::

## biblatexに切り替えたい（`biblatex`）

```latex
\usepackage[backend=bibtex]{biblatex}
```

`biblatex`の`backend=bibtex`を使えば、`bibtex`を引き続き利用しながら`biblatex`の機能を使えます。
`biblatex`で参考文献を出力する方法は[biblatex](./latex-biblatex.md)を参照してください。
