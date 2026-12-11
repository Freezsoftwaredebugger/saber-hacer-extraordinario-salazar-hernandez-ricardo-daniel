from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

RAIZ_PROYECTO = Path(__file__).resolve().parent
RUTA_APP = RAIZ_PROYECTO / "app" / "app"
RUTA_CONFIG = RUTA_APP / "config"

if str(RUTA_APP) not in sys.path:
    sys.path.insert(0, str(RUTA_APP))

from simulador.config import cargar_config  # noqa: E402
from simulador.generador import generar  # noqa: E402

ETIQUETAS_CAUSA = {
    "deriva_herramienta": "Deriva de herramienta",
    "variacion_proceso": "Variación de proceso",
    "error_medicion": "Error de medición",
    "valor_atipico": "Valor atípico",
    "evento_puntual": "Evento puntual",
    "parametro_maquina": "Parámetro de máquina",
    "sin_defecto": "Sin defecto",
}


@st.cache_data(show_spinner="Generando datos de la línea de producción...")
def cargar_datos_produccion(conjuntos: int, semilla: int) -> pd.DataFrame:
    """Ejecuta el simulador del proyecto y devuelve el DataFrame de piezas."""
    config = cargar_config(RUTA_CONFIG)
    resultado = generar(config, conjuntos=conjuntos, semilla=semilla)
    df = pd.DataFrame(resultado.piezas)
    df["causa_legible"] = df["causa_defecto"].map(
        lambda c: ETIQUETAS_CAUSA.get(c, str(c))
    )
    df["componente"] = df["codigo_pieza"] + " · " + df["nombre_pieza"]
    return df


def evaluar_decision_global(
    tasa_deriva_pct: float,
    tasa_evitable_pct: float,
    componente_critico: str,
    umbral_cambio: int,
) -> tuple[str, str]:
    """Devuelve nivel de alerta ('error'|'warning'|'success') y mensaje operativo."""
    if tasa_evitable_pct >= 50.0:
        return (
            "success",
            f"**Decisión recomendada — CAMBIAR HERRAMIENTA en {umbral_cambio} piezas:** "
            f"con este umbral preventivo se captura el **{tasa_evitable_pct:.1f}%** de los defectos "
            f"(prioridad principal en **{componente_critico}**).",
        )
    if tasa_deriva_pct >= 2.0:
        return (
            "warning",
            f"**Decisión recomendada — PROGRAMAR CAMBIO:** la deriva de herramienta representa "
            f"un **{tasa_deriva_pct:.2f}%** de la producción; considera reducir el umbral por "
            f"debajo de **{umbral_cambio} piezas** enfocando primero en **{componente_critico}**.",
        )
    return (
        "info",
        f"**Decisión recomendada — CONTINUAR CON MONITOREO:** el riesgo por deriva se mantiene "
        f"bajo (**{tasa_deriva_pct:.2f}%**). Mantén inspección periódica en **{componente_critico}**.",
    )


def main() -> None:
    st.set_page_config(
        page_title="Decisión de Cambio de Herramienta | Línea IA",
        page_icon="🛠️",
        layout="wide",
    )

    st.title("🛠️ Decisión Operativa: Cambio Preventivo de Herramienta")
    st.markdown(
        "**Decisión central:** *¿En qué componente y a partir de cuántas piezas acumuladas "
        "debemos detener la línea para cambiar la herramienta de corte?*"
    )

    # --- Controles en barra lateral ---
    with st.sidebar:
        st.header("Parámetros de análisis")
        conjuntos = st.slider(
            "Ensambles simulados",
            min_value=200,
            max_value=1200,
            value=600,
            step=100,
            help="Cada ensamble fabrica 1 unidad de los 7 componentes de la línea.",
        )
        umbral_cambio = st.slider(
            "Umbral propuesto de cambio (piezas en herramienta)",
            min_value=60,
            max_value=300,
            value=210,
            step=10,
            help="Vida nominal de la herramienta: 300 piezas. Ajusta el punto de corte preventivo.",
        )
        semilla = st.number_input("Semilla de simulación", min_value=1, max_value=9999, value=42)

    df = cargar_datos_produccion(conjuntos=conjuntos, semilla=int(semilla))

    with st.sidebar:
        componentes_disponibles = sorted(df["codigo_pieza"].unique().tolist())
        componentes_sel = st.multiselect(
            "Componentes",
            options=componentes_disponibles,
            default=componentes_disponibles,
        )
        turnos_disponibles = sorted(df["turno"].unique().tolist())
        turnos_sel = st.multiselect(
            "Turnos",
            options=turnos_disponibles,
            default=turnos_disponibles,
        )

    df_filtrado = df[
        df["codigo_pieza"].isin(componentes_sel) & df["turno"].isin(turnos_sel)
    ].copy()

    if df_filtrado.empty:
        st.warning("Selecciona al menos un componente y un turno para mostrar el dashboard.")
        return

    df_nok = df_filtrado[df_filtrado["etiqueta"] == 1]
    total_piezas = len(df_filtrado)
    total_nok = len(df_nok)
    tasa_nok_pct = (total_nok / total_piezas) * 100.0
    total_deriva = int((df_nok["causa_defecto"] == "deriva_herramienta").sum())
    tasa_deriva_pct = (total_deriva / total_piezas) * 100.0
    nok_evitables = int((df_nok["piezas_en_herramienta"] >= umbral_cambio).sum())
    tasa_evitable_pct = (nok_evitables / total_nok * 100.0) if total_nok > 0 else 0.0

    # --- Resumen de indicadores (KPIs) ---
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    kpi1.metric("Piezas evaluadas", f"{total_piezas:,}")
    kpi2.metric("Piezas defectuosas (NOK)", f"{total_nok:,}", f"{tasa_nok_pct:.2f}% del total")
    kpi3.metric(
        "Defectos por deriva",
        f"{total_deriva:,}",
        f"{(total_deriva / total_nok * 100.0) if total_nok else 0.0:.1f}% de los NOK",
    )
    kpi4.metric(
        f"NOK evitables (≥ {umbral_cambio} pzs)",
        f"{nok_evitables:,}",
        f"{tasa_evitable_pct:.1f}% de los defectos",
    )

    # --- Tabla agregada por componente para Gráfica 1 ---
    resumen_comp = (
        df_filtrado.assign(
            es_deriva=(df_filtrado["causa_defecto"] == "deriva_herramienta").astype(int),
            es_otra=(
                (df_filtrado["etiqueta"] == 1)
                & (df_filtrado["causa_defecto"] != "deriva_herramienta")
            ).astype(int),
        )
        .groupby("componente", as_index=False)
        .agg(total=("etiqueta", "count"), deriva=("es_deriva", "sum"), otras=("es_otra", "sum"))
    )
    resumen_comp["Deriva de herramienta (%)"] = (
        resumen_comp["deriva"] / resumen_comp["total"] * 100.0
    ).round(2)
    resumen_comp["Otras causas (%)"] = (
        resumen_comp["otras"] / resumen_comp["total"] * 100.0
    ).round(2)
    resumen_comp["Total (%)"] = (
        resumen_comp["Deriva de herramienta (%)"] + resumen_comp["Otras causas (%)"]
    )
    resumen_comp = resumen_comp.sort_values("Total (%)", ascending=False)
    componente_critico = str(resumen_comp.iloc[0]["componente"])

    nivel, mensaje_decision = evaluar_decision_global(
        tasa_deriva_pct=tasa_deriva_pct,
        tasa_evitable_pct=tasa_evitable_pct,
        componente_critico=componente_critico,
        umbral_cambio=umbral_cambio,
    )
    getattr(st, nivel)(mensaje_decision)

    st.divider()

    # --- Integración de las 2 gráficas en la misma página ---
    col_izq, col_der = st.columns(2, gap="large")

    with col_izq:
        st.subheader("1. ¿Dónde intervenir? Defectos por componente")
        st.caption(
            "Gráfica nativa de Streamlit (`st.bar_chart`): compara la tasa de defectos (%) "
            "atribuible a deriva de herramienta frente a otras causas en cada estación."
        )
        st.bar_chart(
            resumen_comp,
            x="componente",
            y=["Deriva de herramienta (%)", "Otras causas (%)"],
            x_label="Componente de la línea",
            y_label="Tasa de defectos (%)",
            color=["#E05252", "#F0A202"],
            stack=True,
            width="stretch",
            height=420,
        )

    with col_der:
        st.subheader("2. ¿Cuándo detener? Defectos según desgaste")
        st.caption(
            "Gráfica con Plotly Express (`px.histogram`): muestra en qué tramo de vida útil "
            "de la herramienta se concentran las piezas defectuosas respecto al umbral."
        )
        if df_nok.empty:
            st.info("No hay piezas defectuosas en el subconjunto filtrado para construir el histograma.")
        else:
            fig_hist = px.histogram(
                df_nok,
                x="piezas_en_herramienta",
                color="causa_legible",
                nbins=20,
                barmode="stack",
                labels={
                    "piezas_en_herramienta": "Desgaste acumulado (piezas en herramienta)",
                    "causa_legible": "Causa del defecto",
                },
                color_discrete_map={
                    "Deriva de herramienta": "#E05252",
                    "Variación de proceso": "#F0A202",
                    "Error de medición": "#5B8DEF",
                    "Valor atípico": "#9B59B6",
                    "Evento puntual": "#1ABC9C",
                    "Parámetro de máquina": "#95A5A6",
                },
            )
            fig_hist.update_layout(
                yaxis_title="Piezas defectuosas (conteo)",
                legend_title_text="Causa del defecto",
                height=420,
                margin=dict(l=20, r=20, t=30, b=20),
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            )
            fig_hist.add_vline(
                x=umbral_cambio,
                line_dash="dash",
                line_color="#10B981",
                line_width=2.5,
                annotation_text=f"Umbral: {umbral_cambio} pzs",
                annotation_position="top left",
            )
            st.plotly_chart(fig_hist, width="stretch")


if __name__ == "__main__":
    main()
