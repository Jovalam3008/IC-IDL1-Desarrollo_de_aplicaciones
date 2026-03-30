# Sistema de Gestión de Recursos Humanos (RR.HH.)

Aplicación web interactiva construida con **Streamlit** para la gestión y visualización de la estructura organizacional de personal, con énfasis en jerarquías, asignación de cupos por área y relaciones supervisoras.

## 🎯 Características

- **Gestión de personal**: Almacenamiento y administración de trabajadores con información de puesto, jefe inmediato y estado
- **Validación de cupos**: Verificación automática del cumplimiento de cupos asignados por área
- **Listado interactivo**: Tabla HTML dinámica con información completa del personal
- **Flujograma visual**: Diagrama SVG del proceso de implementación del sistema
- **Diseño POO**: Implementación basada en programación orientada a objetos con herencia, encapsulamiento y polimorfismo
- **Interfaz web**: Interfaz moderna y responsiva usando Streamlit

## 📋 Requisitos

- Python 3.8+
- Streamlit >= 1.28.0

## 🚀 Instalación

1. **Clonar o descargar el repositorio:**
   ```bash
   cd v1
   ```

2. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

## 📌 Uso

Ejecutar la aplicación desde la terminal:

```bash
streamlit run app.py
```

La aplicación se abrirá en tu navegador predeterminado en `http://localhost:8501`

## 📁 Estructura del Proyecto

```
v1/
├── app.py                 # Aplicación principal Streamlit
├── trabajadores.py        # Modelo POO: clases Trabajador, JefeArea
├── flujograma.py         # Generación de diagrama SVG del proceso
├── requirements.txt      # Dependencias del proyecto
└── README.md             # Este archivo
```

## 🏗️ Arquitectura

### Módulo `trabajadores.py`
Define la jerarquía de clases para la gestión del personal:
- **`Trabajador`**: Clase base abstracta con propiedades comunes (nombre, apellido, jefe inmediato, estado)
- **`JefeArea`**: Subclase representando jefes de área con responsabilidades de supervisión
- Métodos de validación y construcción de la plantilla de personal

### Módulo `flujograma.py`
Genera un diagrama SVG mostrando el flujo de implementación:
1. Inicio: historia de usuario
2. Análisis de jerarquías y reglas de negocio
3. Diseño POO
4. Codificación en Python
5. Poblamiento de datos
6. Vista web
7. Fin

### Módulo `app.py`
Aplicación Streamlit que:
- Construye la plantilla de personal
- Valida cupos por área
- Genera tabla HTML con información de trabajadores
- Renderiza el flujograma del proceso

## 💡 Conceptos Implementados

- **Programación Orientada a Objetos**: Herencia, encapsulamiento (getters/setters), polimorfismo
- **Validación de datos**: Verificación de reglas de negocio (cupos por área)
- **Estructuras de datos**: Uso de listas de objetos y referencias bidireccionales
- **Generación dinámica de HTML**: Tablas construidas mediante bucles sobre colecciones

## 📝 Notas

- Las consultas sobre jefe inmediato utilizan referencias de objetos, permitiendo navegación jerárquica
- El sistema escapa caracteres especiales en HTML para evitar vulnerabilidades
- La validación de cupos se realiza al iniciar la aplicación mediante aserciones

---

**Versión**: 1.0  
**Última actualización**: Marzo 2026
