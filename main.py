"""
Punto de Entrada Principal
"""

import sys
from PyQt6.QtWidgets import QApplication, QMessageBox
from config.database import Database
from views.login_view import LoginView
from views.main_window import MainWindow


class Application:
    """Clase principal de la aplicación"""

    def __init__(self):
        self.app = QApplication(sys.argv)
        self.app.setApplicationName("Copacabana - Sistema de Gestión de Pasajes")
        self.login_window = None
        self.main_window = None

    def iniciar(self):
        """Inicia la aplicación"""
        try:
            # Inicializar conexión a la base de datos
            Database.inicializar_pool(minconn=2, maxconn=10)
            print("Conexión a la base de datos establecida")

            # Mostrar ventana de login
            self.mostrar_login()

            # Ejecutar aplicación
            sys.exit(self.app.exec())

        except Exception as e:
            QMessageBox.critical(
                None,
                "Error Fatal",
                f"No se pudo iniciar la aplicación:\n{str(e)}\n\n"
                "Verifique que PostgreSQL esté ejecutándose y que la "
                "base de datos 'copacabana' exista."
            )
            sys.exit(1)

        finally:
            # Cerrar pool de conexiones al salir
            Database.cerrar_pool()
            print("Aplicación finalizada")

    def mostrar_login(self):
        """Muestra la ventana de login"""
        self.login_window = LoginView()
        self.login_window.login_exitoso.connect(self.on_login_exitoso)
        self.login_window.show()

    def on_login_exitoso(self, usuario):
        """
        Maneja el evento de login exitoso

        Args:
            usuario: Usuario autenticado
        """
        print(f"Login exitoso: {usuario.nombre} ({usuario.rol})")

        # Cerrar ventana de login
        if self.login_window:
            self.login_window.close()

        # Mostrar ventana principal
        self.main_window = MainWindow(usuario)
        self.main_window.show()

        # Si se cierra la ventana principal, volver a mostrar login
        self.main_window.destroyed.connect(self.on_main_window_cerrada)

    def on_main_window_cerrada(self):
        """Maneja el cierre de la ventana principal"""
        print("Ventana principal cerrada")
        # Volver a mostrar login
        self.mostrar_login()


def main():
    """Función principal"""
    aplicacion = Application()
    aplicacion.iniciar()


if __name__ == "__main__":
    main()
