"""
Autor:      Inigo Iturriagaetxebarria
Fecha:      03/12/2026
Comentarios:
    Módulo que contiene la vista de creación de cuenta.
"""
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QWidget

from Main.Views.base_dialog import BaseDialog
from ModuloConsigfuracion.Views.Forms.cuenta_form import CuentaForm
from ModuloMaestro.Views.Forms.image_form import ImageForm


class CuentaDialog(BaseDialog):
    """ Diálogo de acuario. """

    def __init__(self, w_title: str):
        """ Constructor de clase. """

        super().__init__(w_title)

        # Configura el formulario
        self.frame = CuentaForm()
        self.frame.proyectro_group_box.setVisible(False)
        self.layout_form_data.addWidget(self.frame)
        self.set_tab_order()
        self.frame.edit_nombre.setFocus()

    def set_tab_order(self):
        """ Establece el orden de tabulación de los controles. """

        # Eliminar el focus de los widgets que no lo necesitan
        for widget in self.findChildren(QWidget):
            widget.setFocusPolicy(Qt.FocusPolicy.ClickFocus)

        # Establecemos las políticas de focus
        self.frame.edit_nombre.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.frame.edit_apellido_1.setFocusPolicy(
            Qt.FocusPolicy.StrongFocus)
        self.frame.edit_apellido_2.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.frame.edit_nick.setFocusPolicy(
            Qt.FocusPolicy.StrongFocus)
        self.frame.check_password.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.frame.edit_password.setFocusPolicy(
            Qt.FocusPolicy.StrongFocus)
        self.frame.edit_password_2.setFocusPolicy(
            Qt.FocusPolicy.StrongFocus)

        # Establecer el orden
        self.setTabOrder(self.frame.edit_nombre,
                         self.frame.edit_apellido_1)
        self.setTabOrder(self.frame.edit_apellido_1,
                         self.frame.edit_apellido_2)
        self.setTabOrder(self.frame.edit_apellido_2, self.frame.edit_nick)
        self.setTabOrder(self.frame.edit_nick,
                         self.frame.check_password)
        self.setTabOrder(self.frame.check_password,
                         self.frame.edit_password)
        self.setTabOrder(self.frame.edit_password,
                         self.frame.edit_password_2)


# Entrada a la aplicación
if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = CuentaDialog("...::OOO::....")

    # Cargar el archivo .qss
    with open("../../Resources/Styles/main_style.qss", "r",
              encoding="utf-8-sig") as f:
        estilo = f.read()
        app.setStyleSheet(estilo)

    ventana.show()
    sys.exit(app.exec())
