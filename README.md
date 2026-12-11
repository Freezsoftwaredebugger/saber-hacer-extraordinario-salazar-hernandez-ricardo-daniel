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

## 📝 Registro del proyecto

- 📅 **Fecha:** 10 de diciembre de 2026
- 📊 **Origen de los datos:** Datos sintéticos generados localmente mediante el simulador de producción del proyecto ([generador.py](app/app/simulador/generador.py) y [config.py](app/app/simulador/config.py)), configurado para la línea `ENSAMBLE-BRAZO` ([proceso.json](app/app/config/proceso.json)) y el catálogo de 7 componentes (`BAS`, `BR1`, `CIL`, `CCH`, `EST`, `PLM`, `TNS`) con 82 cotas dimensionales ([catalogo_cotas.csv](app/app/config/catalogo_cotas.csv)). La simulación base utiliza una vida nominal de herramienta de `300` piezas, `600` ensambles (`4,200` piezas) y semilla `42`.
- 🛠️ **Qué se construyó:**
  - Dashboard interactivo de una sola página en Streamlit ([dashboard.py](dashboard.py)) para apoyar la decisión operativa de cambio preventivo de herramienta.
  - 🎛️ Barra lateral de parámetros (`Ensambles simulados`, `Umbral propuesto de cambio`, `Semilla de simulación`, filtro por `Componentes` y `Turnos`).
  - 📈 Tablero de 4 KPIs (`Piezas evaluadas`, `Piezas defectuosas (NOK)`, `Defectos por deriva` y `NOK evitables`) junto con un banner automático de recomendación operativa (`evaluar_decision_global`).
  - 📉 Dos visualizaciones integradas: gráfica apilada de defectos por componente con `st.bar_chart` y histograma de desgaste acumulado (`piezas_en_herramienta`) con `px.histogram` de Plotly Express y línea de corte en el umbral preventivo (capturas en [dashboard.png](img/dashboard.png), [grafica1.png](img/grafica1.png) y [grafica2.png](img/grafica2.png)).
  - 📁 Integración completa de la carpeta [app/](app/) dentro del repositorio principal, protegiendo archivos sensibles y temporales mediante [.gitignore](.gitignore).
- ✅ **Qué se comprobó:**
  - ⚙️ Compilación sin errores de [dashboard.py](dashboard.py) (`py_compile`) y ejecución directa de [generador.py](app/app/simulador/generador.py) con los parámetros por defecto (`conjuntos=600`, `semilla=42`, `umbral=210`).
  - 🔢 Conteo verificado sobre `4,200` piezas simuladas: `153` piezas defectuosas (`3.64%`), de las cuales `133` (`86.9%` de los NOK) se deben a `deriva_herramienta` y `117` (`76.5%` del total de defectos) ocurren con desgaste `>= 210` piezas.
  - 🎯 Priorización por estación: `BR1 · Brazo 1` concentra la mayor tasa de defectos (`6.50%` total; `5.83%` por deriva), seguida de `PLM · Pluma` (`5.67%`) y `BAS · Base` (`4.00%`).
  - 🚀 Subida exitosa del proyecto completo (incluyendo [app/](app/)) a la rama `main` del repositorio remoto en GitHub sin exponer archivos `.env` ni `__pycache__/`.


