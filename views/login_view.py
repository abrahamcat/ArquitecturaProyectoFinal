"""
Vista de Login
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QMessageBox, QFrame
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from controllers.usuario_controller import UsuarioController


class LoginView(QWidget):
    """Vista de autenticación de usuarios"""

    # Señal emitida cuando el login es exitoso
    login_exitoso = pyqtSignal(object)

    def __init__(self):
        super().__init__()
        self.inicializar_ui()

    def inicializar_ui(self):
        """Configura la interfaz de usuario"""
        self.setWindowTitle("Copacabana - Inicio de Sesión")
        self.setFixedSize(400, 300)
        self.centrar_ventana()

        # Layout principal
        layout_principal = QVBoxLayout()
        layout_principal.setSpacing(20)
        layout_principal.setContentsMargins(40, 40, 40, 40)

        # Título
        self._crear_titulo(layout_principal)

        # Formulario
        self._crear_formulario(layout_principal)

        # Botón de login
        self._crear_boton_login(layout_principal)

        self.setLayout(layout_principal)

    def _crear_titulo(self, layout):
        """Crea el título de la ventana"""
        titulo = QLabel("Sistema de Gestión de Pasajes")
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        titulo.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        layout.addWidget(titulo)

        subtitulo = QLabel("Empresa Copacabana")
        subtitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitulo.setFont(QFont("Arial", 10))
        subtitulo.setStyleSheet("color: #666;")
        layout.addWidget(subtitulo)

    def _crear_formulario(self, layout):
        """Crea el formulario de login"""
        # Campo de correo
        label_correo = QLabel("Correo electrónico:")
        label_correo.setFont(QFont("Arial", 10))
        layout.addWidget(label_correo)

        self.input_correo = QLineEdit()
        self.input_correo.setPlaceholderText("usuario@copacabana.bo")
        self.input_correo.setFont(QFont("Arial", 10))
        self.input_correo.setMinimumHeight(35)
        self.input_correo.returnPressed.connect(self._realizar_login)
        layout.addWidget(self.input_correo)

        # Campo de contraseña
        label_contraseña = QLabel("Contraseña:")
        label_contraseña.setFont(QFont("Arial", 10))
        layout.addWidget(label_contraseña)

        self.input_contraseña = QLineEdit()
        self.input_contraseña.setPlaceholderText("Ingrese su contraseña")
        self.input_contraseña.setFont(QFont("Arial", 10))
        self.input_contraseña.setEchoMode(QLineEdit.EchoMode.Password)
        self.input_contraseña.setMinimumHeight(35)
        self.input_contraseña.returnPressed.connect(self._realizar_login)
        layout.addWidget(self.input_contraseña)

    def _crear_boton_login(self, layout):
        """Crea el botón de login"""
        self.btn_login = QPushButton("Iniciar Sesión")
        self.btn_login.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        self.btn_login.setMinimumHeight(40)
        self.btn_login.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_login.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QPushButton:pressed {
                background-color: #0D47A1;
            }
        """)
        self.btn_login.clicked.connect(self._realizar_login)
        layout.addWidget(self.btn_login)

    def _realizar_login(self):
        """Procesa el intento de login"""
        correo = self.input_correo.text().strip()
        contraseña = self.input_contraseña.text()

        # Deshabilitar botón mientras se procesa
        self.btn_login.setEnabled(False)
        self.btn_login.setText("Verificando...")

        # Intentar login
        exito, mensaje, usuario = UsuarioController.login(correo, contraseña)

        # Rehabilitar botón
        self.btn_login.setEnabled(True)
        self.btn_login.setText("Iniciar Sesión")

        if exito:
            # Login exitoso
            self.login_exitoso.emit(usuario)
            self.close()
        else:
            # Mostrar error
            self._mostrar_error(mensaje)
            self.input_contraseña.clear()
            self.input_contraseña.setFocus()

    def _mostrar_error(self, mensaje):
        """Muestra un mensaje de error"""
        QMessageBox.critical(
            self,
            "Error de autenticación",
            mensaje,
            QMessageBox.StandardButton.Ok
        )

    def centrar_ventana(self):
        """Centra la ventana en la pantalla"""
        from PyQt6.QtGui import QScreen
        screen = QScreen.availableGeometry(self.screen())
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)
