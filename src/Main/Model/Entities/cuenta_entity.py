"""
Autor:      Inigo Iturriagaetxebarria
Fecha:      15/09/2025
Comentarios:
    Módulo que contiene la entidad CUENTA
"""
from dataclasses import dataclass

from ModuloMaestro.Model.Entities.base_entity import BaseEntity


@dataclass
class CuentaEntity(BaseEntity):
    """ Entidad de cuenta. """

    id: int | None = None
    num: int | None = None
    nombre: str | None = None
    apellido1: str | None = None
    apellido2: str | None = None
    nick: str | None = None
    has_password: bool = False
    password: str | None = None

    def __str__(self):
        return f"{self.apellido1.upper()} {self.apellido2.upper()}, " \
               f"{self.nombre.upper()}"

    def __eq__(self, other):
        if not isinstance(other, CuentaEntity):
            return NotImplemented

        return (self.nombre == other.nombre
                and self.apellido1 == other.apellido1
                and self.apellido2 == other.apellido2
                and self.nick == other.nick
                and self.has_password == other.has_password)

    def __hash__(self):
        return hash((
            self.nombre,
            self.apellido1,
            self.apellido2,
            self.nick,
            self.has_password
        ))
