"""
Autor:      Inigo Iturriagaetxebarria
Fecha:      19/11/2025
Comentarios:
    Módulo que contiene la entidad filtro.
"""
from dataclasses import dataclass

from ModuloMaestro.Model.Entities.base_entity import BaseEntity


@dataclass
class FiltroEntity(BaseEntity):
    """ Entidad de filtro. """

    # Anotaciones de tipo
    id: int | None = None
    num: int | None = None
    id_tipo: int | None = None
    id_marca: int | None = None
    modelo: str | None = None
    num_serie: str | None = None
    es_thermo: bool = None
    vol_min_acuario: float | None = None
    vol_max_acuario: float | None = None
    caudal: float | None = None
    altura_bombeo: float | None = None
    consumo: float | None = None
    consumo_calentador: float | None = None
    vol_filtrante: float | None = None
    ancho: float | None = None
    fondo: float | None = None
    alto: float | None = None
    fecha_instalacion: int | None = None
    fecha_baja: int | None = None
    motivo_baja: str | None = None
    descripcion: str | None = None
