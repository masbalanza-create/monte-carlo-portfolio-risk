import yfinance as yf

tickers = ["AAPL", "JPM", "XOM", "KO"]

datos = yf.download(
    tickers=tickers,
    period="2y",
    interval="1d",
    auto_adjust=True,
    progress=False,
    multi_level_index=False,
)

precios = datos["Close"]

print("Primeras filas:")
print(precios.head())

print("\nÚltimas filas:")
print(precios.tail())

print("\nTamaño de la tabla (filas, columnas):")
print(precios.shape)

print("\nDatos que faltan por acción:")
print(precios.isna().sum())

precios.to_csv("precios.csv")
print("\nGuardé los precios en precios.csv")

