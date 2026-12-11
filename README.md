# 📊 Dashboard de Decisión: Cambio Preventivo de Herramienta

<p align="center">
  <strong>🛠️ Sistema de análisis predictivo para mantenimiento preventivo en líneas de producción</strong>
</p>

<p align="center">
  Dashboard interactivo desarrollado con <strong>Python y Streamlit</strong> para apoyar la toma de decisiones operativas mediante el análisis de defectos y desgaste acumulado de herramientas de corte.
</p>

<p align="center">
  <img src="img/dashboard.png" width="100%" alt="Vista general del Dashboard">
</p>

---

## 🎯 Objetivo del proyecto

Desarrollar una herramienta de análisis que permita responder dos preguntas fundamentales:

- **¿Dónde intervenir?** Identificar qué componente de la línea de producción presenta mayor concentración de defectos por deriva de herramienta.
- **¿Cuándo intervenir?** Determinar en qué momento conviene detener la producción para realizar un cambio preventivo de herramienta de corte.

El dashboard utiliza datos sintéticos generados por el simulador de producción del proyecto y presenta indicadores que facilitan la interpretación de los resultados.

## 📈 Características principales

| Funcionalidad | Descripción |
|---|---|
| 🎛️ Parámetros interactivos | Configuración de ensambles, semilla y umbral preventivo. |
| 🔍 Filtros dinámicos | Selección de componentes y turnos de producción. |
| 📊 Indicadores KPI | Evaluación de piezas, defectos y oportunidades de prevención. |
| 📉 Análisis por componente | Comparación de defectos por deriva y otras causas. |
| 📈 Análisis de desgaste | Distribución de defectos según la vida útil de la herramienta. |
| 🎯 Recomendación operativa | Identificación del momento sugerido para cambiar la herramienta. |

## 📊 Resultados de la simulación

La configuración base utiliza **600 ensambles**, equivalentes a **4,200 piezas evaluadas**, con una semilla de simulación de `42` y un umbral preventivo de `210 piezas`.

### Indicadores principales

| Indicador | Resultado |
|---|---:|
| 🔩 Piezas evaluadas | 4,200 |
| ❌ Piezas defectuosas (NOK) | 153 |
| 📉 Tasa de defectos | 3.64% |
| ⚠️ Defectos por deriva | 133 |
| 📊 Deriva sobre el total de NOK | 86.9% |
| ✅ Defectos evitables | 117 |
| 🎯 Porcentaje de defectos evitables | 76.5% |

### 🚨 Recomendación operativa

**Cambiar la herramienta al alcanzar 210 piezas procesadas.**

La estación identificada como prioritaria es:

- **BR1 · Brazo 1:** 6.50% de defectos totales.
- **PLM · Pluma:** 5.67% de defectos totales.
- **BAS · Base:** 4.00% de defectos totales.

---

## 📸 Visualización del dashboard

### 🖥️ 1. Vista general del dashboard

<p align="center">
  <img src="img/dashboard.png" width="100%" alt="Vista general del dashboard">
</p>

La interfaz concentra toda la información en una sola página e integra los siguientes elementos:

- **🎛️ Barra lateral – Parámetros de análisis:** permite configurar los 600 ensambles simulados, el umbral preventivo de 210 piezas, la semilla 42 y los filtros por componentes (`BAS`, `BR1`, `CCH`, `CIL`, `EST`, `PLM`, `TNS`) y turnos (`T1`, `T2`, `T3`).
- **📊 Indicadores KPI:** presenta el total de piezas evaluadas, piezas defectuosas, defectos por deriva y defectos potencialmente evitables.
- **🎯 Recomendación operativa:** muestra automáticamente la sugerencia de cambio preventivo mediante la función `evaluar_decision_global`.
- **📈 Visualizaciones:** integra dos gráficas para analizar dónde y cuándo realizar la intervención.

### 📊 2. Gráfica 1 — ¿Dónde intervenir? Defectos por componente

<p align="center">
  <img src="img/grafica1.png" width="90%" alt="Gráfica de defectos por componente">
</p>

**Tecnología:** `st.bar_chart` – Streamlit.

Esta gráfica compara el porcentaje de piezas defectuosas de los siete componentes de la línea de producción.

Se presentan dos categorías:

- 🔴 **Deriva de herramienta (%):** defectos asociados al desgaste acumulado de la herramienta.
- 🟡 **Otras causas (%):** defectos ocasionados por factores diferentes a la deriva.

**Interpretación:**

Los resultados permiten identificar que `BR1 · Brazo 1`, `PLM · Pluma` y `BAS · Base` concentran las tasas de defectos más elevadas.

La deriva de herramienta representa la causa dominante, por lo que estas estaciones requieren especial atención durante la planificación del mantenimiento preventivo.

### 📈 3. Gráfica 2 — ¿Cuándo detener la línea? Defectos según desgaste

<p align="center">
  <img src="img/grafica2.png" width="90%" alt="Histograma de defectos según desgaste acumulado">
</p>

**Tecnología:** `px.histogram` – Plotly Express.

Esta visualización analiza la distribución de piezas defectuosas en función del desgaste acumulado de la herramienta, utilizando la variable `piezas_en_herramienta`.

Se diferencian tres causas:

- 🔵 Error de medición.
- 🟠 Variación de proceso.
- 🔴 Deriva de herramienta.

También incorpora una línea vertical punteada que representa el umbral preventivo propuesto de `210 piezas`.

**Interpretación:**

Se observa que los defectos asociados a la deriva de herramienta aumentan considerablemente a partir de aproximadamente 180–210 piezas y se concentran en el tramo final de la vida útil de la herramienta, antes de alcanzar las 300 piezas.

Esto permite establecer un punto de intervención preventiva antes de que el desgaste genere una mayor cantidad de piezas defectuosas.

---

## 🧰 Tecnologías utilizadas

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">
  <img src="https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white">
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white">
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white">
</p>

| Tecnología | Aplicación |
|---|---|
| 🐍 Python | Lenguaje principal de desarrollo. |
| 🎈 Streamlit | Interfaz interactiva y dashboard. |
| 📊 Plotly Express | Visualización del histograma de desgaste. |
| 🐼 Pandas | Manipulación y análisis de datos. |
| 🔢 NumPy | Operaciones numéricas y simulación. |

## ⚙️ Instalación y configuración

### 1. Requisitos

- Python instalado.
- Git instalado.
- Acceso al repositorio del proyecto.

### 2. Instalar dependencias

Ejecutar el siguiente comando en la terminal:

```bash
pip install streamlit plotly pandas numpy
```

### 3. Ejecutar el dashboard

Desde la carpeta raíz del repositorio:

```bash
streamlit run dashboard.py
```

Si Streamlit no se encuentra en el `PATH`, ejecutar:

```bash
python -m streamlit run dashboard.py
```

La aplicación se abrirá en el navegador, normalmente en:

```text
http://localhost:8501
```

---

## 📁 Estructura del proyecto

```text
PROYECTO/
│
├── 📄 README.md
├── 📊 dashboard.py
├── 📁 img/
│   ├── dashboard.png
│   ├── grafica1.png
│   └── grafica2.png
│
├── 📁 app/
│   └── app/
│       ├── 📁 simulador/
│       │   ├── generador.py
│       │   └── config.py
│       │
│       └── 📁 config/
│           ├── proceso.json
│           └── catalogo_cotas.csv
│
└── 📄 .gitignore
```

---

## 🧪 Registro técnico del proyecto

### 📅 Información general

| Campo | Información |
|---|---|
| Fecha | 10 de diciembre de 2026 |
| Proyecto | Cambio Preventivo de Herramienta |
| Línea de producción | `ENSAMBLE-BRAZO` |
| Tipo de datos | Sintéticos generados localmente |
| Ensambles simulados | 600 |
| Piezas evaluadas | 4,200 |
| Vida nominal de herramienta | 300 piezas |
| Umbral preventivo | 210 piezas |
| Semilla | 42 |

### 📂 Origen de los datos

Los datos utilizados provienen del simulador de producción integrado en el proyecto:

- `app/app/simulador/generador.py`: generación de datos sintéticos.
- `app/app/simulador/config.py`: configuración del simulador.
- `app/app/config/proceso.json`: configuración de la línea `ENSAMBLE-BRAZO`.
- `app/app/config/catalogo_cotas.csv`: catálogo de siete componentes con 82 cotas dimensionales.

### 🛠️ Desarrollo realizado

- Desarrollo del dashboard interactivo de una sola página mediante Streamlit (`dashboard.py`).
- Implementación de controles interactivos para ensambles, umbral preventivo, semilla y filtros.
- Construcción de cuatro indicadores KPI.
- Implementación de la función `evaluar_decision_global` para generar recomendaciones operativas.
- Desarrollo de una gráfica de defectos por componente utilizando `st.bar_chart`.
- Implementación de un histograma de desgaste acumulado mediante `px.histogram`.
- Integración de las capturas y documentación técnica del proyecto.
- Integración de la carpeta `app/` en el repositorio principal.
- Protección de archivos sensibles y temporales mediante `.gitignore`.

### ✅ Validaciones realizadas

| Prueba | Resultado |
|---|---|
| Compilación de `dashboard.py` mediante `py_compile` | ✅ Sin errores |
| Ejecución de `generador.py` | ✅ Correcta |
| Simulación de 600 ensambles | ✅ 4,200 piezas |
| Validación de piezas defectuosas | ✅ 153 NOK |
| Identificación de defectos por deriva | ✅ 133 |
| Evaluación del umbral de 210 piezas | ✅ 117 defectos evitables |
| Identificación del componente prioritario | ✅ BR1 · Brazo 1 |
| Subida del proyecto a GitHub | ✅ Rama `main` |

### 🔢 Resultados verificados

- **153 piezas defectuosas:** representan el 3.64% de las piezas evaluadas.
- **133 defectos por deriva:** equivalen al 86.9% de las piezas defectuosas.
- **117 defectos evitables:** representan el 76.5% de los defectos al aplicar el umbral preventivo de 210 piezas.
- **BR1 · Brazo 1:** presenta la mayor tasa de defectos, con 6.50% total y 5.83% por deriva.

---

## 🎯 Conclusión

El dashboard permite transformar los datos generados por el simulador en información útil para la toma de decisiones dentro de una línea de producción.

Mediante el análisis por componente y la distribución de defectos según el desgaste acumulado, es posible identificar las estaciones prioritarias y proponer un punto de intervención preventiva.

Los resultados de la simulación muestran que establecer un umbral de cambio de herramienta en 210 piezas permite identificar oportunidades para reducir los defectos asociados al desgaste, contribuyendo a mejorar la calidad y eficiencia del proceso productivo.

---

<p align="center">
  <strong>🚀 Análisis de datos · Mantenimiento preventivo · Optimización industrial</strong>
</p>

<p align="center">
  <em>Proyecto desarrollado con Python, Streamlit y herramientas de análisis de datos.</em>
</p>
