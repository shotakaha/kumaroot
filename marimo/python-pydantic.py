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
    # データクラスしたい（`pydantic`）

    - https://docs.pydantic.dev/latest/
    """)


@app.cell
def _():
    from pydantic import BaseModel

    class UserSettings(BaseModel):
        settings: str
        """（位置引数）"""

        drive: str = ""
        """（オプション）"""

    us = UserSettings(settings="設定ファイル名")
    us
    return BaseModel, us


@app.cell
def _(us):
    us.model_dump()


@app.cell
def _(us):
    us.model_dump_json()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## ``pd.DataFrame``したい

    - ``pd.DataFrame``はPydanticが標準で利用できる型ではない
    - モデルの設定の変更が必要
    - ``arbitrary_types_allowed=True``すると、該当のフィールドでバリデーションが効かなくなる
    """)


@app.cell
def _(BaseModel):
    from pydantic import ConfigDict
    import pandas as pd

    class UserSettings_1(BaseModel):
        model_config = ConfigDict(arbitrary_types_allowed=True)
        settings: str
        "（位置引数）"
        drive: str = ""
        "（オプション）"
        data: pd.DataFrame = pd.DataFrame()

    us_1 = UserSettings_1(settings="設定ファイル名")
    us_1.model_dump()
    return pd, us_1


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ``model_dump()``でシリアライズできる
    """)


@app.cell
def _(us_1):
    us_1.drive = 1
    us_1.model_dump()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - ``model_dump_json()``はできない
    - ``PydanticSerializationError: Unable to serialize unknown type: <class 'pandas.core.frame.DataFrame'>``
    """)


@app.cell
def _():
    # us.model_dump_json()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## カスタムバリデーターしたい

    - ``pd.DataFrame``に対するバリデーションを自分で定義できる
    """)


@app.cell
def _(BaseModel, pd):
    from pydantic import field_validator
    from typing import Any

    class UserSettings_2(BaseModel):
        settings: str
        drive: str
        data: Any = pd.DataFrame({"timestamp": []})

        @field_validator("data")
        def check_dataframe(cls, field_value):
            if not isinstance(field_value, pd.DataFrame):
                raise ValueError("data must be a pandas.DataFrame")
            required_columns = ["timestamp"]
            if not all((col in field_value.columns for col in required_columns)):
                raise ValueError(
                    f"DataFrame must contain the following columns: {required_columns}"
                )
            return field_value

    return (UserSettings_2,)


@app.cell
def _(UserSettings_2):
    # us = UserSettings(settings="設定ファイル名", drive=".", data=pd.DataFrame({"time": []}))
    us_2 = UserSettings_2(settings="設定ファイル名", drive=".")
    return (us_2,)


@app.cell
def _(us_2):
    us_2.model_dump()


@app.cell
def _():
    # us.model_dump_json()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 設定ファイルしたい

    - TOML形式の設定ファイル
    - ``tomllib``で読み込み辞書型に変換
    - ``**dict``で展開して、クラスを初期化
    """)


@app.cell
def _(BaseModel):
    import tomllib

    class UserSettings_3(BaseModel):
        device: str
        baudrate: int

    settings_str = '\ndevice="/dev/ttyUSB0"\nbaudrate=1000\n'
    _sd = tomllib.loads(settings_str)
    UserSettings_3(**_sd)
    return (tomllib,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    階層構造（セクション）を持つ設定
    """)


@app.cell
def _(BaseModel, tomllib):
    import datetime

    class UserSettings_4(BaseModel):
        string: str
        integer: int
        number: float
        boolean: bool
        local_datetime: datetime.datetime
        local_date: datetime.date
        local_time: datetime.time
        array: list
        table: dict
        inline_table: dict
        array_table: list

    settings_string = '\n[basic]\nstring = "str"\ninteger = 10\nnumber = 100.0\nboolean = true\n\n[datetime]\nlocal_datetime = "2024-08-28 12:34:56"\nlocal_date = "2024-08-28"\nlocal_time = "12:34:56"\n\n[arrays]\narray = ["array1", "array2", 0]\ninline_table = { k1 = "v1", k2 = "v2" }\n[arrays.table]\nk1 = "v1"\nk2 = 10\n\n[[arrays.array_table]]\nkey = "key1"\nvalue = "value1"\n\n[[arrays.array_table]]\nkey = "key2"\nvalue = "value2"\n'
    _sd = tomllib.loads(settings_string)
    args = {**_sd.get("basic", {}), **_sd.get("datetime", {}), **_sd.get("arrays", {})}
    UserSettings_4(**args)


if __name__ == "__main__":
    app.run()
