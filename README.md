# Sistema de Gestión de Recursos Humanos (RR.HH.)

Aplicación web educativa desarrollada en **Python** con **Flask** que demuestra conceptos fundamentales de **Programación Orientada a Objetos (POO)**, incluyendo herencia, encapsulamiento, polimorfismo y manejo de listas/arreglos.

---

## 🎯 Descripción

Este proyecto implementa un sistema para gestionar la plantilla de personal de una empresa ficticia llamada **Business Corporation**. Incluye:

- **Modelo de datos jerárquico**: Gerentes, Jefes de Área, Asistentes y Personal Técnico
- **Vista web interactiva**: Tablas HTML generadas dinámicamente con bucles Jinja2
- **Diagrama visual**: Flujograma SVG del proceso de implementación
- **Validación de reglas de negocio**: Verificación de cupos máximos por área

---

## 🏗️ Estructura del Proyecto

```
.
├── app.py                 # Aplicación Flask principal; define rutas y vistas HTML
├── trabajadores.py        # Modelo POO: clases de trabajadores y datos
├── flujograma.py         # Generación del diagrama SVG del proceso
├── requirements.txt      # Dependencias del proyecto
└── README.md            # Este archivo
```

---

## 📚 Conceptos de POO Implementados

### **Herencia**
- Clase base abstracta `Trabajador` con cuatro subclases especializadas:
  - `Gerente`: Dirección general (sin jefe inmediato)
  - `JefeArea`: Coordinación de áreas (reporta al gerente)
  - `Asistente`: Apoyo administrativo (reporta a jefe de área)
  - `Tecnico`: Especialista operativo con años de experiencia

### **Encapsulamiento**
- Atributos privados (prefijo `_`) con getters y setters públicos
- Ejemplo: `_nombre`, `_apellido`, `_estado`

### **Polimorfismo**
- Método abstracto `get_resumen()` implementado diferente en cada subclase
- Método `get_estado()` usando `match/case` para lógica condicional

### **Arreglos y Bucles**
- Uso de listas (`list[Trabajador]`) para almacenar objetos
- Iteración con `for` en templates Jinja2 y funciones Python

---

## 🚀 Requisitos

- **Python 3.10+**
- **Flask 3.0.0+**

---

## 📦 Instalación

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Jovalam3008/IC-IDL1-Desarrollo_de_aplicaciones.git
   cd c:\Users\User\Desktop\v1
   ```

2. **Crear un entorno virtual (recomendado):**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # En Windows
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🎮 Uso

### Ejecutar la aplicación:
```bash
python app.py
```

La aplicación estará disponible en:
- **Listado de trabajadores**: `http://127.0.0.1:5000/`
- **Flujograma del proceso**: `http://127.0.0.1:5000/flujograma`

### Características de la interfaz:

| Ruta | Descripción |
|------|-------------|
| `/` | Tabla HTML con listado completo de 19 trabajadores, incluyendo nombre, puesto, jefe inmediato y estado |
| `/flujograma` | Diagrama visual (SVG) con los 7 pasos del proceso de implementación |

---

## 📊 Datos de Ejemplo

La aplicación carga automáticamente una plantilla de personal con:

- **1 Gerente**: Patricia Mendoza
- **5 Jefes de Área**: Marketing, Sistemas, Producción, Logística, Recursos Humanos
- **7 Asistentes**: Distribuidos entre las áreas (máx. 2 por área)
- **5 Técnicos**: Con años de experiencia variable (máx. 5 por área)

### Validaciones implementadas:
- ✅ Máximo 2 asistentes por área
- ✅ Máximo 5 técnicos por área
- ✅ Todo técnico que no sea gerente debe tener jefe asignado
- ✅ Estados de trabajador: Activo, Término de Contrato (TC), Despido (D), Renuncia (R)

---

## 🔧 Estructura Técnica

### `trabajadores.py` - Clases POO

```python
# Clase base abstracta
class Trabajador(ABC):
    # Métodos getters/setters para encapsulamiento
    # Métodos polimórficos get_resumen() y get_estado()
```

**Subclases especializadas** con comportamientos únicos según el puesto.

### `app.py` - Aplicación Flask

- Ruta `/`: Genera tabla HTML dinámicamente
- Ruta `/flujograma`: Inserta el diagrama SVG en HTML
- Templates Jinja2 con bucles `{% for t in trabajadores %}`

### `flujograma.py` - Generación SVG

Función `svg_flujograma_proceso()` que retorna código SVG con:
- 7 cajas de proceso
- Flechas automáticas entre pasos
- Estilos CSS incrustados

---

## 📝 Notas Educativas

Este proyecto fue desarrollado como ejercicio de **Introducción a Programación** para:

- ✅ Aplicar principios SOLID (Single Responsibility, Open/Closed)
- ✅ Demostrar herencia y polimorfismo
- ✅ Usar estructuras de datos (listas, diccionarios)
- ✅ Generar contenido dinámico con templates web
- ✅ Validar reglas de negocio complejas

---

## 📄 Licencia

Proyecto educativo. Libre para uso y modificación.

---

## 👤 Autor

Desarrollado por: **Jovalam3008**

Repositorio: [IC-IDL1-Desarrollo_de_aplicaciones](https://github.com/Jovalam3008/IC-IDL1-Desarrollo_de_aplicaciones.git)
