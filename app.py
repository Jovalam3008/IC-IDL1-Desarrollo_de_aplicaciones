"""
Aplicación Streamlit: listado de trabajadores y flujograma.

Ejecutar desde esta carpeta: streamlit run app_v2.py
"""
from __future__ import annotations

import streamlit as st
import streamlit.components.v1 as components

from flujograma import svg_flujograma_proceso
from trabajadores import JefeArea, Trabajador, construir_plantilla_personal, validar_cupos_por_area

PLANTILLA: list[Trabajador] = construir_plantilla_personal()
_jefes = [t for t in PLANTILLA if isinstance(t, JefeArea)]
assert validar_cupos_por_area(_jefes, PLANTILLA), "Cupos por área incumplidos"


def construir_tabla_html(trabajadores: list[Trabajador], total: int) -> str:
    """Genera tabla HTML con estructura repetitiva (bucle sobre el arreglo de objetos)."""
    filas: list[str] = []
    for t in trabajadores:
        filas.append(
            "<tr>"
            f"<td>{_html_escape(t.get_nombre_completo())}</td>"
            f"<td>{_html_escape(t.get_resumen())}</td>"
            f"<td>{_html_escape(t.get_jefe_inmediato())}</td>"
            f"<td>{_html_escape(t.get_estado())}</td>"
            "</tr>"
        )
    cuerpo = "\n".join(filas)
    return f"""
<style>
  .rrhh-table {{ border-collapse: collapse; width: 100%; background: #fff; }}
  .rrhh-table th, .rrhh-table td {{
    border: 1px solid #cbd5e1; padding: 0.5rem 0.75rem; text-align: left; vertical-align: top;
  }}
  .rrhh-table th {{ background: #e2e8f0; }}
  .rrhh-caption {{ font-weight: bold; margin-bottom: 0.5rem; }}
</style>
<p class="muted" style="color:#64748b;font-size:0.95rem;">
  Listado con bucle sobre el arreglo de objetos. Total (función incorporada <code>len</code>): {total}.
</p>
<p class="rrhh-caption">Plantilla de personal</p>
<table class="rrhh-table">
  <thead>
    <tr>
      <th>Nombre completo</th>
      <th>Resumen (puesto y rango)</th>
      <th>Jefe inmediato</th>
      <th>Estado</th>
    </tr>
  </thead>
  <tbody>
    {cuerpo}
  </tbody>
</table>
"""


def _html_escape(texto: str) -> str:
    return (
        texto.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


st.set_page_config(
    page_title="RR.HH. — Business Corporation",
    page_icon="🏢",
    layout="wide",
)

st.title("Recursos Humanos — Business Corporation")

pestana_listado, pestana_flujo = st.tabs(["Listado de personal", "Flujograma del proceso"])

with pestana_listado:
    total = len(PLANTILLA)
    html_tabla = construir_tabla_html(PLANTILLA, total)
    st.markdown(html_tabla, unsafe_allow_html=True)

with pestana_flujo:
    st.subheader("Proceso de implementación — caso RR.HH.")
    svg = svg_flujograma_proceso()
    components.html(svg, height=560, scrolling=True)
