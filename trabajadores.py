"""
Modelo de Recursos Humanos — Business Corporation.
POO: herencia, encapsulamiento, polimorfismo (get_resumen).
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Optional


class Trabajador(ABC):
    """Clase base abstracta para todo el personal."""

    def __init__(
        self,
        nombre: str,
        apellido: str,
        jefe_inmediato: Optional["Trabajador"] = None,
        estado: str = "Activo",
    ) -> None:
        self._nombre = nombre
        self._apellido = apellido
        self._jefe_inmediato = jefe_inmediato
        self._estado = estado

    # --- Getters / Setters (encapsulamiento) ---
    def get_nombre(self) -> str:
        return self._nombre

    def set_nombre(self, valor: str) -> None:
        self._nombre = valor

    def get_apellido(self) -> str:
        return self._apellido

    def set_apellido(self, valor: str) -> None:
        self._apellido = valor

    def get_nombre_completo(self) -> str:
        return f"{self._nombre} {self._apellido}".strip()

    def get_jefe_inmediato_ref(self) -> Optional["Trabajador"]:
        return self._jefe_inmediato

    def set_jefe_inmediato(self, jefe: Optional["Trabajador"]) -> None:
        self._jefe_inmediato = jefe

    def get_estado_codigo(self) -> str:
        return self._estado

    def set_estado(self, valor: str) -> None:
        self._estado = valor

    def get_jefe_inmediato(self) -> str:
        """Retorna la identificación del jefe inmediato (polimorfismo en presentación)."""
        if self._jefe_inmediato is None:
            return "— (sin jefe asignado)"
        return self._jefe_inmediato.get_nombre_completo()

    def get_estado(self) -> str:
        """
        Retorna el estado legible del trabajador.
        TC: Término de contrato, D: Despido, R: Renuncia, Activo en otro caso.
        Usa if y match/case (switch) según el código almacenado.
        """
        codigo = self._estado
        if codigo == "Activo":
            return "Activo"
        if codigo not in ("TC", "D", "R"):
            return codigo
        # Estructura tipo switch (match/case) para códigos de baja
        match codigo:
            case "TC":
                return "Término de contrato (TC)"
            case "D":
                return "Despido (D)"
            case "R":
                return "Renuncia (R)"
            case _:
                return codigo

    @abstractmethod
    def get_resumen(self) -> str:
        """Puesto y rango según el tipo de trabajador."""
        raise NotImplementedError


class Gerente(Trabajador):
    """Gerente general; no tiene jefe inmediato."""

    def __init__(
        self,
        nombre: str,
        apellido: str,
        estado: str = "Activo",
    ) -> None:
        super().__init__(nombre, apellido, jefe_inmediato=None, estado=estado)

    def get_jefe_inmediato(self) -> str:
        return "— (Gerente: no aplica jefe inmediato)"

    def get_resumen(self) -> str:
        return "Puesto: Gerente | Rango: Dirección general"


class JefeArea(Trabajador):
    """Jefe de área; reporta al gerente."""

    def __init__(
        self,
        nombre: str,
        apellido: str,
        nombre_area: str,
        gerente: Gerente,
        estado: str = "Activo",
    ) -> None:
        super().__init__(nombre, apellido, jefe_inmediato=gerente, estado=estado)
        self._nombre_area = nombre_area

    def get_nombre_area(self) -> str:
        return self._nombre_area

    def set_nombre_area(self, valor: str) -> None:
        self._nombre_area = valor

    def get_resumen(self) -> str:
        return (
            f"Puesto: Jefe de área | Rango: Coordinación de área "
            f"({self._nombre_area})"
        )


class Asistente(Trabajador):
    """Asistente; reporta a un jefe de área (máx. 2 por área a nivel de datos)."""

    def __init__(
        self,
        nombre: str,
        apellido: str,
        jefe_area: JefeArea,
        estado: str = "Activo",
    ) -> None:
        super().__init__(nombre, apellido, jefe_inmediato=jefe_area, estado=estado)

    def get_resumen(self) -> str:
        area = self.get_jefe_inmediato_ref()
        nombre_area = (
            area.get_nombre_area()
            if isinstance(area, JefeArea)
            else "área no definida"
        )
        return f"Puesto: Asistente | Rango: Apoyo administrativo ({nombre_area})"


class Tecnico(Trabajador):
    """Personal técnico; reporta a jefe de área; incluye años de experiencia en resumen."""

    def __init__(
        self,
        nombre: str,
        apellido: str,
        jefe_area: JefeArea,
        anios_experiencia: int,
        estado: str = "Activo",
    ) -> None:
        super().__init__(nombre, apellido, jefe_inmediato=jefe_area, estado=estado)
        self._anios_experiencia = anios_experiencia

    def get_anios_experiencia(self) -> int:
        return self._anios_experiencia

    def set_anios_experiencia(self, valor: int) -> None:
        if valor < 0:
            valor = 0
        self._anios_experiencia = valor

    def get_resumen(self) -> str:
        area = self.get_jefe_inmediato_ref()
        nombre_area = (
            area.get_nombre_area()
            if isinstance(area, JefeArea)
            else "área no definida"
        )
        return (
            f"Puesto: Personal técnico | Rango: Especialista operativo ({nombre_area}) "
            f"| Años de experiencia: {self._anios_experiencia}"
        )


def construir_plantilla_personal() -> list[Trabajador]:
    """
    Crea el arreglo (lista) de objetos: 1 gerente, 5 jefes, 1–2 asistentes por jefe,
    y entre 3 y 5 técnicos en total (reglas: ≤2 asistentes y ≤5 técnicos por área).
    """
    gerente = Gerente("Patricia", "Mendoza")

    areas = [
        ("Marketing", "Laura", "Vega"),
        ("Sistemas", "Diego", "Rojas"),
        ("Producción", "Carmen", "Ibáñez"),
        ("Logística", "Andrés", "Paredes"),
        ("Recursos Humanos", "Sofía", "Núñez"),
    ]

    jefes: list[JefeArea] = []
    for nombre_area, nom, ape in areas:
        jefes.append(JefeArea(nom, ape, nombre_area, gerente))

    jm, js, jp, jl, jrh = jefes

    asistentes: list[Asistente] = [
        Asistente("Ana", "Gómez", jm),
        Asistente("Luis", "Torres", jm),
        Asistente("Elena", "Ruiz", js),
        Asistente("Marcos", "Díaz", jp),
        Asistente("Irene", "Soto", jp),
        Asistente("Pablo", "Castro", jl),
        Asistente("Nadia", "Flores", jrh),
    ]

    tecnicos: list[Tecnico] = [
        Tecnico("Bruno", "Silva", jm, 4),
        Tecnico("Valeria", "Ortiz", js, 7),
        Tecnico("Hugo", "Reyes", jp, 2),
        Tecnico("Marta", "Campos", jl, 5),
        Tecnico("Iván", "Medina", jrh, 3),
    ]

    # Un técnico con estado de baja (ejemplo de TC / D / R)
    tecnicos[2].set_estado("R")

    lista: list[Trabajador] = [gerente, *jefes, *asistentes, *tecnicos]
    return lista


def validar_cupos_por_area(jefes: list[JefeArea], todos: list[Trabajador]) -> bool:
    """Verificación condicional (if): máx. 2 asistentes y 5 técnicos por área."""
    for jefe in jefes:
        asist = sum(
            1
            for t in todos
            if isinstance(t, Asistente) and t.get_jefe_inmediato_ref() is jefe
        )
        tecs = sum(
            1
            for t in todos
            if isinstance(t, Tecnico) and t.get_jefe_inmediato_ref() is jefe
        )
        if asist > 2 or tecs > 5:
            return False
    return True
