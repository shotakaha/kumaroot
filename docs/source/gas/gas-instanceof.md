# 型を比較したい（`instanceof`）

```ts
const frame = new PublicFrame(...);

if (frame instanceof PublicFrame) {
  // frameがPublicFrameクラスの場合の処理
} else if (frame instanceof PrivateFrame) {
  // frameはPrivateFrameクラスの場合の処理
}
```

`instanceof`演算子で、オブジェクトが特定のクラスのインスタンスかどうかを判定できます。
継承されたクラスも判定対象となるため、親クラスのインスタンスかどうかも判定できます。

:::{caution}

`instanceof クラス`の結果は`true`か`false`のブール値です。
クラス名を取得したり、文字列で比較したりすることはできません。

:::
