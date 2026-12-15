# 索引したい（`makeindex`）

```latex
% プリアンブル
\usepackage{makeidx}
\makeindex

\begin{document}

用語\index{用語}

\printindex

\end{document}
```

```console
$ lualatex ファイル名.tex
$ makeindex ファイル名.idx
$ lualatex ファイル名.tex
```

`\index`で項目を記録すると、索引ファイル（`.idx`）が生成されます。
`makeindex`コマンドで`.idx`から索引ファイル（`.ind`）を作成し、
`\printindex`がそれを読み込んで索引を出力します。
索引を反映するには、`makeindex`の実行後にもう一度コンパイルします。

## 自動処理したい（`latexmk`）

```console
$ latexmk ファイル名.tex
```

`latexmk`は`.idx`ファイルを検出すると、自動で`makeindex`を実行します。
そのため、`latexmkrc`に追加の設定は不要です。

## カスタマイズしたい

```unixconfig
$makeindex = "makeindex %O -o %D %S -s スタイル.ist";
```

`$makeindex`のコマンドをカスタマイズできます。
`%O`（オプション）、`%S`（入力の`.idx`）、`%D`（出力の`.ind`）のプレースホルダーは残しておく必要があります。
省略するとエラーになります。

```unixconfig
$makeindex = "texindy %O -o %D %S";
```

`texindy`（xindy）を使う場合の例です。
日本語の索引を作成するには`-L japanese -C utf8`を付けますが、
日本語のxindyモジュールが入っていない環境では失敗します。
