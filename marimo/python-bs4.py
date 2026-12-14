import marimo

__generated_with = "0.26.1"
app = marimo.App()


@app.cell
def _():
    import requests
    from bs4 import BeautifulSoup

    return BeautifulSoup, requests


@app.cell
def _(BeautifulSoup, requests):
    url = "https://kumaroot.readthedocs.io/ja/latest/"
    html = requests.get(url)
    soup = BeautifulSoup(html.content)
    return (soup,)


@app.cell
def _(soup):
    soup.head


if __name__ == "__main__":
    app.run()
