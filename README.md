📊 Dashboard de Decisión: Cambio Preventivo de Herramienta

Dashboard interactivo de una página desarrollado en **Streamlit** para apoyar la toma de decisiones operativas:

**¿Cuándo y en qué componente detener la línea de producción para cambiar la herramienta de corte?**

Integra dos gráficas basadas en los datos del simulador del proyecto:

1. **`st.bar_chart` (Streamlit):** muestra qué componentes concentran una mayor tasa de defectos por deriva de herramienta frente a otras causas.
2. **`px.histogram` (Plotly Express):** muestra la distribución de piezas defectuosas según el desgaste acumulado (`piezas_en_herramienta`) respecto al umbral preventivo de cambio.

## 📦 Dependencias

- `streamlit`
- `plotly`
- `pandas`
- `numpy`

## ⚙️ Instalación

```bash
pip install streamlit plotly pandas numpy
```

## 🚀 Ejecución del dashboard

Desde la carpeta raíz del repositorio:

```bash
streamlit run dashboard.py
```

Si Streamlit no se encuentra en tu `PATH`, puedes ejecutarlo como módulo de Python:

```bash
python -m streamlit run dashboard.py
```

## 📸 Visualización y explicación de las imágenes

### 1. Vista general del dashboard

<p align="center">
  <img src="img/dashboard.png" width="100%" alt="Vista general del dashboard">
</p>

Muestra la aplicación completa en una sola página:

- **Barra lateral (Parámetros de análisis):** controles interactivos para definir los ensambles simulados (`600`), el umbral preventivo (`210` piezas), la semilla (`42`) y los filtros por componentes (`BAS`, `BR1`, `CCH`, `CIL`, `EST`, `PLM`, `TNS`) y turnos (`T1`, `T2`, `T3`).
- **Indicadores principales (KPIs):** resumen de `4,200` piezas evaluadas, `153` piezas defectuosas (`3.64%`), `133` defectos por deriva (`86.9%` de los NOK) y `117` defectos evitables al cortar en `210` piezas (`76.5%` de los defectos).
- **Recomendación operativa:** banner con la acción sugerida (**CAMBIAR HERRAMIENTA en 210 piezas**) y la prioridad principal en `BR1 · Brazo 1`, integrando las dos gráficas en columnas paralelas.

### 2. Gráfica 1 — ¿Dónde intervenir? Defectos por componente

<p align="center">
  <img src="img/grafica1.png" width="90%" alt="Gráfica de defectos por componente">
</p>

Generada con la función nativa `st.bar_chart` de Streamlit.

Responde en qué estaciones o componentes conviene priorizar el cambio de herramienta.

Compara el porcentaje de piezas defectuosas de los siete componentes, diferenciando:

- **Deriva de herramienta (%):** representada en rojo.
- **Otras causas (%):** representadas en amarillo.

Permite identificar que `BR1 · Brazo 1`, `PLM · Pluma` y `BAS · Base` presentan las tasas de defectos más altas, siendo la deriva de herramienta la causa dominante.

3. Gráfica 2 — ¿Cuándo detener la línea? Defectos según desgaste

<p align="center">
  <img src="img/grafica2.png" width="90%" alt="Gráfica de defectos según desgaste acumulado">
</p>

Generada mediante la API `px.histogram` de Plotly Express.

Responde en qué punto de desgaste acumulado (`piezas_en_herramienta`) debe detenerse la línea de producción.

Muestra la frecuencia de piezas defectuosas por tramo de vida útil de la herramienta, diferenciada por causa:

- Error de medición.
- Variación de proceso.
- Deriva de herramienta.

También incorpora una línea vertical punteada que representa el umbral preventivo propuesto de `210 piezas`.

Se observa que los defectos por deriva aumentan rápidamente a partir de aproximadamente `180–210` piezas y se concentran en el tramo final, antes de alcanzar las `300` piezas.

## 📁 Estructura del proyecto

```text
PROYECTO/
│
├── dashboard.py
├── README.md
│
└── img/
    ├── dashboard.png
    ├── grafica1.png
    └── grafica2.png
```
