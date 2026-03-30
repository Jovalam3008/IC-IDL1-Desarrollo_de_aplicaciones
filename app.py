"""
Aplicación web mínima (Flask): listado de trabajadores con tablas HTML y bucles.
"""
from flask import Flask, render_template_string

from flujograma import svg_flujograma_proceso
from trabajadores import Trabajador, construir_plantilla_personal, validar_cupos_por_area
from trabajadores import JefeArea

app = Flask(__name__)

# Arreglo global de objetos (lista en Python)
PLANTILLA: list[Trabajador] = construir_plantilla_personal()

_jefes = [t for t in PLANTILLA if isinstance(t, JefeArea)]
assert validar_cupos_por_area(_jefes, PLANTILLA), "Cupos por área incumplidos"


INDEX_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <title>RR.HH. — Business Corporation</title>
  <style>
    body { font-family: system-ui, sans-serif; margin: 2rem; background: #f1f5f9; color: #0f172a; }
    h1 { font-size: 1.5rem; }
    nav { margin-bottom: 1.5rem; }
    nav a { margin-right: 1rem; color: #0369a1; }
    table { border-collapse: collapse; width: 100%; max-width: 1100px; background: #fff; box-shadow: 0 1px 3px #0001; }
    th, td { border: 1px solid #cbd5e1; padding: 0.5rem 0.75rem; text-align: left; vertical-align: top; }
    th { background: #e2e8f0; }
    caption { font-weight: bold; margin-bottom: 0.5rem; text-align: left; }
    .muted { color: #64748b; font-size: 0.9rem; }
  </style>
</head>
<body>
  <h1>Recursos Humanos — Business Corporation</h1>
  <p class="muted">Listado generado con estructuras repetitivas sobre el arreglo de objetos.
    Total de trabajadores (función incorporada <code>len</code>): {{ total }}.</p>
  <nav>
    <a href="/">Listado</a>
    <a href="/flujograma">Flujograma del proceso</a>
  </nav>

  <table>
    <caption>Plantilla de personal</caption>
    <thead>
      <tr>
        <th>Nombre completo</th>
        <th>Resumen (puesto y rango)</th>
        <th>Jefe inmediato</th>
        <th>Estado</th>
      </tr>
    </thead>
    <tbody>
      {% for t in trabajadores %}
      <tr>
        <td>{{ t.get_nombre_completo() }}</td>
        <td>{{ t.get_resumen() }}</td>
        <td>{{ t.get_jefe_inmediato() }}</td>
        <td>{{ t.get_estado() }}</td>
      </tr>
      {% endfor %}
    </tbody>
  </table>
</body>
</html>
"""

FLUJO_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8"/>
  <title>Flujograma — proceso de implementación</title>
  <style>
    body { font-family: system-ui, sans-serif; margin: 2rem; background: #f8fafc; }
    nav { margin-bottom: 1rem; }
    nav a { color: #0369a1; }
  </style>
</head>
<body>
  <nav><a href="/">← Volver al listado</a></nav>
  {{ diagrama|safe }}
</body>
</html>
"""


@app.route("/")
def index():
    # Función incorporada: len, sorted opcional — aquí iteración directa del arreglo
    return render_template_string(
        INDEX_HTML,
        trabajadores=PLANTILLA,
        total=len(PLANTILLA),
    )


@app.route("/flujograma")
def flujograma():
    diagrama = svg_flujograma_proceso()
    return render_template_string(FLUJO_HTML, diagrama=diagrama)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
