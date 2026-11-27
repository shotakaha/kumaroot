# 型名したい（`Symbol.prototype.toStringTag`）

```ts
class PublicFrame {
    get [Symbol.toStringTag](): string {
        return "PublicFrame";
    }
}

const frame = new PublicFrame(...);
Object.prototype.toString.call(frame);  // -> "[object PublicFrame]"
```

`Symbol.prototype.toStringTag`で型名を定義できます。
自作クラスの`get`アクセサーに`Symbol.toStringTag`を作成し、クラス名を文字列で返すようにすると便利です。

:::{seealso}

- [](./gas-class.md)
- [](./gas-instanceof.md)

:::
