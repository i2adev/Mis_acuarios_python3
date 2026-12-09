"""
Autor:      Inigo Iturriagaetxebarria
Fecha:      18/09/2025
Comentarios:
    Módulo que contiene la clase controladora del formulario de login.
"""

from PyQt6.QtWidgets import (QWidget, QMessageBox, QComboBox)

import globales
from Main.Model.DAO.cuenta_dao import CuentaDAO
from Main.Model.Entities.cuenta_entity import CuentaEntity
from Main.Controllers.base_controller import BaseController
from Services.Result.result import Result
from Main.Views.login_dialog import LoginDialog


class LoginDialogController(BaseController):
    """ Controlador del diálogo de usuario. """

    def __init__(self, view: LoginDialog, dao: CuentaDAO,
                 mod: CuentaEntity):
        """
        Constructor base

        Parámetros:
        :param view: Vista tipo Usuario
        :param dao: DAO de la entidad UrnaDAO
        :param mod: Modelo de la entidad CuentaEntity
        """

        # inicializamos la vista y pasamos al constructor padre
        super().__init__(view, dao, mod)

        # Atributos
        self.cuenta_result = None

        # Inicializamos los eventos
        self.init_basic_handlers()

    def init_basic_handlers(self):
        """
        Inicializa los eventos de los widgets de la vista.
        """

        self.init_imput_handlers()

        if isinstance(self._view, LoginDialog):
            self.init_dialog_handlers()

    def init_dialog_handlers(self):
        """ Inicializa los controles del cuadro de diálogo. """

        # Botones
        self._view.button_entrar.clicked.connect(self.button_entrar_click)
        self._view.button_cancel.clicked.connect(self.dialog_cancel)

    def init_imput_handlers(self):
        """ Inicializa los controles de entrada. """

        # Controles de entrada de texto
        for widget in self._view.findChildren(QWidget):
            if isinstance(widget, self._text_widgets):
                widget.installEventFilter(self)
            if isinstance(widget, QComboBox):
                widget.installEventFilter(self)

    def get_user_by_nick(self, nick: str) -> Result:
        """ Devuelve el usuario con el nick suministrado. """

        # Obtenemos el usuario con el nick
        res = self._dao.get_validated_account(nick)

        if not res.is_success:
            return res

        if not res.value:
            return Result.failure("NO SE HAN PODIDO OBTENER LAS CREDENCIALES "
                                  "CON EL NICK Y CONTRASEÑA ESPECIFICADOS")

        return res

    def button_entrar_click(self):
        """ Se acepta el diálogo. """

        nick = self._view.edit_nick.text()
        pwd = self._view.edit_password.text()

        # Chequea que ambos campos están rellenados
        if not nick or not pwd:
            QMessageBox.information(
                self._view,
                "LOGIN DE USUARIO",
                "SE DEBEN RELLENAR AMBOS CAMPOS"
            )
            return

        # Obtiene el usuario con el nick
        res = self._dao.get_validated_account(nick, pwd)

        if not res.is_success:
            QMessageBox.information(
                self._view,
                "LOGIN DE USUARIO",
                res.error_msg
            )
            self._clean_view(self._view.edit_nick)
            return

        globales.CURRENT_USER = res.value

        self._view.accept()

    def _get_cuenta(self):
        """ Devuelve la categoría de filtro resultante. """

        return self.cuenta_result

    def dialog_cancel(self):
        """ Cancela el diálogo. """

        self._view.reject()

    def show_modal(self):
        """ Abre la ventana. """

        if self._view.exec():
            # Obtenemos la subcategoría de acuario
            cuenta = self._get_cuenta()
            return Result.success(cuenta)
        else:
            return Result.failure("EL USUARIO CANCELO LA INSERCIÓN")
