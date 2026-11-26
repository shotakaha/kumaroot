# クラスしたい（`class`）

```ts
class PublicFrame {
  readonly name: string = "PublicFrame";
  data: Record<string, unknown[]>;

  // 初期化メソッド（コンストラクター）
  constructor(data: Record<string, unknown[]>) {
    this.data = data;
  }

  // ヘッダー（カラム名）
  get headers(): string[] {
    return Object.keys(this.data);
  }

  // データの数
  get length(): number {
    return Object.values(this.data)[0]?.length ?? 0;
  }

  // クラスの名前
  get [Symbol.toStringTag](): string {
    return this.name;
  }
}

// PublicFrameクラスの使い方
const columns = { name: ["Alice", "Bob"], age: [25, 30] };
const frame = new PublicFrame(columns);
frame.headers;    // -> ["name", "age"]
frame.length;     // -> 2
Object.prototype.toString.call(frame);  // -> "[object PublicFrame]"
```

クラス（`class`）は、データ（＝プロパティ）と処理（＝メソッド）をひとまとめにする仕組みです。
クラスという設計図をもとに`new`で実物（＝インスタンス）を作成します。

:::{note}

このページで使う`PublicFrame`クラスは、GASでデータフレーム操作するためのクラスを想定しています。
Googleシートから`getValues()`で取得したデータは2次元配列になります。
このデータ処理を便利にしたいと思って開発を始めた[gaslamp](https://gaslamp.readthedocs.io/en/latest/)というライブラリを参考にしています。

:::

:::{caution}

このページのサンプルコードはTypeScriptで書いています。

:::

## 初期化したい（`constructor`）

```ts
class PublicFrame {
  data: Record<string, unknown[]>;

  constructor(data: Record<string, unknown[]>) {
    this.data = data;
  }
}

const columns = { name: ["Alice", "Bob"], age: [25, 30] };
const frame = new PublicFrame(columns);
```

`constructor`は、クラスのインスタンスを初期化するときに呼ばれる特殊な関数です。
このサンプルでは`Record<string, unknown[]>`型の引数を受け取り、`this.data`に格納します。

## プロパティしたい

```ts
class PublicFrame {
  data: Record<string, unknown[]>;
  readonly name: string = "PublicFrame";
}

const columns = { name: ["Alice", "Bob"], age: [25, 30] };
const frame = new PublicFrame(columns);
frame.data;  // -> { name: ["Alice", "Bob"], age: [25, 30] }
frame.name;  // -> "PublicFrame"

// readonlyなプロパティは再代入禁止
frame.name = "OtherFrame";  // エラー
```

プロパティは、クラスの中で定義する変数です。
`frame.data`のように、インスタンスからアクセスできます。
`readonly`をつけると再代入できなくなります。

:::{caution}

```ts
class SomeClass {
  readonly array: number[] = [1, 2, 3];
}

const instance = new SomeClass();
instance.array;  // [1, 2, 3]
instance.array = [4, 5];  // エラー：readonlyなので再代入できない
instance.array.push([4, 5]);  // OK：配列の中身は変更できる
```

`readonly`は再代入禁止（別の値を代入できない）だけで、書き換え禁止（配列の中身を変更できない）わけではありません。

:::

## メソッドしたい

```ts
class PublicFrame {
  // ...
  select(headers: string[]): PublicFrame {
    const result: Record<string, unknown[]> = {};
    for (const h of headers) {
      // 存在しないカラム名を指定した場合はエラー
      if (!(h in this.data)) {
        throw new Error(`PublicFrame.select: column "${h}" does not exist`);
      }
      // 配列をコピー
      result[h] = [...this.data[h]];
    }
    // 新しいインスタンスを作成
    return new PublicFrame(result);
  }
}

const columns = { name: ["Alice", "Bob"], age: [25, 30] };
const frame = new PublicFrame(columns);
const names = frame.select(["name"]);  // 指定した列だけを持つ新しいPublicFrame
frame.select(["missing"]);             // -> Error: PublicFrame.select: column "missing" does not exist
```

メソッドは、クラスのインスタンスが実行できる処理です。
クラス定義の中に通常の関数を書けばOKです。

このサンプルでは、データの列（カラム名）を指定して、列データを取り出す`select`メソッドを定義しています。
返り値は新しい`PublicFrame`のインスタンスとしています。
存在しない列名を指定したときは、`throw`でエラーを投げて、早めに気づけるようにしています。
`this`でインスタンス自身のプロパティにアクセスできます。

:::{hint}

元のインスタンスを書き換えず**新しいインスタンスを返す**ような設計を**イミュータブル**な設計と呼びます。
気づかないうちに元のデータを書き換えてしまうことが防げるので、データ処理を連鎖させやすくなります。

また、列の配列も`[...this.data[h]]`でコピーしています。
コピーしないと、新しいインスタンスと元のインスタンスが配列を共有してしまうためです。

:::

## getterしたい（`get`）

```ts
class PublicFrame {
  // ...
  get headers(): string[] {
    return Object.keys(this.data);
  }

  get length(): number {
    return Object.values(this.data)[0]?.length ?? 0;
  }
}

const columns = { name: ["Alice", "Bob"], age: [25, 30] };
const frame = new PublicFrame(columns);
frame.headers;  // -> ["name", "age"]（メソッドだが () は不要）
frame.length;   // -> 2
```

`get`を付けたメソッドは、プロパティのように`()`なしでアクセスできます。
「保持しているデータから毎回計算して返す値」を、
あたかも普通のプロパティであるかのように見せたいときに使います。

## toStringTagしたい（`Symbol.toStringTag`）

```ts
class PublicFrame {
  // ...
  get [Symbol.toStringTag](): string {
    return "PublicFrame";
  }
}

const columns = { name: ["Alice", "Bob"], age: [25, 30] };
const frame = new PublicFrame(columns);
Object.prototype.toString.call(frame);  // -> "[object PublicFrame]"
```

`Symbol.toStringTag`というキーを持つgetterを定義すると、
`Object.prototype.toString.call()`の結果にその文字列が使われます。
`Symbol`は、プロパティのキーとして使える特別な値です。
`Symbol.toStringTag`は、JavaScriptが決めている特別なキーです。
`Object.prototype.toString.call()`は、値の型名を調べるための標準的な関数です。

`instanceof`ではクラスの判定が難しい場合（別のモジュールから読み込んだ場合など）でも、
この文字列でクラスを判定できます。

:::{note}

GASのライブラリーをまたぐと、`instanceof`では型を正しく判定できないことがあります。
そのため`Object.prototype.toString.call()`で型の名前を確認する方法を使います。

:::

## readonlyしたい（`readonly`）

```ts
class PublicFrame {
  readonly data: Record<string, unknown[]>;

  constructor(data: Record<string, unknown[]>) {
    this.data = data;  // OK：コンストラクターでは代入できる
  }
}

const columns = { name: ["Alice", "Bob"], age: [25, 30] };
const otherColumns = { name: ["Carol"], age: [40] };
const frame = new PublicFrame(columns);
frame.data = otherColumns;  // エラー：readonlyなので再代入できない
```

`readonly`を付けたプロパティは、コンストラクター以外で再代入できなくなります。
前の「メンバー変数したい」の例では`frame.data = {}`が書けましたが、`readonly`を付けると書けなくなります。

ただし、`readonly`が禁止するのは「別の値を代入すること」だけです。
配列の中身（例：`frame.data.name.push(...)`）は変えられるので、
完全に変更できないようにしたい場合は、コピーを返すなどの工夫が必要です。

## privateしたい（`private`）

```ts
class PrivateFrame {
  private readonly data: Record<string, unknown[]>;

  constructor(data: Record<string, unknown[]>) {
    this.data = data;
  }

  private hasColumn(name: string): boolean {
    return name in this.data;
  }

  select(headers: string[]): PrivateFrame {
    const result: Record<string, unknown[]> = {};
    for (const h of headers) {
      if (!this.hasColumn(h)) {
        throw new Error(`PrivateFrame.select: column "${h}" does not exist`);
      }
      result[h] = [...this.data[h]];
    }
    return new PrivateFrame(result);
  }

  get headers(): string[] {
    return Object.keys(this.data);
  }

  get length(): number {
    return Object.values(this.data)[0]?.length ?? 0;
  }
}

const columns = { name: ["Alice", "Bob"], age: [25, 30] };
const frame = new PrivateFrame(columns);
frame.headers;            // -> ["name", "age"]
frame.data;               // エラー：privateなので外から読めない
frame.hasColumn("name");  // エラー：privateメソッドも外から呼べない
```

`private`を付けたプロパティやメソッドは、クラスの外から直接アクセスできません。
内部で保持しているデータや、外から呼ばれたくない補助メソッドに使います。
上の例では、`hasColumn`を`select`の中だけで使っています。

`readonly`と組み合わせた`private readonly`にすると、外からのアクセスも再代入も防げます。

:::{hint}

TypeScriptの`private`はコンパイル時のチェックであり、実行時には強制されません。
本当に実行時にもアクセスを禁止したい場合は、
`#data`のようなJavaScript標準の[プライベートフィールド](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Classes/Private_properties)を使います。

:::

## protectedしたい（`protected`）

```ts
class ProtectedFrame {
  protected readonly data: Record<string, unknown[]>;

  constructor(data: Record<string, unknown[]>) {
    this.data = data;
  }
}

class ChildFrame extends ProtectedFrame {
  get firstHeader(): string | undefined {
    return Object.keys(this.data)[0];  // OK：継承先のクラスからはアクセスできる
  }
}

const columns = { name: ["Alice", "Bob"], age: [25, 30] };
const frame = new ChildFrame(columns);
frame.firstHeader;  // -> "name"
frame.data;         // エラー：protectedなので外から読めない
```

`protected`を付けたプロパティやメソッドは、そのクラスの中と、継承先のクラスの中からアクセスできます。
継承先のクラスは、`extends`で既存のクラスを引き継いで作ります。
`private`と違って、継承先のクラスからは使えます。
クラスの外からは、`private`と同じくアクセスできません。

## staticしたい（`static`）

```ts
class StaticFrame {
  private readonly data: Record<string, unknown[]>;

  private constructor(data: Record<string, unknown[]>) {
    this.data = data;
  }

  static fromColumns(columns: Record<string, unknown[]>): StaticFrame {
    const lengths = new Set(Object.values(columns).map((col) => col.length));
    if (lengths.size > 1) {
      throw new Error("StaticFrame.fromColumns: all columns must have the same length");
    }
    return new StaticFrame(columns);
  }

  get headers(): string[] {
    return Object.keys(this.data);
  }

  get length(): number {
    return Object.values(this.data)[0]?.length ?? 0;
  }
}

const columns = { name: ["Alice", "Bob"], age: [25, 30] };
const invalidColumns = { name: ["Alice"], age: [25, 30] };
const frame = StaticFrame.fromColumns(columns);        // OK
frame.headers;                                          // -> ["name", "age"]
const frame2 = new StaticFrame(columns);                // エラー：コンストラクターがprivate
StaticFrame.fromColumns(invalidColumns);                // エラー：列の長さが違う
```

`static`を付けたメソッドは、インスタンスではなくクラスに属します。
そのため、`StaticFrame.fromColumns(...)`のように、`new`を使わずにクラス名から呼び出せます。

`constructor`に`private`（もしくは`protected`）を付けると、
クラスの外から`new クラス名(...)`で直接インスタンス化できなくなります。
代わりに`static`な**ファクトリーメソッド**（ここでは`fromColumns`）を用意して、
そこから間接的にインスタンスを作らせます。
継承先のクラスからも使わせたい場合は、`private`の代わりに`protected`を付けます。

入力の形式ごとに`fromArrays`・`fromRows`・`fromColumns`のような複数のファクトリーメソッドを用意すると、
それぞれの名前で「何を渡せばよいか」が分かりやすくなります。

また、ファクトリーメソッドを追加するだけで、新しい入力形式に簡単に対応できます。
さらに、ファクトリーメソッドの中で入力値をチェックすれば、
インスタンスを作る前に不正な入力を見つけて、エラーにできます。
上の例では、列の長さがそろっていない入力を`throw`で弾いています。

## prototypeしたい（`prototype`）

```js
function ProtoFrame(data) {
  this.data = data;
}

ProtoFrame.fromColumns = function (columns) {
  return new ProtoFrame(columns);
};

ProtoFrame.prototype.select = function (headers) {
  var result = {};
  for (var i = 0; i < headers.length; i++) {
    var h = headers[i];
    if (!(h in this.data)) {
      throw new Error('ProtoFrame.select: column "' + h + '" does not exist');
    }
    result[h] = this.data[h].slice();
  }
  return new ProtoFrame(result);
};

var columns = { name: ["Alice", "Bob"], age: [25, 30] };
var frame = ProtoFrame.fromColumns(columns);
frame.select(["name"]);  // 指定した列だけを持つ新しいProtoFrame
```

もともとJavaScriptには「クラス」を作る機能がなく、
`prototype`という機能を使って「クラスのような」実装をしていました。
これから新しく作成するスクリプトでは、この書き方を真似する必要はありません。

`function`自体がコンストラクターの役割を持ち、
`関数名.prototype.メソッド名 = function() {...}`の形でメソッドを追加します。
`static`に相当するものは、関数オブジェクト自体にプロパティを生やして表現します（`ProtoFrame.fromColumns = ...`）。
`private`のようなアクセス制御の仕組みはないため、`this.data`は常に外部から書き換え可能です。

## リファレンス

- [Classes - JavaScript | MDN](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Classes)
- [Private properties - JavaScript | MDN](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Classes/Private_properties)
