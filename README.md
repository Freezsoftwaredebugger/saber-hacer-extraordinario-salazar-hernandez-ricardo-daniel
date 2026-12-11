 Dashboard de Decisión: Cambio Preventivo de Herramienta

Dashboard interactivo de una página desarrollado en Streamlit para apoyar la decisión operativa: ¿cuándo y en qué componente detener la línea de producción para cambiar la herramienta de corte?

Integra dos gráficas sobre los datos del simulador del proyecto:
1. `st.bar_chart` (Streamlit): muestra qué componentes concentran mayor tasa de defectos por deriva de herramienta frente a otras causas.
2. `px.histogram` (Plotly Express): muestra la distribución de piezas defectuosas según el desgaste acumulado (`piezas_en_herramienta`) respecto al umbral preventivo de cambio.

 Dependencias

- `streamlit`
- `plotly`
- `pandas`
- `numpy`

 Instalación

```bash
pip install streamlit plotly pandas numpy
```

 Ejecución del dashboard

Desde la carpeta raíz del repositorio:

```bash
streamlit run dashboard.py
```

Si `streamlit` no se encuentra en tu `PATH`, ejecútalo como módulo de Python:

```bash
python -m streamlit run dashboard.py
```

 Visualización y explicación de las imágenes

 Vista general del dashboard

![Vista general del dashboard](img/dashboard.png)

Muestra la aplicación completa en una sola página:
- Barra lateral (`Parámetros de análisis`): controles interactivos para definir los ensambles simulados (`600`), el umbral preventivo de cambio (`210` piezas), la semilla (`42`) y los filtros por componentes (`BAS`, `BR1`, `CCH`, `CIL`, `EST`, `PLM`, `TNS`) y turnos (`T1`, `T2`, `T3`).
- Indicadores principales (KPIs): resumen de `4,200` piezas evaluadas, `153` piezas defectuosas (`3.64%` del total), `133` defectos por deriva (`86.9%` de los NOK) y `117` defectos evitables al cortar en `210` piezas (`76.5%` de los defectos).
- Recomendación operativa: banner con la acción sugerida (`CAMBIAR HERRAMIENTA en 210 piezas`) y la prioridad principal en `BR1 · Brazo 1`, integrando las dos gráficas en columnas paralelas.

 Gráfica 1 — ¿Dónde intervenir? Defectos por componente (`st.bar_chart`)

![Gráfica 1: Defectos por componente con st.bar_chart](img/grafica1.png)

Generada con la función nativa `st.bar_chart` de Streamlit, responde en qué estaciones/componentes conviene priorizar el cambio de herramienta. Compara el porcentaje de piezas defectuosas de los 7 componentes apilando `Deriva de herramienta (%)` (rojo) y `Otras causas (%)` (amarillo). Permite identificar que `BR1 · Brazo 1`, `PLM · Pluma` y `BAS · Base` presentan las tasas de defecto más altas y que la deriva de herramienta es la causa dominante.

 Gráfica 2 — ¿Cuándo detener la línea? Defectos según desgaste (`px.histogram`)

![Gráfica 2: Defectos según desgaste con px.histogram](img/grafica2.png)

Generada con la API `px.histogram` de Plotly Express, responde en qué punto de desgaste acumulado (`piezas_en_herramienta`) debe detenerse la línea. Muestra la frecuencia de piezas defectuosas por tramo de vida útil de la herramienta diferenciada por causa (`Error de medición`, `Variación de proceso` y `Deriva de herramienta`), junto con una línea vertical punteada en el umbral propuesto (`210 pzs`). Se aprecia que los defectos por deriva crecen rápidamente a partir de las ~`180`–`210` piezas y se concentran en el tramo final previo a las `300` piezas.


