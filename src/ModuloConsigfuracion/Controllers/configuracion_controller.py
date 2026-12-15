"""
Autor:  Inigo Iturriagaetxebarria
Fecha:  11/11/2026
Comentarios:
    Controlador del módulo de configuración.
"""
import os
import sys
import copy

from PyQt6.QtCore import QProcess
from PyQt6.QtWidgets import QApplication, QFrame, QMessageBox

import globales
from CustomControls.boton_lateral import BotonLateral
from Main.Controllers.base_controller import BaseController
from Main.Model.DAO.cuenta_dao import CuentaDAO
from Main.Model.Entities.cuenta_entity import CuentaEntity
from ModuloConsigfuracion.Models.DAO.unidad_kh_dao import UnidadesKHDAO
from ModuloConsigfuracion.Models.DAO.unidades_caudal_dao import \
    UnidadesCaudalDAO
from ModuloConsigfuracion.Models.DAO.unidades_concentracion_dao import \
    UnidadesConcentracionDAO
from ModuloConsigfuracion.Models.DAO.unidades_conductividad_dao import \
    UnidadesConductividadDAO
from ModuloConsigfuracion.Models.DAO.unidades_densidad_dao import \
    UnidadesDensidadDAO
from ModuloConsigfuracion.Models.DAO.unidades_distancia_dao import \
    UnidadesDistanciaDAO
from ModuloConsigfuracion.Models.DAO.configuracion_dao import ConfiguracionDAO
from ModuloConsigfuracion.Models.DAO.unidades_energia_dao import \
    UnidadesEnergiaDAO
from ModuloConsigfuracion.Models.DAO.unidades_gh_dao import UnidadesGHDAO
from ModuloConsigfuracion.Models.DAO.unidades_iluminacion_dao import \
    UnidadesIluminacionDAO
from ModuloConsigfuracion.Models.DAO.unidades_masa_dao import UnidadesMasaDAO
from ModuloConsigfuracion.Models.DAO.unidades_potencia_dao import \
    UnidadesPotenciaDAO
from ModuloConsigfuracion.Models.DAO.unidades_presion_dao import \
    UnidadesPresionDAO
from ModuloConsigfuracion.Models.DAO.unidades_salinidad_dao import \
    UnidadesSalinidadDAO
from ModuloConsigfuracion.Models.DAO.unidades_temperatura_dao import \
    UnidadesTemperaturaDAO
from ModuloConsigfuracion.Models.DAO.unidades_volumen_dao import \
    UnidadesVolumenDAO
from ModuloConsigfuracion.Models.Entities.configuracion_entity import \
    ConfiguracionEntity
from ModuloConsigfuracion.Views.Masters.modulo_configuracion_view import \
    ModuloConfiguracionView
from ModuloMaestro.Model.DAO.acuario_dao import AcuarioDAO
from ModuloMaestro.Model.DAO.proyecto_dao import ProyectoDAO
from Services.Result.result import Result
from Services.Validators.cuenta_validator import CuentaValidator


class ConfiguracionController(BaseController):
    """ Controlador de la vista configuración. """

    def __init__(self, view: ModuloConfiguracionView,
                 dao: ConfiguracionDAO,
                 entity: ConfiguracionEntity):

        # Llama al constructor base
        super().__init__(view, dao, entity)

        # Inicializa las variables
        self.edited_account = copy.deepcopy(globales.CURRENT_ACCOUNT)

        self._combos_config = (
            self._view.frame_cuenta.combo_proyecto,
            self._view.frame_cuenta.combo_acuario,
            self._view.frame_unidades.combo_dimensiones,
            self._view.frame_unidades.combo_volumen,
            self._view.frame_unidades.combo_masa,
            self._view.frame_unidades.combo_temp,
            self._view.frame_unidades.combo_potencia,
            self._view.frame_unidades.combo_energia,
            self._view.frame_unidades.combo_caudal,
            self._view.frame_unidades.combo_presion,
            self._view.frame_unidades.combo_iluminacion,
            self._view.frame_unidades.combo_temp_color,
            self._view.frame_unidades.combo_concentracion,
            self._view.frame_unidades.combo_kh,
            self._view.frame_unidades.combo_gh,
            self._view.frame_unidades.combo_cond,
            self._view.frame_unidades.combo_sal,
            self._view.frame_unidades.combo_densidad,
        )

        # Selecciona el primer frame
        self.select_secction(self._view.section_list[0][0].objectName())

        # Carga los datos de la configuración
        self.load_config_data()

        # Inicializa los handlers
        self.init_handlers()

    def init_handlers(self):
        """ Inicializa los eventos de la vista. """

        # Botones de las secciones
        self._view.button_cuenta.boton.clicked.connect(
            lambda: self.section_click())
        self._view.button_unidades.boton.clicked.connect(
            lambda: self.section_click())

        # Botones del pie de formulario
        self._view.button_cerrar.clicked.connect(
            self.cerrar_formulario
        )
        self._view.button_save.clicked.connect(self.save_config_values)

        # Checkboxes
        self._view.frame_cuenta.check_password.toggled.connect(
            self.check_pwd_changed
        )

        # Eventos de los combos
        ## Botones
        self._view.frame_cuenta.edit_nombre.editingFinished.connect(
            self._on_editing_finished
        )
        self._view.frame_cuenta.edit_apellido_1.editingFinished.connect(
            self._on_editing_finished
        )
        self._view.frame_cuenta.edit_apellido_2.editingFinished.connect(
            self._on_editing_finished
        )
        self._view.frame_cuenta.edit_nick.editingFinished.connect(
            self._on_editing_finished
        )
        self._view.frame_cuenta.edit_password.editingFinished.connect(
            self._on_editing_finished
        )

        ## Cuenta
        self._view.frame_cuenta.combo_proyecto.currentIndexChanged.connect(
            self.on_proyecto_changed)
        self._view.frame_cuenta.combo_proyecto.currentIndexChanged.connect(
            lambda index: self.change_config_value(
                section="cuenta",
                key="proyecto_por_defecto")
        )
        self._view.frame_cuenta.combo_acuario.currentIndexChanged.connect(
            lambda index: self.change_config_value(
                section="cuenta",
                key="acuario_por_defecto")
        )
        ## Unidades
        self._view.frame_unidades.combo_dimensiones.currentIndexChanged.connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="dimension")
        )
        self._view.frame_unidades.combo_volumen.currentIndexChanged.connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="volumen")
        )
        (self._view.frame_unidades.combo_temp.currentIndexChanged
        .connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="temperatura")
        ))
        self._view.frame_unidades.combo_masa.currentIndexChanged.connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="masa")
        )
        self._view.frame_unidades.combo_potencia.currentIndexChanged.connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="potencia")
        )
        self._view.frame_unidades.combo_energia.currentIndexChanged.connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="energia")
        )
        self._view.frame_unidades.combo_caudal.currentIndexChanged.connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="caudal")
        )
        self._view.frame_unidades.combo_presion.currentIndexChanged.connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="presion")
        )
        (self._view.frame_unidades.combo_iluminacion.currentIndexChanged
        .connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="iluminacion")
        ))
        (self._view.frame_unidades.combo_temp_color.currentIndexChanged
        .connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="temperatura_color")
        ))
        (self._view.frame_unidades.combo_concentracion.currentIndexChanged
        .connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="concentracion")
        ))
        self._view.frame_unidades.combo_kh.currentIndexChanged.connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="dureza_carbonatos")
        )
        self._view.frame_unidades.combo_gh.currentIndexChanged.connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="dureza_general")
        )
        self._view.frame_unidades.combo_cond.currentIndexChanged.connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="conductividad")
        )
        self._view.frame_unidades.combo_sal.currentIndexChanged.connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="salinidad")
        )
        self._view.frame_unidades.combo_densidad.currentIndexChanged.connect(
            lambda index: self.change_config_value(
                section="unidades",
                key="densidad")
        )

    def _on_editing_finished(self):
        edit = self.sender()
        match edit.control_name:
            case "nombre":
                self.edited_account.nombre = edit.value()
            case "primer_apellido":
                self.edited_account.apellido1 = edit.value()
            case "segundo_apellido":
                self.edited_account.apellido2 = edit.value()
            case "nick_usuario":
                self.edited_account.nick = edit.value()
            case "contrasena":
                self.edited_account.password = edit.text()
            case _:
                pass

    def check_pwd_changed(self):
        check = self.sender()

        # Cambiamos la cuenta
        self.edited_account.has_password = (
            self._view.frame_cuenta.check_password.isChecked()
        )

        # Controlamos el estado de los controles subyacentes
        if check.isChecked():
            self._setDisabledControl(
                layout=self._view.frame_cuenta.layout_password_1,
                disabled=False
            )
            self._setDisabledControl(
                layout=self._view.frame_cuenta.layout_password_2,
                disabled=False
            )
        else:
            self._setDisabledControl(
                layout=self._view.frame_cuenta.layout_password_1,
                disabled=True
            )
            self._setDisabledControl(
                layout=self._view.frame_cuenta.layout_password_2,
                disabled=True
            )

    def cerrar_formulario(self):
        """ Cierra el formulario. """

        # Detecta los cambios realizados en la configuracxión
        if (globales.CONFIG_MANAGER.has_changes()
                or globales.CURRENT_ACCOUNT.has_password != self.edited_account):
            res = QMessageBox.question(
                self._view,
                self._view.window_title,
                (
                    "SE HAN REALIZADO CAMBIOS EN LA CONFIGURACIÓN.\n"
                    "¿DESEA SALIR SIN GUARDAR CAMBIOS?"
                ),
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.Yes
            )

            if res == QMessageBox.StandardButton.Yes:
                self._view.close()
            else:
                return

    def save_config_values(self):
        """ Guarda los valores de configuración. """

        # Inicialmos las variables
        bool_account = False
        bool_config = False

        # Valida la vista
        val = self.validate_view()
        if not val.is_success:
            QMessageBox.warning(
                self._view,
                self._view.window_title,
                val.error_msg
            )
            return

        # Si hay cambios se actualizan los datos de la cuenta
        if globales.CURRENT_ACCOUNT != self.edited_account:
            bool_account = self.save_account(self.edited_account)

        # Si hay cambio sen el resto de las configuraciones, se actualiza el
        # JSON
        if globales.CONFIG_MANAGER.has_changes():
            bool_config = self.save_units()

        # Si se ha escrito alguna de las configuraciones, se solicita el
        # reinicio de la aplicación.
        if bool_account or bool_config:
            res = QMessageBox.question(
                self._view,
                self._view.window_title,
                ("PARA QUE LOS CAMBIOS SEAN EFECTIVOS, DEBE REINICIAR LA "
                 "APLICACIÓN.\n¿DESEA REINICIAR LA APLICACIÓN?"),
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.Yes,
            )

            if res == QMessageBox.StandardButton.Yes:
                self.restart_application()

    def validate_view(self) -> Result:
        """ Valida el formulario. """

        # Válida el nombre de la Cuenta
        res = CuentaValidator.validate_nombre(
            self._view.frame_cuenta.edit_nombre
        )

        if not res.is_success:
            self._view.frame_cuenta.edit_nombre.setFocus()
            return res

        # Valida el primer apellido de la Cuenta
        res = CuentaValidator.validate_primer_apellido(
            self._view.frame_cuenta.edit_apellido_1
        )

        if not res.is_success:
            self._view.frame_cuenta.edit_apellido_1.setFocus()
            return res

        # Valida el segundo apellido de la Cuenta
        res = CuentaValidator.validate_segundo_apellido(
            self._view.frame_cuenta.edit_apellido_2
        )

        if not res.is_success:
            self._view.frame_cuenta.edit_ancho.edit_apellido_2.setFocus()
            return res

        # Válida el nick de la Cuenta
        res = CuentaValidator.validate_nick(
            self._view.frame_cuenta.edit_nick
        )

        if not res.is_success:
            self._view.frame_cuenta.edit_nick.setFocus()
            return res

        # Valida la contraseña
        res = CuentaValidator.validate_password(
            edit_pwd1=self._view.frame_cuenta.edit_password,
            edit_pwd2=self._view.frame_cuenta.edit_password_2,
            check_pwd=self._view.frame_cuenta.check_password
        )

        if not res.is_success:
            self._view.frame_cuenta.edit_password.setFocus()
            return res

        return Result.success(0)

    def save_account(self, ent: CuentaEntity) -> bool:
        """
        Guarda los valores de la cuenta en la base de datos.
        :param ent: CuentaEntity a guardar.
        :returns bool: True si se modifica la cuenta y False si se produce
            un error
        """

        res = CuentaDAO().update(ent)
        if not res.is_success:
            QMessageBox.warning(
                self._view,
                self._view.window_title,
                res.error_msg
            )
            return False
        else:
            return True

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

    def save_units(self) -> bool:
        """
        Guarda la configuración en el archivo JSON.
        :param to_exit: Booleano que indica si se sale de la aplicación.
        """

        # Guarda el archivo
        if not globales.CONFIG_MANAGER.save():
            QMessageBox.warning(
                self._view,
                self._view.window_title,
                "ERROR EN EL GUARDADO DE LA CONFIGURACIÓN"
            )
            return False
        else:
            return True

        # if to_exit:
        #     QApplication.quit()
        # else:
        #     res = QMessageBox.question(
        #         self._view,
        #         self._view.window_title,
        #         ("PARA QUE LOS CAMBIOS SEAN EFECTIVOS, DEBE REINICIAR LA "
        #          "APLICACIÓN.\n¿DESEA REINICIAR LA APLICACIÓN?"),
        #         QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        #         QMessageBox.StandardButton.Yes,
        #     )
        #
        #     if res == QMessageBox.StandardButton.Yes:
        #         self.reiniciar_programa()

    def change_config_value(self, section, key):
        combo = self.sender()
        value = combo.currentData()

        if not value:
            return

        globales.CONFIG_MANAGER.set_value(
            section=section,
            key=key,
            value=value
        )

    def on_proyecto_changed(self, index: int):
        """ Se ejecuta cuando se cambia el valor del proyecto por defecto. """

        if index == -1:
            return

        combo = self._view.frame_cuenta.combo_acuario

        self._load_combo(
            combo=combo,
            worker_fn=lambda: AcuarioDAO().get_list_combo_by_project(
                int(globales.CONFIG_MANAGER.get_value(
                    "cuenta",
                    "proyecto_por_defecto")
                )
            ),
            data=globales.CONFIG_MANAGER.get_value(
                "cuenta",
                "acuario_por_defecto"
            )
        )

    def section_click(self):
        """
        Cuando se pulsa en una de las secciones a traves del menú lateral.
        """

        button = self.sender()
        lateral_button = button.parentWidget()

        control_name = lateral_button.objectName()

        self.select_secction(control_name)

    def select_secction(self, control_name: str):
        """
        Selecciona la sección de la configuración.
        :param control_name: Nombre del botón de sección.
        """

        # Desactiva las secciones
        for i in range(self._view.layout_controls.count()):
            widget = self._view.layout_controls.itemAt(i).widget()

            if isinstance(widget, QFrame):
                widget.hide()

        # Activa el botón que se ha pulsado
        for i in range(self._view.menu_layout.count()):
            widget = self._view.menu_layout.itemAt(i).widget()

            if isinstance(widget, BotonLateral):
                widget.set_inactive()

        # Señala el botón con el nombre 'control_name'
        for button, frame in filter(
                lambda section: section[0].objectName() in [control_name],
                self._view.section_list
        ):
            button.set_active()
            frame.show()

    def load_combos_async(self):
        """ Carga todos los combos de forma asíncrona. """

        for combo in self._combos_config:
            match combo.objectName():
                case "combo_dimensiones":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesDistanciaDAO().get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "dimension"
                        )
                    )
                case "combo_volumen":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesVolumenDAO().get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "volumen"
                        )
                    )
                case "combo_masa":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesMasaDAO().get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "masa"
                        )
                    )
                case "combo_temp":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesTemperaturaDAO().get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "temperatura"
                        )
                    )
                case "combo_potencia":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesPotenciaDAO()
                        .get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "potencia"
                        )
                    )
                case "combo_energia":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesEnergiaDAO(

                        ).get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "energia"
                        )
                    )
                case "combo_caudal":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesCaudalDAO(

                        ).get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "caudal"
                        )
                    )
                case "combo_presion":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesPresionDAO(

                        ).get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "presion"
                        )
                    )
                case "combo_iluminacion":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesIluminacionDAO()
                        .get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "iluminacion"
                        )
                    )
                case "combo_temp_color":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesTemperaturaDAO()
                        .get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "temperatura_color"
                        )
                    )
                case "combo_concentracion":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesConcentracionDAO()
                        .get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "concentracion"
                        )
                    )
                case "combo_kh":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesKHDAO()
                        .get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "dureza_carbonatos"
                        )
                    )
                case "combo_gh":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesGHDAO().get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "dureza_general"
                        )
                    )
                case "combo_cond":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesConductividadDAO()
                        .get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "conductividad"
                        )
                    )
                case "combo_sal":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesSalinidadDAO()
                        .get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "salinidad"
                        )
                    )
                case "combo_densidad":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: UnidadesDensidadDAO()
                        .get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "unidades",
                            "densidad"
                        )
                    )
                case "combo_proyecto":
                    self._load_combo(
                        combo=combo,
                        worker_fn=lambda: ProyectoDAO()
                        .get_list_combo(),
                        data=globales.CONFIG_MANAGER.get_value(
                            "cuenta",
                            "proyecto_por_defecto"
                        )
                    )

    def load_config_data(self):
        """
        Carga los datos de configuración.
        """

        # Carga de los datos de la cuenta
        self.load_account_data()

        # Carga asíncrona de los datos de los combos
        self.load_combos_async()

    def load_account_data(self):
        """
        Carga los datos de la cuenta dew usuario.
        """

        # Nombre
        self._view.frame_cuenta.edit_nombre.setValue(
            globales.CURRENT_ACCOUNT.nombre
        )

        # Primer apellido
        self._view.frame_cuenta.edit_apellido_1.setValue(
            globales.CURRENT_ACCOUNT.apellido1
        )

        # Segundo apellido
        self._view.frame_cuenta.edit_apellido_2.setValue(
            globales.CURRENT_ACCOUNT.apellido2
        )

        # Nick del usuario
        self._view.frame_cuenta.edit_nick.setValue(
            globales.CURRENT_ACCOUNT.nick
        )

        # Necesita contraseña
        self._view.frame_cuenta.check_password.setChecked(
            bool(globales.CURRENT_ACCOUNT.has_password)
        )

    def restart_application(self):
        """ Reinicia la aplicación con otra instancia de la aplicación. """

        # Inicia una nueva instancia con el mismo ejecutable y argumentos
        QProcess.startDetached(sys.executable,
                               [os.path.abspath(sys.argv[0])] + sys.argv[1:])
        QApplication.quit()

    def show(self):
        """ Abre la vista """

        self._view.show()
        self._center_window()
