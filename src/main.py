"""
Autor:      Inigo Iturriagaetxebarria
Fecha:      02/06/2025
Comentarios:
    Fichero que contiene el método main(), que es la entrada al
    programa. Este método da estilo a la aplicación y abre la ventana
    principal.
"""

import sys
import traceback
from pathlib import Path

from PyQt6.QtGui import QFontDatabase, QIcon
from PyQt6.QtWidgets import QApplication, QMessageBox

import globales
from Main.Controllers.cuenta_controller import CuentaDialogController
from Main.Controllers.login_controller import LoginDialogController
from Main.Model.DAO.base_dao import BaseDAO
from Main.Views.cuenta_dialog import CuentaDialog
from Main.main_view_controller import MainViewController
from Main.Model.DAO.cuenta_dao import CuentaDAO
from Main.Model.Entities.cuenta_entity import CuentaEntity
from Main.Views.login_dialog import LoginDialog
import os

# Versión del programa
__version__ = "0.52.4"

from ModuloMaestro.Controllers.acuario_dialog_controller import \
    AcuarioDialogController
from ModuloMaestro.Controllers.proyecto_dialog_controller import \
    ProyectoDialogController
from ModuloMaestro.Model.DAO.acuario_dao import AcuarioDAO
from ModuloMaestro.Model.DAO.proyecto_dao import ProyectoDAO
from ModuloMaestro.Model.Entities.acuario_entity import AcuarioEntity
from ModuloMaestro.Model.Entities.proyecto_entity import ProyectoEntity
from ModuloMaestro.Views.Dialogs.acuario_dialog import AcuarioDialog
from ModuloMaestro.Views.Dialogs.proyecto_dialog import ProyectoDialog
from Services.ConfigManager.config_manager import ConfigManager
from Services.Result.result import Result


def excepthook(exc_type, exc_value, exc_traceback):
    """
    Muestra en consola cualquier excepción no capturada,
    incluso las que ocurren dentro del event loop de Qt.
    """
    print(
        "".join(traceback.format_exception(exc_type, exc_value, exc_traceback))
    )
    sys.exit(1)


sys.excepthook = excepthook


# Entrada al programa
def main():
    """ Punto de entrada a la aplicación """

    __version__ = "0.52.4"

    # ELimina la característica de DirectDraw en windows
    os.environ["QT_QPA_PLATFORM"] = "windows:nodirectwrite"

    app = QApplication(sys.argv)
    app.setWindowIcon(
        QIcon(str(Path(globales.PATH_IMAGES) / "Window_icon.png"))
    )

    def resource_path(relative_path):
        """Devuelve la ruta absoluta al recurso, compatible con PyInstaller."""
        base_path = getattr(sys, '_MEIPASS', Path(__file__).parent)
        return Path(base_path) / relative_path

    # Carga la configuración
    globales.CONFIG_MANAGER = ConfigManager()

    # Cargar el estilo
    qss_path = resource_path("Resources/Styles/main_style.qss")
    with open(qss_path, "r", encoding="utf-8") as f:
        style = f.read()
        app.setStyleSheet(style)

    # Mostramos las rutas de los recursos
    print("\nRutas de recursos:")
    print(f"✅ {globales.PATH_RESOURCES}")
    print(f"✅ {globales.PATH_IMAGES}")
    print(f"✅ {globales.PATH_FONTS}")
    print(f"✅ {globales.PATH_STYLES}")
    print()

    # Carga las fuentes desde el recurso
    _ = load_directory_fonts(globales.PATH_FONTS)

    # limpia la base de datos
    # clean_db()

    # Se implementa la copia de la base de datos a fichero sql
    # backup_db()

    # Inicializa la aplicación
    init_app()

    ctrl = MainViewController()
    ctrl.show()

    sys.exit(app.exec())


def login_account():
    """ Logging en la cuenta. """

    view = LoginDialog()
    dao = CuentaDAO()
    mod = CuentaEntity()
    ctrl = LoginDialogController(view, dao, mod)
    res = ctrl.show_modal()

    if not res.is_success:
        QMessageBox.information(
            None,
            "LOGIN",
            f"HA CANCELADO EL LOGIN.\nSE CERRARÁ LA APLICACIÓN."
        )
        sys.exit(0)

    # if res.is_success:
    #     QMessageBox.information(
    #         None,
    #         "LOGIN",
    #         f"ACCESO PERMITIDO A '{globales.CURRENT_ACCOUNT.nick}'."
    #     )


def init_app():
    """ Inicializa los datos de la aplicación. """

    # Inicializa una cuenta
    account_init()

    # Login
    if globales.CURRENT_ACCOUNT.has_password:
        login_account()

    # Inicializa un proyecto
    project_init()

    # Inicializa un acuario
    acuario_init()

    # Chequea si la configuración contiene cambios
    if globales.CONFIG_MANAGER.has_changes():
        globales.CONFIG_MANAGER.save()


def load_directory_fonts(dir_path: str) -> list:
    directory = Path(dir_path)
    loaded_fonts = []

    # 1. Verificar si la carpeta existe para evitar errores previos
    if not directory.exists():
        print(f"⚠️ La carpeta no existe: {dir_path}")
        return []

    print("Tipos de letra cargados:")
    # Carga las fuentes del directorio
    for file in directory.glob("*.[to]tf"):
        # 2. Usar resolve() para enviar la ruta absoluta completa y evitar fallos de lectura
        absolute_path = str(file.resolve())
        font_id = QFontDatabase.addApplicationFont(absolute_path)

        if font_id != -1:
            families = QFontDatabase.applicationFontFamilies(font_id)
            if families:
                family = families[0]
                loaded_fonts.append(family)
                print(f"✅ Fuente cargada: {family}")
        else:
            # Si el error persiste aquí, el archivo .ttf está corrupto o bloqueado
            print(f"❌ Error al cargar: {file.name}")

    # 3. Devuelve la lista de fuentes
    return loaded_fonts


def clean_db():
    """ Limpia la base de datos eliminando todos los datos. """

    msg = BaseDAO.clean_database()
    if msg.is_success:
        res = BaseDAO.fill_essential_info()
        if not res.is_success:
            QMessageBox.information(
                None,
                "LIMPIEZA DE BASE DE DATOS",
                res.error_msg
            )
            return

        QMessageBox.information(
            None,
            "LIMPIEZA DE BASE DE DATOS",
            msg.value
        )
    else:
        QMessageBox.warning(
            None,
            "LIMPIEZA DE BASE DE DATOS",
            msg.error_msg
        )


def backup_db():
    """ Realiza una copia de respaldo de la base de datos. """

    origen = str(Path(__file__).resolve().parent /
                 "Services" / "Database" / "MISACUARIOS.sqlite3")

    destino = str(Path(__file__).resolve().parent /
                  "Services" / "Database" / "Backup.sql")

    if BaseDAO.export_db_sql(origen, destino):
        QMessageBox.information(
            None,
            "BACKUP DE LA BASE DE DATOS",
            f"""
            SE HA COPIADO LA ESTRUCTURA Y LOS DATOS DE LA BASE DE DATOS:
            - ORIGEN:   {origen}
            - DESTINO:  {destino}
            """
        )
    else:
        QMessageBox.warning(
            None,
            "BACKUP DE LA BASE DE DATOS",
            "NO SE HA PODIDO REALIZAR EL BACKUP"
        )


def project_exists() -> Result:
    """
    Determina si ya existe algún proyecto creado.
    :returns: True si hay algún proyecto creado o False si no existe ningún
     proyecto.
    """

    return ProyectoDAO().project_exists()


def account_exists() -> Result:
    """
    Determina si ya existe alguna cuenta creada.
    :returns: True si hay cuenta creada o False si no existe ninguna cuenta.
    """

    return CuentaDAO().account_exists()


def acuario_exists() -> Result:
    """
    Determina si ya existe algún acuario creado.
    :returns: True si hay algún acuario creado o False si no existe ningún
     proyecto.
    """

    return AcuarioDAO().acuario_exists()


def account_init():
    """
    Inicializa la cuenta de usuario.
    """

    # Chequeamos si exista una cuenta
    rec = account_exists()
    if not rec.is_success:
        QMessageBox.warning(
            None,
            "INICIALIZACIÓN DE CUENTA",
            (f"{rec.error_msg}\n"
             "SE CERRARÁ LA APLICACIÓN")
        )
        sys.exit(0)

    if rec.value:
        globales.CURRENT_ACCOUNT = CuentaDAO().get_cuenta().value
    else:
        res = QMessageBox.information(
            None,
            "INICIALIZACIÓN DE CUENTA",
            (
                "NO EXISTE NINGUNA CUENTA.\n"
                "A CONTINUACIÓN SE CREARÁ UNO NUEVO."
            ),
            QMessageBox.StandardButton.Ok,
            QMessageBox.StandardButton.Ok
        )

        if res == QMessageBox.StandardButton.Ok:
            open_cuenta_dialog()


def project_init():
    """
    Inicializa el proyecto.
    :param rep: Result que indica si se ha inicializado el proyecto
    """

    # Se chequea si el proyecto existe
    rep = project_exists()
    if not rep.is_success:
        QMessageBox.warning(
            None,
            "INICIALIZACIÓN DE PROYECTO",
            rep.error_msg
        )
        sys.exit(0)

    # En caso de que no exista
    if not rep.value:
        ques = QMessageBox.information(
            None,
            "INICIALIZACIÓN DE PROYECTO",
            (
                "NO EXISTE NINGÚN PROYECTO.\n"
                "A CONTINUACIÓN SE CREARÁ UNO NUEVO."
            ),
            QMessageBox.StandardButton.Ok,
            QMessageBox.StandardButton.Ok
        )

        if ques == QMessageBox.StandardButton.Ok:
            open_proyecto_dialog()


def acuario_init():
    """
    Inicializa el acuario.
    :param rea: Result que indica si existe algún acuario creado.
    """

    # Chequea sí existe algún acuario
    rea = acuario_exists()
    if not rea.is_success:
        QMessageBox.warning(
            None,
            "INICIALIZACIÓN DE ACUARIO",
            rea.error_msg
        )
        sys.exit(0)

    # En caso de que no exista
    if not rea.value:
        ques = QMessageBox.information(
            None,
            "INICIALIZACIÓN DE ACUARIO",
            (
                "NO EXISTE NINGÚN ACUARIO\n"
                "A CONTINUACIÓN SE CREARÁ UNO NUEVO."
            ),
            QMessageBox.StandardButton.Ok,
            QMessageBox.StandardButton.Ok
        )

        if ques == QMessageBox.StandardButton.Ok:
            id_proyecto = globales.CONFIG_MANAGER.get_value(
                section="cuenta",
                key="proyecto_por_defecto",
            )
            open_acuario_dialog(id_proyecto)


def open_proyecto_dialog():
    """ Abrimos el diálogo del proyecto. """

    # Configuramos el CONTROLADOR
    view = ProyectoDialog("CREAR PROYECTO")
    dao = ProyectoDAO()
    mod = ProyectoEntity()

    ctrl = ProyectoDialogController(view, dao, mod)

    # Muestra el diálogo
    res = ctrl.show_modal()
    if not res.is_success:
        QMessageBox.warning(
            None,
            "INICIALIZACIÓN DE PROYECTO",
            res.error_msg
        )
        sys.exit(0)
    else:
        globales.CONFIG_MANAGER.set_value(
            section="cuenta",
            key="proyecto_por_defecto",
            value=res.value.id,
        )


def open_cuenta_dialog():
    """ Abrimos el diálogo de creación de cuenta. """

    # Configuramos el CONTROLADOR
    view = CuentaDialog("CREAR CUENTA DE USUARIO")
    dao = CuentaDAO()
    mod = CuentaEntity()

    ctrl = CuentaDialogController(view, dao, mod)

    # Muestra el diálogo
    res = ctrl.show_modal()

    if not res.is_success:
        QMessageBox.warning(
            None,
            "INICIALIZACIÓN DE CUENTA",
            res.error_msg
        )
        sys.exit(0)
    else:
        if ent := res.value:
            globales.CURRENT_ACCOUNT = ent


def open_acuario_dialog(id_proyecto: int):
    """ Abrimos el diálogo del acuario. """

    # Configuramos el CONTROLADOR
    view = AcuarioDialog("CREAR ACUARIO")
    dao = AcuarioDAO()
    mod = AcuarioEntity()

    ctrl = AcuarioDialogController(view, dao, mod)
    view.frame.combo_proyecto.setValue(id_proyecto)

    # Muestra el diálogo
    res = ctrl.show_modal()
    if not res.is_success:
        QMessageBox.warning(
            None,
            "INICIALIZACIÓN DE ACUARIO",
            res.error_msg
        )
        sys.exit(0)
    else:
        globales.CONFIG_MANAGER.set_value(
            section="cuenta",
            key="acuario_por_defecto",
            value=res.value.id,
        )


if __name__ == "__main__":
    main()
