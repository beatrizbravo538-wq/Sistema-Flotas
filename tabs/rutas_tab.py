import sys
import os
from PyQt6.QtWebEngineCore import QWebEngineSettings
from PyQt6.QtWidgets import QApplication, QGridLayout, QVBoxLayout, QHBoxLayout, QWidget, QLabel, QLineEdit, QSizePolicy, QMessageBox
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtCore import QUrl, Qt
from PyQt6.QtWebChannel import QWebChannel
from utils.web_response import PythonObject
from PyQt6.QtWidgets import QPushButton
from BEAN.Vehiculo import Vehiculo
from BEAN.Conductores import Conductores
from BEAN.Rutas import Rutas
from BEAN.Asignaciones import Asignaciones
import re
from datetime import datetime

class RutasTab(QWidget):
    def __init__(self):
        super().__init__()
        self.placa = None
        self.dni = None

        self.setGeometry(100, 100, 800, 600)

        # Create QWebEngineView and load the map HTML
        self.web_view = QWebEngineView()
        self.web_view.settings().setAttribute(QWebEngineSettings.WebAttribute.LocalContentCanAccessRemoteUrls, True)

        path_to_html = os.path.abspath('utils/map.html')
        print(path_to_html)
        self.web_view.setUrl(QUrl.fromLocalFile(path_to_html))
        self.web_view.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        # Create QLabel and QLineEdit widgets for "Start" section
        self.start_road_label = QLabel("Road:")
        self.start_road_edit = QLineEdit()
        self.start_road_edit.setReadOnly(True)
        
        self.start_suburb_label = QLabel("Suburb:")
        self.start_suburb_edit = QLineEdit()
        self.start_suburb_edit.setReadOnly(True)
        
        self.start_city_label = QLabel("City:")
        self.start_city_edit = QLineEdit()
        self.start_city_edit.setReadOnly(True)
        
        self.start_state_label = QLabel("State:")
        self.start_state_edit = QLineEdit()
        self.start_state_edit.setReadOnly(True)
        
        self.start_postcode_label = QLabel("Postcode:")
        self.start_postcode_edit = QLineEdit()
        self.start_postcode_edit.setReadOnly(True)
        
        self.start_country_label = QLabel("Country:")
        self.start_country_edit = QLineEdit()
        self.start_country_edit.setReadOnly(True)
        
        # Create QLabel and QLineEdit widgets for "Destination" section
        self.dest_road_label = QLabel("Road:")
        self.dest_road_edit = QLineEdit()
        self.dest_road_edit.setReadOnly(True)
        
        self.dest_suburb_label = QLabel("Suburb:")
        self.dest_suburb_edit = QLineEdit()
        self.dest_suburb_edit.setReadOnly(True)
        
        self.dest_city_label = QLabel("City:")
        self.dest_city_edit = QLineEdit()
        self.dest_city_edit.setReadOnly(True)
        
        self.dest_state_label = QLabel("State:")
        self.dest_state_edit = QLineEdit()
        self.dest_state_edit.setReadOnly(True)
        
        self.dest_postcode_label = QLabel("Postcode:")
        self.dest_postcode_edit = QLineEdit()
        self.dest_postcode_edit.setReadOnly(True)
        
        self.dest_country_label = QLabel("Country:")
        self.dest_country_edit = QLineEdit()
        self.dest_country_edit.setReadOnly(True)
        
        # Title and layout for the "Start" section
        start_title = QLabel("Start")
        start_section_layout = QVBoxLayout()
        start_section_layout.addWidget(start_title)
        start_section_layout.addWidget(self.start_road_label)
        start_section_layout.addWidget(self.start_road_edit)
        start_section_layout.addWidget(self.start_suburb_label)
        start_section_layout.addWidget(self.start_suburb_edit)
        start_section_layout.addWidget(self.start_city_label)
        start_section_layout.addWidget(self.start_city_edit)
        start_section_layout.addWidget(self.start_state_label)
        start_section_layout.addWidget(self.start_state_edit)
        start_section_layout.addWidget(self.start_postcode_label)
        start_section_layout.addWidget(self.start_postcode_edit)
        start_section_layout.addWidget(self.start_country_label)
        start_section_layout.addWidget(self.start_country_edit)

        # Title and layout for the "Destination" section
        dest_title = QLabel("Destination")
        dest_section_layout = QVBoxLayout()
        dest_section_layout.addWidget(dest_title)
        dest_section_layout.addWidget(self.dest_road_label)
        dest_section_layout.addWidget(self.dest_road_edit)
        dest_section_layout.addWidget(self.dest_suburb_label)
        dest_section_layout.addWidget(self.dest_suburb_edit)
        dest_section_layout.addWidget(self.dest_city_label)
        dest_section_layout.addWidget(self.dest_city_edit)
        dest_section_layout.addWidget(self.dest_state_label)
        dest_section_layout.addWidget(self.dest_state_edit)
        dest_section_layout.addWidget(self.dest_postcode_label)
        dest_section_layout.addWidget(self.dest_postcode_edit)
        dest_section_layout.addWidget(self.dest_country_label)
        dest_section_layout.addWidget(self.dest_country_edit)

        # Combine the start and destination layouts in a horizontal layout
        start_dest_layout = QHBoxLayout()
        start_dest_layout.addLayout(start_section_layout)
        start_dest_layout.addLayout(dest_section_layout)
        
        # Route details layout
        route_details_layout = QVBoxLayout()
        route_details_title = QLabel("Route details")
        route_details_layout.addWidget(route_details_title)
        
        # Layout for route details with km and estimated time on the same line
        route_details_line_layout = QHBoxLayout()
        self.route_id_label = QLabel("Route ID:")
        self.route_id_value = QLabel()  # Changed to QLabel
        self.route_km_label = QLabel("Route Km:")
        self.route_km_value = QLabel()  # Changed to QLabel
        self.estimated_time_label = QLabel("Estimated Time:")
        self.estimated_time_value = QLabel()  # Changed to QLabel
        self.estimated_date_label = QLabel("Date:")
        self.estimated_date_value = QLabel()  # Changed to QLabel
        
        route_details_line_layout.addWidget(self.route_id_label)
        route_details_line_layout.addWidget(self.route_id_value)
        route_details_line_layout.addWidget(self.route_km_label)
        route_details_line_layout.addWidget(self.route_km_value)
        route_details_line_layout.addWidget(self.estimated_time_label)
        route_details_line_layout.addWidget(self.estimated_time_value)
        route_details_line_layout.addWidget(self.estimated_date_label)
        route_details_line_layout.addWidget(self.estimated_date_value)
        
        route_details_layout.addLayout(route_details_line_layout)

        # Spacer layout for separation
        spacer_layout = QVBoxLayout()
        spacer = QLabel()  # Empty label to create space
        spacer.setFixedHeight(20)  # Set the height of the spacer
        spacer_layout.addWidget(spacer)

        # ------------------------------------------------------------------
        # Create division layout for Vehículo / Conductor
        division_layout = QHBoxLayout()

        # Create a QWidget to hold the 'Vehículo' section with a border
        vehiculo_widget = QWidget()

        # Create the layout for the 'Vehículo' section inside the bordered widget
        vehiculo_layout = QVBoxLayout(vehiculo_widget)

        # Add the title label for the 'Vehículo' section
        vehiculo_title_label = QLabel("Seleccionar Vehículo")
        vehiculo_layout.addWidget(vehiculo_title_label)

        # Create search input for 'placa'
        self.placa_search_input = QLineEdit()
        self.placa_search_input.setPlaceholderText("Enter vehicle placa")
        self.find_button = QPushButton("Find")

        # Connect the button to the find_vehicle method
        self.find_button.clicked.connect(self.find_vehicle)

        # Add the search field and button to the layout
        vehiculo_layout.addWidget(self.placa_search_input)
        vehiculo_layout.addWidget(self.find_button)

        # Create QHBoxLayout for each label-value pair to place them side by side
        marca_layout = QHBoxLayout()
        self.marca_label = QLabel("Marca:")
        self.marca_value = QLabel()
        marca_layout.addWidget(self.marca_label)
        marca_layout.addWidget(self.marca_value)

        modelo_layout = QHBoxLayout()
        self.modelo_label = QLabel("Modelo:")
        self.modelo_value = QLabel()
        modelo_layout.addWidget(self.modelo_label)
        modelo_layout.addWidget(self.modelo_value)

        año_layout = QHBoxLayout()
        self.año_label = QLabel("Año:")
        self.año_value = QLabel()
        año_layout.addWidget(self.año_label)
        año_layout.addWidget(self.año_value)

        tipo_layout = QHBoxLayout()
        self.tipo_label = QLabel("Tipo:")
        self.tipo_value = QLabel()
        tipo_layout.addWidget(self.tipo_label)
        tipo_layout.addWidget(self.tipo_value)

        # Add each HBoxLayout (label-value pair) to the main 'Vehículo' layout
        vehiculo_layout.addLayout(marca_layout)
        vehiculo_layout.addLayout(modelo_layout)
        vehiculo_layout.addLayout(año_layout)
        vehiculo_layout.addLayout(tipo_layout)

        # Create a QWidget to hold the 'Conductor' section with a border
        conductor_widget = QWidget()

        # Create the layout for the 'Conductor' section inside the bordered widget
        conductor_layout = QVBoxLayout(conductor_widget)

        # Add the title label for the 'Conductor' section
        conductor_title_label = QLabel("Seleccionar Conductor")
        conductor_layout.addWidget(conductor_title_label)

        # Create search input for 'DNI'
        self.dni_search_input = QLineEdit()
        self.dni_search_input.setPlaceholderText("Enter conductor DNI")
        self.find_conductor_button = QPushButton("Find")

        # Connect the button to the find_conductor method
        self.find_conductor_button.clicked.connect(self.find_conductor)

        # Add the search field and button to the layout
        conductor_layout.addWidget(self.dni_search_input)
        conductor_layout.addWidget(self.find_conductor_button)

        # Create QHBoxLayout for each label-value pair to place them side by side
        nombre_layout = QHBoxLayout()
        self.nombre_label = QLabel("Nombre:")
        self.nombre_value = QLabel()
        nombre_layout.addWidget(self.nombre_label)
        nombre_layout.addWidget(self.nombre_value)

        dni_layout = QHBoxLayout()
        self.dni_label = QLabel("DNI:")
        self.dni_value = QLabel()
        dni_layout.addWidget(self.dni_label)
        dni_layout.addWidget(self.dni_value)

        tipo_licencia_layout = QHBoxLayout()
        self.tipo_licencia_label = QLabel("Tipo Licencia:")
        self.tipo_licencia_value = QLabel()
        tipo_licencia_layout.addWidget(self.tipo_licencia_label)
        tipo_licencia_layout.addWidget(self.tipo_licencia_value)

        telefono_layout = QHBoxLayout()
        self.telefono_label = QLabel("Teléfono:")
        self.telefono_value = QLabel()
        telefono_layout.addWidget(self.telefono_label)
        telefono_layout.addWidget(self.telefono_value)

        # Add each HBoxLayout (label-value pair) to the main 'Conductor' layout
        conductor_layout.addLayout(nombre_layout)
        conductor_layout.addLayout(dni_layout)
        conductor_layout.addLayout(tipo_licencia_layout)
        conductor_layout.addLayout(telefono_layout)

        # Add labels to the division layout (Vehículo on the left, Conductor on the right)
        division_layout.addWidget(vehiculo_widget)
        division_layout.addWidget(conductor_widget)
        
        # Create Register Route Button
        self.register_route_button = QPushButton("Registrar ruta")
        self.register_route_button.setFixedSize(150, 40)  # Adjust width and height as needed
        
        # Create a layout to center the button
        button_layout = QVBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(self.register_route_button)
        button_layout.addStretch()

        # Connect the button click to the save function
        self.register_route_button.clicked.connect(self.save_route)
        
        # Create the grid layout
        grid_layout = QGridLayout()
        grid_layout.addWidget(self.web_view, 0, 0, 1, 1)
        grid_layout.addLayout(start_dest_layout, 0, 1, 1, 1)
        grid_layout.addLayout(route_details_layout, 1, 0, 1, 2)
        grid_layout.addLayout(spacer_layout, 2, 0, 1, 2)  
        grid_layout.addLayout(division_layout, 3, 0, 1, 2)
        grid_layout.addLayout(button_layout, 4, 0, 1, 2, Qt.AlignmentFlag.AlignCenter)

        self.setLayout(grid_layout)

        # Create a QWebChannel and expose it to the JavaScript context
        self.channel = QWebChannel(self.web_view.page())
        self.web_view.page().setWebChannel(self.channel)

        # Create a Python object to be accessed by JavaScript
        self.python_obj = PythonObject(self)
        self.channel.registerObject("pyqt", self.python_obj)

    def update_labels(self, lat, lng, pointType):
        """Update labels with coordinates if street names are not yet available."""
        # No need to update coordinates as per request
        pass

    def updateLabelsWithAddress(self, road, suburb, city, state, postcode, country, pointType):
        """Update labels with address components."""
        if pointType == 'start':
            self.start_road_edit.setText(road)
            self.start_suburb_edit.setText(suburb)
            self.start_city_edit.setText(city)
            self.start_state_edit.setText(state)
            self.start_postcode_edit.setText(postcode)
            self.start_country_edit.setText(country)
        elif pointType == 'end':
            self.dest_road_edit.setText(road)
            self.dest_suburb_edit.setText(suburb)
            self.dest_city_edit.setText(city)
            self.dest_state_edit.setText(state)
            self.dest_postcode_edit.setText(postcode)
            self.dest_country_edit.setText(country)

    def updateRouteDetails(self, km, time):
        """Update route details."""
        self.route_km_value.setText(km)
        self.estimated_time_value.setText(time)

    def find_vehicle(self):
        self.placa = self.placa_search_input.text()
        if not self.placa:
            print("Please enter a placa")
            return

        # Fetch vehicle from the database using the Vehiculo class
        connection = Vehiculo.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute("SELECT * FROM Vehiculos WHERE placa = ?", (self.placa,))
                result = cursor.fetchone()
                
                if result:
                    # Assuming result contains (placa, marca, modelo, año, tipo, estado, fecha_registro)
                    self.marca_value.setText(result[2])  # Marca
                    self.modelo_value.setText(result[3])  # Modelo
                    self.año_value.setText(str(result[4]))  # Año
                    self.tipo_value.setText(result[5])  # Tipo
                else:
                    print("Vehicle not found.")
                    self.clear_vehicle_info()
            except Exception as ex:
                print("Error searching vehicle:", ex)
            finally:
                connection.close()

    def clear_vehicle_info(self):
        """Clear the vehicle information fields."""
        self.marca_value.setText("")
        self.modelo_value.setText("")
        self.año_value.setText("")
        self.tipo_value.setText("")

    def find_conductor(self):
        self.dni = self.dni_search_input.text()
        if not self.dni:
            print("Please enter a DNI")
            return

        # Fetch conductor from the database using the Conductores class
        connection = Conductores.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute("SELECT * FROM Conductores WHERE dni = ?", (self.dni,))
                result = cursor.fetchone()

                if result:
                    # Assuming result contains (id_conductor, nombre, dni, licencia, tipo_licencia, telefono, direccion, fecha_registro)
                    self.nombre_value.setText(result[1])  # Nombre
                    self.dni_value.setText(result[2])  # DNI
                    self.tipo_licencia_value.setText(result[4])  # Tipo Licencia
                    self.telefono_value.setText(result[5])  # Teléfono
                else:
                    print("Conductor not found.")
                    self.clear_conductor_info()
            except Exception as ex:
                print("Error searching conductor:", ex)
            finally:
                connection.close()

    def clear_conductor_info(self):
        """Clear the conductor information fields."""
        self.nombre_value.setText("")
        self.dni_value.setText("")
        self.tipo_licencia_value.setText("")
        self.telefono_value.setText("")

    def save_route(self):
        # Gather the data from the fields
        avenida_inicio = self.start_road_edit.text() or None
        distrito_inicio = self.start_suburb_edit.text() or None
        ciudad_inicio = self.start_city_edit.text() or None
        region_inicio = self.start_state_edit.text() or None
        zip_inicio_text = self.start_postcode_edit.text() or None
        pais_inicio = self.start_country_edit.text() or None
        avenida_destino = self.dest_road_edit.text() or None
        distrito_destino = self.dest_suburb_edit.text() or None
        ciudad_destino = self.dest_city_edit.text() or None
        region_destino = self.dest_state_edit.text() or None
        zip_destino_text = self.dest_postcode_edit.text() or None
        pais_destino = self.dest_country_edit.text() or None

        try:
            zip_inicio = int(zip_inicio_text) if zip_inicio_text else None
            zip_destino = int(zip_destino_text) if zip_destino_text else None
        except ValueError:
            print("Invalid Zip code format")
            return

        # Validate that all required fields are filled except for road and optional zip codes
        if (not avenida_inicio or not distrito_inicio or not ciudad_inicio or not region_inicio or not pais_inicio or
            not avenida_destino or not distrito_destino or not ciudad_destino or not region_destino or not pais_destino):
            print("Please ensure all required fields are filled in, except for the road.")
            return
        
        # Create a Rutas instance
        ruta = Rutas(
            id_ruta=None,
            avenida_inicio=avenida_inicio,
            distrito_inicio=distrito_inicio,
            ciudad_inicio=ciudad_inicio,
            region_inicio=region_inicio,
            zip_inicio=zip_inicio,
            pais_inicio=pais_inicio,
            avenida_destino=avenida_destino,
            distrito_destino=distrito_destino,
            ciudad_destino=ciudad_destino,
            region_destino=region_destino,
            zip_destino=zip_destino,
            pais_destino=pais_destino
        )

        # Save to the database and get the inserted route's ID
        id_ruta = ruta.insertar()
        self.update_route_id_display()
        print(self.last_id_ruta)

        if self.last_id_ruta:
            # Fetch the last inserted ID to update the QLabel in the UI
            self.route_id_value.setText(str(int(self.last_id_ruta)))

            # Now call save_asignacion with the id_ruta
            self.save_asignacion(int(self.last_id_ruta))


    def update_route_id_display(self):
        # Fetch the last inserted ID
        connection = Rutas.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('SELECT IDENT_CURRENT(\'Rutas\') AS LastID')
                self.last_id_ruta = cursor.fetchone()[0]
                self.route_id_value.setText(str(int(self.last_id_ruta)))
            except Exception as ex:
                print("Error fetching last route ID:", ex)
            finally:
                connection.close()

    def save_asignacion(self, id_ruta):
        if not self.placa or not self.dni:
            print("Please ensure both a vehicle and a conductor are entered")
            return

        # Gather required data
        id_vehiculo = Vehiculo.get_vehiculo_id_by_placa(self.placa)
        id_conductor = Conductores.get_conductor_id_by_dni(self.dni) 

        # Get distance and estimated time values from the UI
        distance_text = self.route_km_value.text() if self.route_km_value.text() else None
        time_text = self.estimated_time_value.text() if self.estimated_time_value.text() else None

        distancia = float(re.sub(r"[^\d.]", "", distance_text)) if distance_text else None
        tiempo_estimado = float(re.sub(r"[^\d.]", "", time_text)) if time_text else None
        fecha_asignacion = self.get_current_date()  # Assume you have a method for the current date

        if not id_vehiculo or not id_conductor:
            print("Please ensure both a vehicle and a conductor are selected")
            return

        # Create Asignaciones instance
        asignacion = Asignaciones(
            id_asignacion=None,  # Auto-generated by database
            id_vehiculo=id_vehiculo,
            id_conductor=id_conductor,
            id_ruta=id_ruta,
            fecha_asignacion=fecha_asignacion,
            tiempo_estimado=tiempo_estimado,
            distancia=distancia
        )

        # Insert into Asignaciones table
        asignacion.insertar()
        QMessageBox.information(self, "Asignación", "Asignación guardada correctamente.")

    @staticmethod
    def get_current_date():
        # Get the current date
        today = datetime.now()
        # Format the date as YYYY-MM-DD
        formatted_date = today.strftime("%Y-%m-%d")
        return formatted_date





