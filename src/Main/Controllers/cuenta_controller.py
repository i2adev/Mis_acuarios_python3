"""
Autor:      Inigo Iturriagaetxebarria
Fecha:      18/09/2025
Comentarios:
    Módulo que contiene la clase controladora del formulario de login.
"""

from PyQt6.QtWidgets import (QWidget, QMessageBox, QComboBox)

import globales
from Main.Controllers.base_controller import BaseController
from Main.Model.DAO.cuenta_dao import CuentaDAO
from Main.Model.Entities.cuenta_entity import CuentaEntity
from Main.Views.cuenta_dialog import CuentaDialog
from Services.Result.result import Result
from Services.Validators.cuenta_validator import CuentaValidator


class CuentaDialogController(BaseController):
    """ Controlador del diálogo de la cuenta de usuario. """

    def __init__(self, view: CuentaDialog, dao: CuentaDAO,
                 mod: CuentaEntity):
        """
        Constructor base

        Parámetros:
        :param view: Vista tipo Cuenta
        :param dao: DAO de la entidad Cuenta
        :param mod: Modelo de la entidad CuentaEntity
        """

        # inicializamos la vista y pasamos al constructor padre
        super().__init__(view, dao, mod)

        # Desactivamos los campos de contraseña
        self._setDisabledControl(
            layout=self._view.frame.layout_password_1,
            disabled=True
        )
        self._setDisabledControl(
            layout=self._view.frame.layout_password_2,
            disabled=True
        )

        # Inicializamos los eventos
        self.init_basic_handlers()

    def show_modal(self) -> Result:
        """ Abre la centava modal. """

        if self._view.exec():
            # Obtenemos la subcategoría de usuario
            cuenta = self.get_cuenta()
            return Result.success(cuenta)
        else:
            return Result.failure("SE HA CANCELADO LA CREACIÓN DE LA CUENTA.")

    def init_basic_handlers(self):
        """
        Inicializa los eventos de los widgets de la vista.
        """

        self.init_imput_handlers()

        if isinstance(self._view, CuentaDialog):
            self.init_dialog_handlers()

    def init_dialog_handlers(self):
        """ Inicializa los controles del cuadro de diálogo. """

        # Botones
        self._view.button_accept.clicked.connect(self.dialog_accept)
        self._view.button_cancel.clicked.connect(self.dialog_cancel)

        # Checkboxes
        self._view.frame.check_password.toggled.connect(
            self.check_pwd_changed)

    def init_imput_handlers(self):
        """ Inicializa los controles de entrada. """

        # Controles de entrada de texto
        for widget in self._view.findChildren(QWidget):
            if isinstance(widget, self._text_widgets):
                widget.installEventFilter(self)
            if isinstance(widget, QComboBox):
                widget.installEventFilter(self)

    def entity_configuration(self) -> CuentaEntity:
        """ Configura la entidad. """

        ent = CuentaEntity()

        ent.nombre = self._view.frame.edit_nombre.text()
        ent.apellido1 = self._view.frame.edit_apellido_1.text()
        ent.apellido2 = self._view.frame.edit_apellido_2.text()
        ent.nick = self._view.frame.edit_nick.text()
        ent.has_password = self._view.frame.check_password.isChecked()
        if ent.has_password:
            ent.password = self._view.frame.edit_password.text()

        return ent

    def insert(self) -> Result(int):
        """ Inserta un registro en la base de datos. """

        # Validamos el formulario
        val = self.validate_view()

        if not val.is_success:
            return val

        # Configura la entidad
        ent = self.entity_configuration()

        # Inserta el registro
        res_cuenta = self._dao.insert(ent)
        if not res_cuenta.is_success:
            return res_cuenta

        # Limpiamos el formulario
        self._clean_view(self._view.frame.edit_nombre)

        return Result.success(res_cuenta.value)

    def validate_view(self) -> Result:
        """ Valida el formulario. """

        # Válida el nombre de la Cuenta
        res = CuentaValidator.validate_nombre(
            self._view.frame.edit_nombre
        )

        if not res.is_success:
            self._view.frame.edit_nombre.setFocus()
            return res

        # Valida el primer apellido de la Cuenta
        res = CuentaValidator.validate_primer_apellido(
            self._view.frame.edit_apellido_1
        )

        if not res.is_success:
            self._view.frame.edit_apellido_1.setFocus()
            return res

        # Valida el segundo apellido de la Cuenta
        res = CuentaValidator.validate_segundo_apellido(
            self._view.frame.edit_apellido_2
        )

        if not res.is_success:
            self._view.frame.edit_ancho.edit_apellido_2.setFocus()
            return res

        # Válida el nick de la Cuenta
        res = CuentaValidator.validate_nick(
            self._view.frame.edit_nick
        )

        if not res.is_success:
            self._view.frame.edit_nick.setFocus()
            return res

        # Valida la contraseña
        res = CuentaValidator.validate_password(
            edit_pwd1=self._view.frame.edit_password,
            edit_pwd2=self._view.frame.edit_password_2,
            check_pwd=self._view.frame.check_password
        )

        if not res.is_success:
            self._view.frame.edit_password.setFocus()
            return res

        return Result.success(0)

    def check_pwd_changed(self):
        check = self.sender()

        if check.isChecked():
            self._setDisabledControl(
                layout=self._view.frame.layout_password_1,
                disabled=False
            )
            self._setDisabledControl(
                layout=self._view.frame.layout_password_2,
                disabled=False
            )
        else:
            self._setDisabledControl(
                layout=self._view.frame.layout_password_1,
                disabled=True
            )
            self._setDisabledControl(
                layout=self._view.frame.layout_password_2,
                disabled=True
            )

    def dialog_accept(self):
        """ Se acepta el diálogo. """

        # Insertamos el registro
        res = self.insert()

        if not res.is_success:
            QMessageBox.warning(
                self._view,
                self._view.window_title,
                res.error_msg
            )
            return

        # Configuramos la entidad
        self.cuenta_result = CuentaEntity(
            id=res.value,
            num=None,
            nombre=self._view.frame.edit_nombre.text(),
            apellido1=self._view.frame.edit_apellido_1.text(),
            apellido2=self._view.frame.edit_apellido_2.text(),
            nick=self._view.frame.edit_nick.text(),
            password=self._view.frame.edit_password.text(),
        )

        # Aceptamos el diálogo
        self._view.accept()

    def get_cuenta(self):
        """ Devuelve la categoría de filtro resultante. """

        return self.cuenta_result

    def dialog_cancel(self):
        """ Cancela el diálogo. """

        self._view.reject()
