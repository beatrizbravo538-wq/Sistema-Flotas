import sys
import pyodbc
from PyQt6.QtWidgets import QApplication, QMainWindow, QTabWidget, QVBoxLayout, QWidget, QTableWidget
from tabs.conductores_tab import ConductoresTab
from tabs.vehiculos_tab import VehiculosTab
from tabs.rutas_tab import RutasTab
from tabs.informes_tab import InformesTab
from PyQt6.QtWidgets import QMessageBox
from BEAN.Vehiculo import Vehiculo

class GestionFlotasApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestión de Flotas de Transporte")
        self.setGeometry(100, 100, 1000, 800)

        # Connect to the SQL database using pyodbc
        self.conexion = pyodbc.connect(
            'DRIVER={SQL Server};'
            'SERVER=localhost;'
            'DATABASE=Autos;'
            'UID=sa;'
            'PWD=123456789;'
        )
        self.cursor = self.conexion.cursor()

        # Create central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Create QTableWidget
        self.table_widget = QTableWidget()
        self.table_widget.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        
        layout.addWidget(self.table_widget)

        # Create tabs
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)

        # Create tab instances
        self.conductores_tab = ConductoresTab(self.cursor, self.table_widget)  # Pass cursor and table_widget
        self.vehiculos_tab = VehiculosTab(self.cursor, self.table_widget)      # Pass cursor and table_widget
        self.rutas_tab = RutasTab()
        self.informes_tab = InformesTab(self.cursor)

        # Add tabs
        self.tabs.addTab(self.conductores_tab, "Conductores")
        self.tabs.addTab(self.vehiculos_tab, "Vehículos")
        self.tabs.addTab(self.rutas_tab, "Rutas")
        self.tabs.addTab(self.informes_tab, "Informes")

        # Connect tab change event to update data
        self.tabs.currentChanged.connect(self.cambiar_pestana)

        # Show initial data (conductores by default)
        self.mostrar_datos_conductores()

    def cambiar_pestana(self, index):
        if index == 0:
            self.mostrar_datos_conductores()
        elif index == 1:
            self.mostrar_datos_vehiculos()

    def mostrar_datos_conductores(self):
        self.conductores_tab.mostrar_datos()

    def mostrar_datos_vehiculos(self):
        self.vehiculos_tab.mostrar_datos()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = GestionFlotasApp()
    ventana.show()
    sys.exit(app.exec())
