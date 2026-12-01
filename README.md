# Monte Carlo Portfolio Risk Simulation

**English version** · [Versión en español](#simulación-monte-carlo-del-riesgo-de-cartera)

## Objective

An educational quantitative-finance project that estimates the short-horizon risk of an equally weighted stock portfolio. It uses historical returns and their dependence to simulate 10,000 possible portfolio outcomes over 21 trading sessions, then reports Value at Risk (VaR) and Expected Shortfall (ES). A stressed scenario raises the modeled correlation by 0.20 to illustrate how weaker diversification can increase losses.

The simulation describes outcomes under its assumptions. It does not predict the market, guarantee a maximum loss, place orders, or provide investment advice.

## Research process

1. **Prepare the portfolio history.** Use daily historical prices to calculate asset returns and build the observed portfolio series. The chart shown for this project uses four equally weighted assets (25% each) and indexes the historical portfolio to 100 at the start.
2. **Estimate the inputs.** Estimate each asset's average return and volatility and the correlation matrix from historical returns.
3. **Generate correlated scenarios.** Draw random returns for 10,000 scenarios and preserve the estimated dependence between assets. The project specification calls for Cholesky decomposition to impose the correlation structure on the random draws.
4. **Aggregate portfolio returns.** Apply the 25% portfolio weights and compound returns over 21 trading sessions.
5. **Measure the downside.** Calculate the 5th-percentile loss as 95% VaR and the average loss in the worst 5% of scenarios as 95% ES.
6. **Run the correlation stress.** Repeat the simulation with the correlation stress shown in the chart and compare the resulting risk measures with the base case.

## Method and interpretation

- **VaR at 95%** is the loss threshold at the 5th percentile of simulated returns. Under the model, 5% of scenarios have a worse outcome; VaR does not describe how severe those tail losses may be.
- **ES at 95%** is the average loss among the worst 5% of simulated outcomes. It describes the tail beyond VaR.
- The simulation horizon is **21 trading sessions**, approximately one trading month.
- The chart displays a selection of individual paths for readability; the percentile bands and risk measures are calculated from the full **10,000 scenarios**.
- The stress case is labeled **correlation +0.20** in the supplied results. The exact transformation used to alter the correlation matrix should be checked against the implementation before interpreting this as a universal stress methodology.
- Monte Carlo sampling error and uncertainty in estimated parameters are different sources of uncertainty. A large number of simulations reduces sampling noise, but does not correct a poor model or unrepresentative historical data.

## Results shown

| Scenario | 95% VaR | 95% ES |
|---|---:|---:|
| Base | 5.11% | 6.85% |
| Correlation stress (+0.20) | 6.35% | 8.35% |

In the displayed run, the stress scenario increases VaR by **1.24 percentage points** and ES by **1.50 percentage points**. This illustrates the portfolio's modeled sensitivity to higher correlation; it is not a forecast of future losses.

## Limitations

- Historical average returns, volatility, and correlations may not describe future market conditions.
- A parametric return model can understate extreme events if its distributional assumptions do not capture fat tails, jumps, or changing volatility.
- Correlations can change sharply during market stress, and diversification may weaken when it is most needed.
- VaR and ES depend on the chosen horizon, confidence level, portfolio weights, data window, and model assumptions.
- The charted results are one run. Reproducibility requires recording the data source and dates, exact asset list, parameter-estimation window, random seed, and correlation-stress transformation.
- This is a historical educational risk simulation, not investment advice or a guarantee against loss.

## Reproducibility notes

To make the numerical results independently reproducible, the project should record the data source and observation dates, asset tickers and weights, return convention, estimation window, return distribution, random seed, and the precise method used to create the correlation stress. The code repository and its execution instructions should be linked here once the runnable project files are available alongside this README.

---

# Simulación Monte Carlo del riesgo de cartera

[English version](#monte-carlo-portfolio-risk-simulation) · **Versión en español**

## Objetivo

Proyecto educativo de finanzas cuantitativas que estima el riesgo de una cartera de acciones a corto plazo. Utiliza rendimientos históricos y su dependencia para simular 10.000 posibles resultados de la cartera durante 21 sesiones bursátiles y calcular el Valor en Riesgo (VaR) y el Expected Shortfall (ES). Un escenario de estrés aumenta en 0,20 la correlación modelizada para ilustrar cómo una menor diversificación puede elevar las pérdidas.

La simulación describe resultados bajo sus supuestos. No predice el mercado, no garantiza una pérdida máxima, no envía órdenes ni constituye asesoramiento financiero.

## Proceso de análisis

1. **Preparar el historial de la cartera.** Usar precios históricos diarios para calcular los rendimientos de los activos y construir la serie observada de la cartera. El gráfico de este proyecto utiliza cuatro activos con el mismo peso (25% cada uno) e inicia el índice histórico en 100.
2. **Estimar los datos de entrada.** Calcular el rendimiento medio y la volatilidad de cada activo, además de la matriz de correlaciones, a partir de los rendimientos históricos.
3. **Generar escenarios correlacionados.** Extraer rendimientos aleatorios para 10.000 escenarios y conservar la dependencia estimada entre activos. La especificación del proyecto propone usar la descomposición de Cholesky para incorporar la estructura de correlación a las extracciones aleatorias.
4. **Obtener los rendimientos de la cartera.** Aplicar los pesos del 25% y componer los rendimientos durante 21 sesiones bursátiles.
5. **Medir las pérdidas de cola.** Calcular la pérdida del percentil 5 como VaR al 95% y la pérdida media del peor 5% de los escenarios como ES al 95%.
6. **Aplicar el estrés de correlación.** Repetir la simulación con el estrés de correlación indicado en el gráfico y comparar las medidas de riesgo con el escenario base.

## Método e interpretación

- El **VaR al 95%** es el umbral de pérdida situado en el percentil 5 de los rendimientos simulados. Según el modelo, un 5% de los escenarios presenta un resultado peor; el VaR no indica cuánto pueden llegar a perder esos escenarios extremos.
- El **ES al 95%** es la pérdida media de los peores resultados simulados, es decir, de ese 5% situado más allá del VaR.
- El horizonte de simulación es de **21 sesiones bursátiles**, aproximadamente un mes de mercado.
- El gráfico muestra una selección de trayectorias individuales para que sea legible; las bandas de percentiles y las medidas de riesgo se calculan con los **10.000 escenarios** completos.
- El escenario aparece etiquetado como **correlación +0,20** en los resultados facilitados. Antes de interpretarlo como un método general de estrés, hay que comprobar en el código la transformación exacta aplicada a la matriz de correlaciones.
- El error de muestreo de Monte Carlo y la incertidumbre de los parámetros estimados son fuentes de incertidumbre distintas. Aumentar el número de simulaciones reduce el ruido de muestreo, pero no corrige un modelo inadecuado ni datos históricos poco representativos.

## Resultados mostrados

| Escenario | VaR al 95% | ES al 95% |
|---|---:|---:|
| Base | 5,11% | 6,85% |
| Estrés de correlación (+0,20) | 6,35% | 8,35% |

En la ejecución mostrada, el estrés eleva el VaR en **1,24 puntos porcentuales** y el ES en **1,50 puntos porcentuales**. Esto ilustra la sensibilidad de la cartera modelizada a una correlación mayor; no es una previsión de pérdidas futuras.

## Limitaciones

- La rentabilidad media, la volatilidad y las correlaciones históricas pueden no representar las condiciones futuras del mercado.
- Un modelo paramétrico puede infravalorar los sucesos extremos si sus supuestos no reflejan colas gruesas, saltos o volatilidad cambiante.
- Las correlaciones pueden variar bruscamente durante episodios de tensión, reduciendo la diversificación justo cuando más se necesita.
- VaR y ES dependen del horizonte, nivel de confianza, pesos de cartera, periodo de datos y supuestos del modelo.
- Los resultados del gráfico corresponden a una ejecución. Para reproducirlos hay que registrar la fuente y fechas de los datos, los activos exactos, el periodo de estimación, la semilla aleatoria y la transformación aplicada al escenario de estrés.
- Es una simulación educativa de riesgo histórico, no asesoramiento financiero ni garantía contra pérdidas.

## Notas para reproducir los resultados

Para que las cifras puedan reproducirse de forma independiente, el proyecto debe registrar la fuente y las fechas de los datos, los símbolos y pesos de los activos, la convención de rendimientos, el periodo de estimación, la distribución utilizada, la semilla aleatoria y el método concreto del estrés de correlación. Cuando los archivos ejecutables del proyecto estén disponibles junto a este README, se debe añadir aquí el enlace al código y sus instrucciones de ejecución.
