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
    ---
    title: 位置情報したい（GeoPandas）
    ---

    - [pandas.DataFrameからgeopandas.GeoDataFrameに変換する方法](https://geopandas.org/en/stable/gallery/create_geopandas_from_pandas.html)
    - ``pd.DataFrame``で位置情報を扱う場合、``geopandas.GeoDataFrame``に変換が必要です。
    - ``geopandas.GeoDataFrame``は``pd.DataFrame``のサブクラスです。
    - ``geopandas.points_from_xy(緯度のカラム名、経度のカラム名、高度のカラム名)``を使って、該当カラムを``POINT``オブジェクトに変換します。
    - ``POINT``オブジェクトに変換するときに、空間座標系を指定する必要があります。GPSの場合は``EPSG:4326``（地理座標系）にしておけばよいようです。
    """)


@app.cell
def _():
    from pathlib import Path
    import pandas as pd
    import geopandas as gpd
    import geodatasets
    import hvplot.pandas

    print(f"Pandas: {pd.__version__}")
    print(f"GeoPandas: {gpd.__version__}")
    print(f"GeoDataSets: {geodatasets.__version__}")
    print(f"HvPlot: {hvplot.__version__}")
    return Path, gpd, pd


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    GPSを記録したファイル名を指定します。
    """)


@app.cell
def _(Path):
    read_from = Path("data/phyphox/_GPS_2024-04-21_14-00-07/RawData.csv")
    read_from.exists()
    return (read_from,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    CSVファイルを``pd.DataFrame``として読み込みます。
    """)


@app.cell
def _(pd, read_from):
    names = [
        "time",
        "latitude",  # 緯度
        "longitude",  # 経度
        "altitude",  # 高度
        "altitude_wgs84",  # 高度（地理座標系）
        "speed",
        "direction",
        "distance",
        "horizontal_accuracy",
        "vertical_accuracy",
        "satellites",
    ]

    data = pd.read_csv(read_from, names=names, skiprows=1)
    len(data)
    return (data,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    読み込んだデータフレームを確認します。
    緯度、経度、高度がただの数値として読み込まれていることが分かります。
    このままでも、位置座標としてプロットできます。
    """)


@app.cell
def _(data):
    data.head()


@app.cell
def _(data):
    data.hvplot.scatter(x="time", y="latitude")
    data.hvplot.scatter(x="time", y="longitude")
    data.hvplot.scatter(x="longitude", y="latitude")


@app.cell
def _(data):
    data.hvplot.scatter(x="altitude", y="altitude_wgs84")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    経過時間と移動速度をプロットしてみました。
    速度が0になっている場所は、新幹線が停止した駅です。

    また、ぽつぽつと`370 km/h`に近いピークがありますが、トンネルなどでGPS情報を受信できない状態が続いたあとで、トンネルから抜けた後の地点です。
    """)


@app.cell
def _(data):
    data["speed_kmh"] = data["speed"] * 3.6
    data.hvplot.scatter(x="time", y="speed_kmh", c="altitude")


@app.cell
def _(data):
    data.hvplot.scatter(
        x="time",
        y="latitude",
    )
    data.hvplot.errorbars(x="time", y="latitude", yerr1="horizontal_accuracy")
    data.hvplot.errorbars(
        x="time", y="altitude", yerr1="vertical_accuracy", c="speed_kmh"
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # GeoDataFrameに変換する

    - `GeoDataFrame`には`shapely`オブジェクトが必要
    - `points_from_xy()`を使って経度／緯度のデータを`shapely.Point`オブジェクトのリストに変換する
    - 上で作成したデータを`geometry`に設定する

    ---

    - [geopandas.points_from_xy](https://geopandas.org/en/stable/docs/reference/api/geopandas.points_from_xy.html)
    - [EPSG:4326](https://epsg.io/4326) : WGS84 / 地理座標系（緯度経度） / GPSで利用される座標系
      - European Petroleum Survey Group（現在 International Association of Oil & Gas Producers)
    """)


@app.cell
def _(data, gpd):
    gps = gpd.GeoDataFrame(
        data,
        geometry=gpd.points_from_xy(
            data.longitude, data.latitude, data.altitude, crs="EPSG:4326"
        ),
        crs="EPSG:4326",
    )
    gps
    return (gps,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ``geometry``というカラムが追加されています。
    """)


@app.cell
def _(gps):
    gps.plot()


@app.cell
def _(data):
    data.plot.scatter(x="longitude", y="latitude", c="altitude")


@app.cell
def _(data):
    data.plot.scatter(x="longitude", y="latitude", c="time")


@app.cell
def _(gpd, mo):
    # nybb = geodatasets.get_path("nybb")
    mo.stop(
        True,
        mo.md(
            "geopandas 1.0 で`gpd.datasets`が削除されたため、このセル以降は実行しません。"
        ),
    )
    cities = gpd.datasets.get_path("naturalearth_cities")
    geo = gpd.read_file(cities)
    return (geo,)


@app.cell
def _(geo):
    q = "name == 'Tokyo' or name == 'Kyoto'"
    geo.query(q).plot()


@app.cell
def _(geo):
    geo.hvplot(tiles="EsriTerrain")


@app.cell
def _():
    import cartopy.crs as ccrs

    return (ccrs,)


@app.cell
def _(ccrs, geo):
    geo.hvplot(
        coastline=True,
        projection=ccrs.Geostationary(central_longitude=-30),
        global_extent=True,
    )


@app.cell
def _(gpd, mo):
    mo.stop(
        True,
        mo.md(
            "geopandas 1.0 で`gpd.datasets`が削除されたため、このセルは実行しません。"
        ),
    )
    countries = gpd.read_file(gpd.datasets.get_path("naturalearth_lowres"))
    countries
    return (countries,)


@app.cell
def _(countries):
    countries.value_counts("continent")
    countries.value_counts("name")
    q_1 = "name == 'Japan'"
    return (q_1,)


@app.cell
def _(countries, gps, q_1):
    import matplotlib.pyplot as plt

    fig, axs = plt.subplots()
    countries.query(q_1).plot(ax=axs)
    gps.plot.scatter(x="longitude", y="latitude", c="altitude_wgs84", ax=axs)


if __name__ == "__main__":
    app.run()
