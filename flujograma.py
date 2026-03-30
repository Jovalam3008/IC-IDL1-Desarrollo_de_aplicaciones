"""
Flujograma del proceso de implementación (software de RR.HH.) generado en Python.
Salida: fragmento SVG para incrustar en HTML.
"""


def svg_flujograma_proceso() -> str:
    """Diagrama secuencial del proceso de desarrollo solicitado."""
    w, h = 720, 540
    boxes = [
        (360, 40, 280, 50, "Inicio: historia de usuario RR.HH."),
        (360, 115, 300, 50, "Análisis de jerarquías y reglas de negocio"),
        (360, 190, 280, 50, "Diseño POO: clases, herencia, métodos"),
        (360, 265, 260, 50, "Codificación en Python (getters/setters)"),
        (360, 340, 240, 50, "Poblar arreglo de objetos"),
        (360, 415, 220, 50, "Vista web: tablas HTML + bucles"),
        (360, 485, 160, 40, "Fin"),
    ]
    # Flechas: desde borde inferior de cada caja hasta la siguiente
    lines_y = [(90, 115), (165, 190), (240, 265), (315, 340), (390, 415), (465, 485)]

    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}">',
        '<defs><marker id="arrow" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto">',
        '<polygon points="0 0, 10 3.5, 0 7" fill="#333"/></marker></defs>',
        '<rect width="100%" height="100%" fill="#f8fafc"/>',
        '<text x="360" y="22" text-anchor="middle" font-size="14" font-weight="bold" fill="#1e293b">'
        "Proceso de implementación — caso RR.HH.</text>",
    ]

    for x, y, bw, bh, text in boxes:
        rx = x - bw // 2
        parts.append(
            f'<rect x="{rx}" y="{y}" width="{bw}" height="{bh}" rx="8" '
            f'fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>'
        )
        parts.append(
            f'<text x="{x}" y="{y + bh // 2 + 5}" text-anchor="middle" '
            f'font-size="12" fill="#0f172a">{_escape_xml(text)}</text>'
        )

    for y1, y2 in lines_y:
        parts.append(
            f'<line x1="360" y1="{y1}" x2="360" y2="{y2}" stroke="#334155" '
            f'stroke-width="2" marker-end="url(#arrow)"/>'
        )

    parts.append("</svg>")
    return "\n".join(parts)


def _escape_xml(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )
