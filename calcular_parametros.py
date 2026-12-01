import numpy as np
import pandas as pd

precios = pd.read_csv(
    "precios.csv",
    index_col=0,
    parse_dates=True,
)

rendimientos = precios.pct_change(fill_method=None).dropna()

media_diaria = rendimientos.mean()
volatilidad_diaria = rendimientos.std()
correlacion = rendimientos.corr()

media_anualizada = media_diaria * 252
volatilidad_anualizada = volatilidad_diaria * np.sqrt(252)

print("Número de rendimientos diarios:")
print(len(rendimientos))

print("\nRendimiento medio diario (%):")
print((media_diaria * 100).round(4))

print("\nVolatilidad diaria (%):")
print((volatilidad_diaria * 100).round(4))

print("\nRendimiento medio anualizado aproximado (%):")
print((media_anualizada * 100).round(2))

print("\nVolatilidad anualizada (%):")
print((volatilidad_anualizada * 100).round(2))

print("\nCorrelación entre acciones:")
print(correlacion.round(2))

rendimientos.to_csv("rendimientos.csv")

pesos = pd.Series(
    {"AAPL": 0.25, "JPM": 0.25, "KO": 0.25, "XOM": 0.25}
)

rendimiento_cartera = (rendimientos * pesos).sum(axis=1)

media_cartera = rendimiento_cartera.mean()
volatilidad_cartera = rendimiento_cartera.std()

print("\nCartera equiponderada:")
print(f"Rendimiento medio diario: {media_cartera * 100:.4f}%")
print(f"Volatilidad diaria: {volatilidad_cartera * 100:.4f}%")
print(f"Volatilidad anualizada: {volatilidad_cartera * np.sqrt(252) * 100:.2f}%")
