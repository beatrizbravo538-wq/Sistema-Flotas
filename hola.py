import sys
import numpy as np
import pyodbc
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QTabWidget, QLabel, QFormLayout, QGroupBox,
    QPushButton, QFileDialog
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
from matplotlib.figure import Figure
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas

# Importar la clase Vehiculo desde la carpeta BEAN
from BEAN.Vehiculo import Vehiculo  # Asegúrate de que la ruta sea correcta
from BEAN.Asignaciones import Asignaciones  # Asegúrate de que la ruta sea correcta


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ejemplo con Histogramas y Formulario")

        # Crear el widget central y establecer el layout principal
        widget_central = QWidget()
        self.setCentralWidget(widget_central)
        layout_principal = QVBoxLayout()
        widget_central.setLayout(layout_principal)

        # Crear el widget de pestañas
        tab_widget = QTabWidget()
        layout_principal.addWidget(tab_widget)

        # Crear la pestaña de "Informes" y su layout
        pestaña_informes = QWidget()
        layout_informes = QVBoxLayout()
        pestaña_informes.setLayout(layout_informes)

        # Crear el layout horizontal para organizar histogramas y formulario
        layout_horizontal = QHBoxLayout()

        # Crear el layout para los histogramas
        layout_histogramas = QVBoxLayout()
        self.crear_histogramas(layout_histogramas)

        # Crear el layout para el formulario
        layout_formulario = QVBoxLayout()
        self.crear_formulario(layout_formulario)

        # Crear el layout para la imagen y el botón
        layout_imagen_y_boton = QVBoxLayout()

        # Añadir la imagen del conductor
        self.label_foto_conductor = QLabel()
        pixmap = QPixmap("eli.jpg")  # Reemplaza por la ruta real de la imagen
        if not pixmap.isNull():  # Verifica si el pixmap se cargó correctamente
            pixmap = pixmap.scaled(200, 200, Qt.AspectRatioMode.KeepAspectRatio)
            self.label_foto_conductor.setPixmap(pixmap)
        else:
            self.label_foto_conductor.setText("No se pudo cargar la imagen")
        layout_imagen_y_boton.addWidget(self.label_foto_conductor)

        # Añadir el botón de generar informe
        boton_generar_informe = QPushButton("Generar Informe")
        boton_generar_informe.clicked.connect(self.generar_informe)
        layout_imagen_y_boton.addWidget(boton_generar_informe)

        # Añadir el layout de búsqueda y el layout horizontal al layout principal de la pestaña
        layout_buscar = QHBoxLayout()
        self.placa_buscar_line_edit = QLineEdit()
        self.placa_buscar_line_edit.setPlaceholderText("Ingrese la placa del vehículo")
        boton_buscar = QPushButton("Buscar")
        boton_buscar.clicked.connect(self.buscar_vehiculo_por_placa)
        layout_buscar.addWidget(self.placa_buscar_line_edit)
        layout_buscar.addWidget(boton_buscar)

        # Añadir el layout de búsqueda antes de los histogramas y formulario
        layout_informes.addLayout(layout_buscar)
        layout_horizontal.addLayout(layout_histogramas)
        layout_horizontal.addLayout(layout_formulario)
        layout_horizontal.addLayout(layout_imagen_y_boton)

        # Añadir el layout horizontal al layout principal de la pestaña
        layout_informes.addLayout(layout_horizontal)

        # Añadir la pestaña "Informes" al widget de pestañas
        tab_widget.addTab(pestaña_informes, "Informes")

    def crear_histogramas(self, layout):
        datos_km = np.array([100, 150, 120, 130, 170, 160, 180, 140, 110, 190, 200, 210])  # Ejemplo de km por mes
        datos_gasolina = np.array([50, 55, 53, 58, 60, 62, 65, 59, 57, 64, 66, 70])  # Ejemplo de gasolina por mes

        # Crear el primer histograma de "Rutas" (km/mes)
        self.histograma1 = self.crear_canvas_histograma(
            datos=datos_km, titulo="Rutas (km/mes)"
        )
        layout.addWidget(self.histograma1)

        # Crear el segundo histograma de "Gasolina" (consumo de gasolina/mes)
        self.histograma2 = self.crear_canvas_histograma(
            datos=datos_gasolina, titulo="Gasolina (consumo/mes)"
        )
        layout.addWidget(self.histograma2)

    def crear_canvas_histograma(self, datos, titulo):
        figura = Figure(figsize=(5, 3))
        canvas = FigureCanvas(figura)
        ax = figura.add_subplot(111)
        ax.hist(datos, bins=12, alpha=0.75)  # Usamos 12 bins, uno por cada mes
        ax.set_title(titulo)
        ax.set_xlabel('Meses')
        ax.set_ylabel('Cantidad')
        return canvas

    def crear_formulario(self, layout):
        # Sección de Conductor
        grupo_conductor = QGroupBox("Conductor:")
        layout_conductor = QFormLayout()
        self.nombre_line_edit = QLineEdit()
        self.apellido_line_edit = QLineEdit()
        self.edad_line_edit = QLineEdit()
        self.licencia_line_edit = QLineEdit()
        layout_conductor.addRow(QLabel("Nombre:"), self.nombre_line_edit)
        #layout_conductor.addRow(QLabel("Apellido:"), self.apellido_line_edit)
       # layout_conductor.addRow(QLabel("Edad:"), self.edad_line_edit)
        layout_conductor.addRow(QLabel("Licencia:"), self.licencia_line_edit)
        grupo_conductor.setLayout(layout_conductor)

        # Sección de Vehículo
        grupo_vehiculo = QGroupBox("Vehículo:")
        layout_vehiculo = QFormLayout()
        self.vehiculo_line_edit = QLineEdit()
        self.placa_line_edit = QLineEdit()
        layout_vehiculo.addRow(QLabel("Vehículo:"), self.vehiculo_line_edit)
        layout_vehiculo.addRow(QLabel("Placa:"), self.placa_line_edit)
        grupo_vehiculo.setLayout(layout_vehiculo)

        # Añadir campos adicionales para Rutas y Kilómetros Recorridos
        self.rutas_line_edit = QLineEdit()
        self.km_line_edit = QLineEdit()
        self.fecha_asignacion_line_edit = QLineEdit()
        self.tiempo_estimado_line_edit = QLineEdit()
        layout.addWidget(QLabel("Rutas:"))
        layout.addWidget(self.rutas_line_edit)
        layout.addWidget(QLabel("Kilómetros Recorridos:"))
        layout.addWidget(self.km_line_edit)
        layout.addWidget(QLabel("Fecha de Asignación:"))
        layout.addWidget(self.fecha_asignacion_line_edit)
        layout.addWidget(QLabel("Tiempo Estimado:"))
        layout.addWidget(self.tiempo_estimado_line_edit)

        # Agregar el grupo de conductor y vehículo al layout
        layout.addWidget(grupo_conductor)
        layout.addWidget(grupo_vehiculo)

    def buscar_vehiculo_por_placa(self):
        placa = self.placa_buscar_line_edit.text()
        vehiculo = Vehiculo.buscar_por_placa(placa)  # Fetch the Vehiculo object
        if vehiculo:
            asignacion = Asignaciones.obtener_por_id_vehiculo(vehiculo.id_vehiculo)  # Correctly pass the id_vehiculo
            if asignacion:
                # Update the form with vehicle data
                self.vehiculo_line_edit.setText(f"{asignacion['id_vehiculo']}")  # Access dict value
                self.placa_line_edit.setText(placa)
                
                # Update the vehicle image
                if 'foto' in asignacion and asignacion['foto']:
                    pixmap = QPixmap(asignacion['foto'])
                    if not pixmap.isNull():
                        pixmap = pixmap.scaled(200, 200, Qt.AspectRatioMode.KeepAspectRatio)
                        self.label_foto_conductor.setPixmap(pixmap)
                    else:
                        self.label_foto_conductor.setText("No se pudo cargar la imagen")
                else:
                    self.label_foto_conductor.setText("No hay foto disponible")
            else:
                self.vehiculo_line_edit.clear()
                self.placa_line_edit.clear()
                self.label_foto_conductor.setText("No se encontraron datos")
        else:
            self.vehiculo_line_edit.clear()
            self.placa_line_edit.clear()
            self.label_foto_conductor.setText("No se encontraron datos")




        



    def generar_informe(self):
        # Implementar la lógica para generar el informe PDF aquí
        pass

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())
