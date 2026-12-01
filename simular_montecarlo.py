import numpy as np
import pandas as pd

NUM_SIMULACIONES = 10_000
DIAS_HORIZONTE = 21
SEMILLA = 42

rendimientos_df = pd.read_csv(
    "rendimientos.csv",
    index_col=0,
    parse_dates=True,
)

rendimientos = rendimientos_df.to_numpy()

if not np.isfinite(rendimientos).all():
    raise ValueError("Hay rendimientos no finitos en los datos.")

numero_activos = rendimientos.shape[1]
pesos = np.full(numero_activos, 1 / numero_activos)

media_diaria = rendimientos.mean(axis=0)
covarianza_diaria = np.cov(rendimientos, rowvar=False)

matriz_cholesky = np.linalg.cholesky(covarianza_diaria)

generador = np.random.default_rng(SEMILLA)

variaciones_independientes = generador.standard_normal(
    size=(NUM_SIMULACIONES, DIAS_HORIZONTE, numero_activos)
)

variaciones_correlacionadas = variaciones_independientes @ matriz_cholesky.T

rendimientos_simulados = media_diaria + variaciones_correlacionadas

rendimientos_cartera_diarios = (
    rendimientos_simulados * pesos
).sum(axis=2)

rendimientos_mensuales = (
    np.prod(1 + rendimientos_cartera_diarios, axis=1) - 1
)

print("Forma de la matriz de resultados:")
print(rendimientos_mensuales.shape)

print("\nPrimeros cinco rendimientos mensuales simulados (%):")
print((rendimientos_mensuales[:5] * 100).round(2))

print(
    "\nRendimiento mensual medio de las simulaciones (%): "
    f"{rendimientos_mensuales.mean() * 100:.2f}"
)

percentil_5 = np.quantile(rendimientos_mensuales, 0.05)

var_95 = -percentil_5

peores_5_por_ciento = rendimientos_mensuales[
    rendimientos_mensuales <= percentil_5
]

es_95 = -peores_5_por_ciento.mean()

print(f"\nVaR al 95%: {var_95 * 100:.2f}%")
print(f"ES al 95%:  {es_95 * 100:.2f}%")


volatilidades_diarias = rendimientos.std(axis=0, ddof=1)
correlacion_estres = np.corrcoef(rendimientos, rowvar=False)

for i in range(numero_activos):
    for j in range(i + 1, numero_activos):
        correlacion_estres[i, j] = min(
            correlacion_estres[i, j] + 0.20,
            0.99,
        )
        correlacion_estres[j, i] = correlacion_estres[i, j]

valores_propios = np.linalg.eigvalsh(correlacion_estres)

if np.any(valores_propios <= 0):
    raise ValueError("La matriz de correlación estresada no es válida.")

covarianza_estres = (
    correlacion_estres
    * np.outer(volatilidades_diarias, volatilidades_diarias)
)

cholesky_estres = np.linalg.cholesky(covarianza_estres)

variaciones_estres = variaciones_independientes @ cholesky_estres.T

rendimientos_estres = media_diaria + variaciones_estres

rendimientos_cartera_estres = (
    rendimientos_estres * pesos
).sum(axis=2)

rendimientos_mensuales_estres = (
    np.prod(1 + rendimientos_cartera_estres, axis=1) - 1
)

percentil_5_estres = np.quantile(rendimientos_mensuales_estres, 0.05)
var_95_estres = -percentil_5_estres

peores_5_por_ciento_estres = rendimientos_mensuales_estres[
    rendimientos_mensuales_estres <= percentil_5_estres
]

es_95_estres = -peores_5_por_ciento_estres.mean()

print("\nEscenario con correlaciones aumentadas:")
print(f"VaR al 95%: {var_95_estres * 100:.2f}%")
print(f"ES al 95%:  {es_95_estres * 100:.2f}%")
print(
    f"Cambio del VaR: "
    f"{(var_95_estres - var_95) * 100:+.2f} puntos porcentuales"
)


import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

rendimientos_base_pct = rendimientos_mensuales * 100
rendimientos_estres_pct = rendimientos_mensuales_estres * 100

todos_los_resultados = np.concatenate(
    [rendimientos_base_pct, rendimientos_estres_pct]
)

limite_izquierdo = todos_los_resultados.min()
limite_derecho = todos_los_resultados.max()
intervalos = np.linspace(limite_izquierdo, limite_derecho, 81)

azul = "#55C2FF"
coral = "#FF8A70"
fondo = "#0B1220"
panel = "#111B2E"
texto = "#E6EDF7"

fig, ax = plt.subplots(figsize=(12, 7))
fig.patch.set_facecolor(fondo)
ax.set_facecolor(panel)

ax.axvspan(
    limite_izquierdo,
    percentil_5 * 100,
    color=azul,
    alpha=0.07,
)

ax.axvspan(
    limite_izquierdo,
    percentil_5_estres * 100,
    color=coral,
    alpha=0.09,
)

ax.hist(
    rendimientos_base_pct,
    bins=intervalos,
    density=True,
    histtype="stepfilled",
    color=azul,
    alpha=0.16,
)

ax.hist(
    rendimientos_base_pct,
    bins=intervalos,
    density=True,
    histtype="step",
    linewidth=2.4,
    color=azul,
    label="Escenario base",
)

ax.hist(
    rendimientos_estres_pct,
    bins=intervalos,
    density=True,
    histtype="stepfilled",
    color=coral,
    alpha=0.13,
)

ax.hist(
    rendimientos_estres_pct,
    bins=intervalos,
    density=True,
    histtype="step",
    linewidth=2.4,
    color=coral,
    label="Correlación +0,20",
)

ax.axvline(
    0,
    color=texto,
    linestyle=":",
    linewidth=1.5,
    label="Rendimiento 0 %",
)

ax.axvline(
    percentil_5 * 100,
    color=azul,
    linestyle="--",
    linewidth=2,
    label=f"VaR base: {var_95:.2%}",
)

ax.axvline(
    percentil_5_estres * 100,
    color=coral,
    linestyle="--",
    linewidth=2,
    label=f"VaR estresado: {var_95_estres:.2%}",
)

ax.set_title(
    "Distribución del riesgo de cartera",
    loc="left",
    color=texto,
    fontsize=18,
    fontweight="bold",
    pad=16,
)

ax.set_xlabel("Rendimiento de la cartera a 21 sesiones", color=texto)
ax.set_ylabel("Densidad de escenarios", color=texto)
ax.xaxis.set_major_formatter(
    FuncFormatter(lambda valor, posicion: f"{valor:.0f}%")
)

ax.grid(axis="y", color="#526079", alpha=0.25)
ax.tick_params(colors="#CBD5E1")

for borde in ax.spines.values():
    borde.set_color("#34425B")

resumen = (
    f"BASE     VaR {var_95:.2%}  ·  ES {es_95:.2%}\n"
    f"ESTRÉS  VaR {var_95_estres:.2%}  ·  ES {es_95_estres:.2%}"
)

ax.text(
    0.98,
    0.96,
    resumen,    transform=ax.transAxes,
    ha="right",
    va="top",
    color=texto,
    fontsize=10,
    bbox={
        "boxstyle": "round,pad=0.6",
        "facecolor": fondo,
        "edgecolor": "#34425B",
        "alpha": 0.95,
    },
)

ax.legend(
    loc="upper left",
    frameon=False,
    labelcolor=texto,
)

fig.text(
    0.01,
    0.01,
    "10.000 simulaciones · 21 sesiones · 25 % por activo · "
    "modelo paramétrico con datos históricos",
    color="#94A3B8",
    fontsize=9,
)


fig.savefig(
    "montecarlo_riesgo.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor(),
)

plt.close(fig)

print("\nGráfico guardado en montecarlo_riesgo.png")

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# Reconstruimos la evolución histórica de una cartera al 25 % por activo
precios_df = pd.read_csv("precios.csv", index_col=0, parse_dates=True)
rendimientos_historicos = precios_df.pct_change(fill_method=None).dropna()

pesos_historicos = pd.Series(
    pesos,
    index=rendimientos_historicos.columns,
)

rendimiento_historico_cartera = (
    rendimientos_historicos * pesos_historicos
).sum(axis=1).to_numpy()

indice_historico = np.concatenate(
    ([100.0], 100 * np.cumprod(1 + rendimiento_historico_cartera))
)

# Cada trayectoria empieza donde acaba la serie histórica
valor_actual = indice_historico[-1]

trayectorias_base = valor_actual * np.column_stack(
    [
        np.ones(NUM_SIMULACIONES),
        np.cumprod(1 + rendimientos_cartera_diarios, axis=1),
    ]
)

trayectorias_estres = valor_actual * np.column_stack(
    [
        np.ones(NUM_SIMULACIONES),
        np.cumprod(1 + rendimientos_cartera_estres, axis=1),
    ]
)

# Bandas de percentiles calculadas con los 10.000 escenarios
percentiles_base = np.quantile(
    trayectorias_base,
    [0.05, 0.25, 0.50, 0.75, 0.95],
    axis=0,
)

percentiles_estres = np.quantile(
    trayectorias_estres,
    [0.05, 0.25, 0.50, 0.75, 0.95],
    axis=0,
)

# Eje horizontal por sesiones: evita inventar fechas de mercado futuras
x_historico = np.arange(len(indice_historico))
x_futuro = np.arange(
    len(indice_historico) - 1,
    len(indice_historico) + DIAS_HORIZONTE,
)

fondo = "#0B1220"
panel = "#111B2E"
blanco = "#E6EDF7"
azul = "#55C2FF"
coral = "#FF8A70"

fig, ax = plt.subplots(figsize=(15, 8))
fig.patch.set_facecolor(fondo)
ax.set_facecolor(panel)

# Bandas exteriores: contienen el 90 % central de los escenarios
ax.fill_between(
    x_futuro,
    percentiles_estres[0],
    percentiles_estres[4],
    color=coral,
    alpha=0.10,
    label="Estrés · percentiles 5–95",
)

ax.fill_between(
    x_futuro,
    percentiles_base[0],
    percentiles_base[4],
    color=azul,
    alpha=0.12,
    label="Base · percentiles 5–95",
)

# Bandas interiores: contienen el 50 % central
ax.fill_between(
    x_futuro,
    percentiles_estres[1],
    percentiles_estres[3],
    color=coral,
    alpha=0.13,
    label="Estrés · percentiles 25–75",
)

ax.fill_between(
    x_futuro,
    percentiles_base[1],
    percentiles_base[3],
    color=azul,
    alpha=0.20,
    label="Base · percentiles 25–75",
)

# Mostramos 80 caminos de cada escenario; las bandas usan los 10.000
muestra = np.random.default_rng(17).choice(
    NUM_SIMULACIONES,
    size=80,
    replace=False,
)

for i in muestra:
    ax.plot(x_futuro, trayectorias_base[i], color=azul, alpha=0.10, linewidth=0.7)
    ax.plot(x_futuro, trayectorias_estres[i], color=coral, alpha=0.08, linewidth=0.7)

# Medianas y evolución observada
ax.plot(
    x_futuro,
    percentiles_base[2],
    color=azul,
    linewidth=2.5,
    label="Mediana base",
)

ax.plot(
    x_futuro,
    percentiles_estres[2],
    color=coral,
    linewidth=2.5,
    linestyle="--",
    label="Mediana estresada",
)

ax.plot(
    x_historico,
    indice_historico,
    color=blanco,
    linewidth=2.2,
    label="Cartera histórica · inicio = 100",
    zorder=5,
)

ax.axvline(
    x_historico[-1],
    color=blanco,
    linestyle=":",
    linewidth=1.5,
    alpha=0.8,
)

# Etiquetas del eje: fechas históricas y sesiones futuras
ticks_historicos = np.linspace(
    0,
    len(indice_historico) - 1,
    6,
    dtype=int,
)

ticks_futuros = np.array(
    [
        len(indice_historico) - 1 + 5,
        len(indice_historico) - 1 + 10,
        len(indice_historico) - 1 + 15,
        len(indice_historico) - 1 + 21,
    ]
)

etiquetas_historicas = [
    precios_df.index[i].strftime("%b %y")
    for i in ticks_historicos
]

posiciones = np.concatenate([ticks_historicos, ticks_futuros])
etiquetas = etiquetas_historicas + ["S+5", "S+10", "S+15", "S+21"]

ax.set_xticks(posiciones)
ax.set_xticklabels(etiquetas)

ax.set_title(
    "Monte Carlo · Trayectorias posibles de la cartera",
    loc="left",
    color=blanco,
    fontsize=19,
    fontweight="bold",
    pad=18,
)

ax.set_ylabel("Índice de cartera · inicio = 100", color=blanco)
ax.set_xlabel("Historia observada  →  sesiones simuladas", color=blanco)

ax.yaxis.set_major_formatter(
    FuncFormatter(lambda valor, posicion: f"{valor:.0f}")
)

ax.tick_params(colors="#CBD5E1")
ax.grid(color="#526079", alpha=0.22, linewidth=0.8)

for borde in ax.spines.values():
    borde.set_color("#34425B")

resumen = (
    f"10.000 escenarios · 80 trayectorias visibles por escenario\n"
    f"BASE     VaR {var_95:.2%} · ES {es_95:.2%}\n"
    f"ESTRÉS  VaR {var_95_estres:.2%} · ES {es_95_estres:.2%}"
)

ax.text(
    0.99,
    0.98,
    resumen,
    transform=ax.transAxes,
    ha="right",
    va="top",
    color=blanco,
    fontsize=10,
    bbox={
        "boxstyle": "round,pad=0.65",
        "facecolor": fondo,
        "edgecolor": "#34425B",
        "alpha": 0.96,
    },
)

ax.legend(
    loc="upper left",
    ncol=2,
    frameon=False,
    labelcolor=blanco,
    fontsize=9,
)

fig.text(
    0.01,
    0.01,
    "Bandas calculadas sobre los 10.000 escenarios. "
    "Las líneas finas muestran una selección de trayectorias.",
    color="#94A3B8",
    fontsize=9,
)

hoy = x_historico[-1]
fin = x_futuro[-1]

ax.set_xlim(hoy - 21, fin)

posiciones = [
    hoy - 21,
    hoy - 14,
    hoy - 7,
    hoy,
    hoy + 7,
    hoy + 14,
    hoy + 21,
]

etiquetas = [
    precios_df.index[hoy - 21].strftime("%d %b"),
    precios_df.index[hoy - 14].strftime("%d %b"),
    precios_df.index[hoy - 7].strftime("%d %b"),
    "HOY\nINICIO",
    "S+7",
    "S+14",
    "S+21",
]

ax.set_xticks(posiciones)
ax.set_xticklabels(etiquetas)

ax.axvspan(hoy, fin, color="#243B5A", alpha=0.12, zorder=0)

fig.savefig(
    "montecarlo_abanico_zoom.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor(),
)

plt.close(fig)

print("\nGráfico de trayectorias guardado en montecarlo_abanico.png")
