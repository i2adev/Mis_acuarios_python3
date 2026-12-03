"""
Autor:      Inigo Iturriagaetxebarria
Fecha:      13/05/2026
Comentarios:
    Módulo que contiene la clase controladora del módulo proyecto.
"""
from typing import Any

from PyQt6.QtWidgets import QMessageBox

import globales
from Main.Controllers.base_controller import BaseController
from ModuloMaestro.Controllers.proyecto_dialog_controller import \
    ProyectoDialogController
from ModuloMaestro.Model.DAO.proyecto_dao import ProyectoDAO
from ModuloMaestro.Model.Entities.proyecto_entity import ProyectoEntity
from ModuloMaestro.Views.Dialogs.proyecto_dialog import ProyectoDialog
from ModuloProyecto.Models.DAO.tarjeta_acuario_dao import TarjetaAcuarioDAO
from ModuloProyecto.Models.DAO.tarjeta_proyecto_dao import TarjetaProyectoDAO
from ModuloProyecto.Models.Entities.tarjeta_acuaerio_entity import \
    TarjetaAcuarioEntity
from ModuloProyecto.Models.Entities.tarjeta_proyecto_entity import \
    TarjetaProyectoEntity
from ModuloProyecto.Views.Forms.tarjeta_acuario_form import TarjetaAcuarioFrame
from ModuloProyecto.Views.Forms.tarjeta_proyecto_form import \
    TarjetaProyectoFrame
from ModuloProyecto.modulo_proyecto_view import ModuloProyectoView


class ModuloProyectoController(BaseController):
    """
    Clase controladora que maneja los eventos del formulario del modulo 
    maestro.
    """

    def __init__(self, id_proyecto: int, id_acuario: int):
        """
        Constructor de clase.
        :param id_proyecto: Identificador del proyecto a cargar
        :param id_acuario: Identificador del acuario a cargar
        """

        # Inicializa lkas variables
        self.id_proyecto = id_proyecto
        self.id_acuario = id_acuario

        # Inicializa la vista, la entidad y los DAOs
        self._view = ModuloProyectoView("MÓDULO PROYECTO")
        self._dao = ProyectoDAO()
        self._mod = ProyectoEntity()

        # Llama al constructor base
        super().__init__(self._view, self._dao, self._mod)

        # Cargamos los proyectos
        proyectos = self.get_proyecto_entities()
        self.proyecto_frames = self.crear_tarjetas_proyecto(proyectos)

        # Cargamos los acuarios
        acuarios = self.get_acuario_entities(self.id_proyecto)
        self.acuario_frames = self.crear_tarjetas_acuario(acuarios)

        # Añadimos las tarjetas al formulario
        self.add_tarjetas_proyecto(self.proyecto_frames)
        self.add_tarjetas_acuario(self.acuario_frames)

        # Inicializa los eventos
        self.init_handlers()

    def get_acuario_entities(self, idp: int) -> list[TarjetaAcuarioEntity]:
        """
        Obtiene las entidades de las tarjetas de los acuarios.
        :param idp: Identificador del proyecto de los acuarios a cargar.
        :return: Lista de las entidades de las tarjetas de acuario.
        """
        self._daoTarjetaAcuario = TarjetaAcuarioDAO()
        acuarios = (self._daoTarjetaAcuario.get_acuarios_by_project(idp)
                    .value)
        return acuarios

    def get_proyecto_entities(self) -> list[TarjetaProyectoEntity]:
        """
        Obtiene la lista de las entidades del tipo tarjeta de proyecto.
        :return: Lista de las entidades del tipo tarjeta de proyecto.
        """
        self._daoTarjetaProyecto = TarjetaProyectoDAO()
        proyectos = (self._daoTarjetaProyecto.get_proyectos()
                     .value)
        return proyectos

    def init_handlers(self):
        """ Inicializa los handlers. """

        # Botones de la barra de menú
        self._view.button_menu_cerrar.clicked.connect(
            lambda: self._view.close()
        )

    def crear_tarjetas_acuario(self, acuarios:
    list[TarjetaAcuarioEntity]) -> list[TarjetaAcuarioFrame]:
        """
        Crea una lista de tarjetas de acuario para que se pueda mostrar en
        el formulario.
        :param acuarios: lista de las entidades  tarjetas de acuario.
        :return: lista de tarjetas de acuario widgets.
        """

        tarjetas = []
        for acuario in acuarios:
            tarjetas.append(TarjetaAcuarioFrame(acuario))

        return tarjetas

    def crear_tarjetas_proyecto(self, proyectos:
    list[TarjetaProyectoEntity]) -> list[TarjetaProyectoFrame]:
        """
        Crea una lista de tarjetas de proyecto para que se pueda mostrar en
        el formulario.
        :param proyectos: lista de las entidades  tarjetas de proyecto.
        :return: lista de tarjetas de proyecto widgets.
        """

        tarjetas = []
        for proyecto in proyectos:
            tarjetas.append(TarjetaProyectoFrame(proyecto))

        return tarjetas

    def add_tarjetas_acuario(self, tarjetas: list[TarjetaAcuarioFrame]):
        """
        Añade las tarjetas al formulario.
        :param tarjetas: Lista de tarjetas de acuario.
        :return: None
        """

        for tarjeta in tarjetas:
            self._view.layout_acuario.addWidget(tarjeta)

    def add_tarjetas_proyecto(self, tarjetas: list[TarjetaProyectoFrame]):
        """
        Añade las tarjetas al formulario.
        :param tarjetas: Lista de tarjetas de proyecto.
        :return: None
        """

        for tarjeta in tarjetas:
            self._view.layout_proyecto.addWidget(tarjeta)

    def select_current_project(self, id_project: int) -> None:
        """
        Selecciona la tarjeta del proyecto.
        :param id_project: Id del proyecto a seleccionar.
        :return: None
        """

        # self.id_proyecto = id_project

        for proyecto in self.proyecto_frames:
            print()

            if id_project == self.id_proyecto:
                proyecto.label_selected.setVisible(True)
                break

    def select_current_acuarium(self, id_acuarium: int) -> None:
        """
        Selecciona la tarjeta del acuario.
        :param id_acuarium: Id del acuario a seleccionar.
        :return: None
        """

        for acuario in self.acuario_frames:
            if acuario.id == id_acuarium:
                acuario.label_selected.setVisible(True)
                break

    # def _open_proyecto_dialog(self):
    #     """ Abrimos el diálogo de la urna. """
    #
    #     # Configuramos el CONTROLADOR
    #     view = ProyectoDialog("CREAR PROYECTO")
    #     dao = ProyectoDAO()
    #     mod = ProyectoEntity()
    #
    #     ctrl = ProyectoDialogController(view, dao, mod)
    #
    #     # Muestra el diálogo
    #     res = ctrl.show_modal()
    #     if res.is_success:
    #         self.id_proyecto = res.value.id
    #         entities = self.get_proyecto_entities()
    #         self.proyecto_frames = self.crear_tarjetas_proyecto(entities)
    #         self.add_tarjetas_proyecto(self.proyecto_frames)
    #         self.select_current_project(self.id_proyecto)
    #         globales.CONFIG_MANAGER.set_value(
    #             section="cuenta",
    #             key="proyecto_por_defecto",
    #             value=self.id_proyecto,
    #         )
    #         globales.CONFIG_MANAGER.save()

    def show(self, id_project: int | None = None,
             id_acuarium: int | None = None):
        """ Abre la vista """

        if id_project:
            self.select_current_project(id_project)
        else:
            self.proyecto_frames[0].label_selected.setVisible(True)

        if id_acuarium:
            self.select_current_acuarium(id_acuarium)
        else:
            self.acuario_frames[0].label_selected.setVisible(True)

        self._view.show()

    # def initialize_project(self) -> bool:
    #     """
    #     Inicializa un nuevo proyecto en caso de que no exista ninguno.
    #     :return: Devuelve False en caso de que no se inicializa ningún
    #      proyecto y True en caso de que ya exista alguno o se haya creado uno.
    #     """
    #
    #     # ¿Existe algún proyecto?
    #     if not self._dao.project_exists().value:
    #         res = QMessageBox.question(
    #             self._view,
    #             self._view.window_title,
    #             (
    #                 "NO EXISTE NINGÚN PROYECTO\n"
    #                 "¿DESEA CREAR UN NUEVO PROYECTO?"
    #             ),
    #             QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
    #             QMessageBox.StandardButton.Yes
    #         )
    #
    #         if res == QMessageBox.StandardButton.Yes:
    #             self._open_proyecto_dialog()
    #             return True
    #         else:
    #             return False
    #
    #     return True
