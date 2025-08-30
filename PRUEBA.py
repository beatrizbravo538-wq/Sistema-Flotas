import sys
import pyodbc
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QTabWidget, QWidget, QVBoxLayout, QPushButton, QFileDialog, QLabel, QLineEdit, QHBoxLayout, QMessageBox,
    QTableWidget, QTableWidgetItem, QDateEdit
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt, QDate


from models.Conductores import Conductores
from models.Vehiculo import Vehiculo


class GestionFlotasApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestión de Flotas de Transporte")
        self.setGeometry(100, 100, 1000, 800)  # Aumenté la altura para la tabla

        # Conectar a la base de datos SQL usando pyodbc
        self.conexion = pyodbc.connect(
            'DRIVER={SQL Server};'
            'SERVER=localhost;'  # Cambia esto a la dirección de tu servidor
            'DATABASE=Autos;'  # Cambia esto al nombre de tu base de datos
            'UID=sa;'  # Cambia esto a tu nombre de usuario
            'PWD=123456789;' # Cambia esto a tu contraseña
        )
        self.cursor = self.conexion.cursor()

        # Crear el widget central y el diseño
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Crear las pestañas
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)

        self.tabs.addTab(self.tab_conductores(), "Conductores")
        self.tabs.addTab(self.tab_vehiculos(), "Vehículos")

        # Crear y añadir el QTableWidget para mostrar datos
        self.table_widget = QTableWidget()
        self.table_widget.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table_widget.cellClicked.connect(self.on_table_cell_clicked)
        layout.addWidget(self.table_widget)

        # Conectar el cambio de pestaña para actualizar los datos
        self.tabs.currentChanged.connect(self.cambiar_pestana)

        # Mostrar datos iniciales (conductores por defecto)
        self.mostrar_datos_conductores()

    def cambiar_pestana(self, index):
        if index == 0:  # Suponiendo que la pestaña de conductores es la primera
            self.mostrar_datos_conductores()
        elif index == 1:  # Suponiendo que la pestaña de vehículos es la segunda
            self.mostrar_datos_vehiculos()
        

    ### Pestaña Conductores ###
    def tab_conductores(self):
        tab = QWidget()

        # Main layout that splits left and right sections
        main_layout = QHBoxLayout(tab)

        # Left section: Container for input fields, labels, and CRUD buttons
        left_section = QVBoxLayout()

        # Create QLineEdit instances
        self.entrada_nombre_conductor = QLineEdit()
        self.entrada_dni_conductor = QLineEdit()
        self.entrada_licencia_conductor = QLineEdit()
        self.entrada_tipo_licencia_conductor = QLineEdit()
        self.entrada_telefono_conductor = QLineEdit()
        self.entrada_direccion_conductor = QLineEdit()

        # Crear QDateEdit para la fecha de registro
        self.entrada_fecha_registro_conductor = QDateEdit()
        self.entrada_fecha_registro_conductor.setDate(QDate.currentDate())  # Establece la fecha actual
        self.entrada_fecha_registro_conductor.setCalendarPopup(False)  # Deshabilita el popup del calendario
        self.entrada_fecha_registro_conductor.setReadOnly(True)  # Deshabilita la edición manual
        
        # Opcional: Ocultar las flechas de navegación
        self.entrada_fecha_registro_conductor.setDisplayFormat("dd-MM-yyyy")  # Cambia el formato de visualización según lo que desees

        # Función para crear diseño de etiqueta y campo de entrada
        def create_field_layout(label_text, input_widget):
            layout = QHBoxLayout()
            label = QLabel(label_text)
            label.setFixedWidth(200)  # Ajusta según sea necesario
            input_widget.setFixedWidth(300)  # Ajusta según sea necesario
            layout.addWidget(label)
            layout.addWidget(input_widget)
            return layout

        # Crear y añadir cada diseño de campo
        left_section.addLayout(create_field_layout("Nombre:", self.entrada_nombre_conductor))
        left_section.addLayout(create_field_layout("DNI:", self.entrada_dni_conductor))
        left_section.addLayout(create_field_layout("Licencia:", self.entrada_licencia_conductor))
        left_section.addLayout(create_field_layout("Tipo de Licencia:", self.entrada_tipo_licencia_conductor))
        left_section.addLayout(create_field_layout("Teléfono:", self.entrada_telefono_conductor))
        left_section.addLayout(create_field_layout("Dirección:", self.entrada_direccion_conductor))
        left_section.addLayout(create_field_layout("Fecha de Registro:", self.entrada_fecha_registro_conductor))

        # Crear botones CRUD
        def create_crud_button(text, slot):
            button = QPushButton(text)
            button.setFixedSize(80, 30)
            button.clicked.connect(slot)
            return button

        boton_insertar = create_crud_button("Insertar", self.insertar_conductor)
        boton_limpiar = create_crud_button("Limpiar", self.limpiar_conductor)
        boton_actualizar = create_crud_button("Actualizar", self.actualizar_conductor)
        boton_eliminar = create_crud_button("Eliminar", self.eliminar_conductor)

        # Crear un diseño horizontal para los botones CRUD
        button_layout = QHBoxLayout()
        button_layout.addWidget(boton_insertar)
        button_layout.addWidget(boton_limpiar)
        button_layout.addWidget(boton_actualizar)
        button_layout.addWidget(boton_eliminar)

        # Añadir botones CRUD a la sección izquierda
        left_section.addLayout(button_layout)

        # Right section: Container for photo and button
        right_section = QVBoxLayout()
        self.label_foto_conductor = QLabel()
        self.label_foto_conductor.setFixedSize(250, 250)
        self.label_foto_conductor.setStyleSheet("border: 1px solid black;")
        
        boton_subir_foto = QPushButton("Subir Foto")
        boton_subir_foto.setFixedSize(80, 30)
        boton_subir_foto.clicked.connect(self.subir_foto_conductor)

        # Añadir foto y botón a la sección derecha
        right_section.addWidget(self.label_foto_conductor, alignment=Qt.AlignmentFlag.AlignJustify)
        right_section.addWidget(boton_subir_foto, alignment=Qt.AlignmentFlag.AlignJustify)

        # Añadir sección izquierda y sección derecha al diseño principal
        main_layout.addLayout(left_section)
        main_layout.addLayout(right_section)

        tab.setLayout(main_layout)
        
        return tab

    ### Función para mostrar datos de conductores ###
    def mostrar_datos_conductores(self):
        # Consultar la base de datos para obtener los datos de los conductores
        query = "SELECT * FROM conductores"  # Asegúrate de que 'conductores' es el nombre de tu tabla
        self.cursor.execute(query)
        datos_conductores = self.cursor.fetchall()

        # Configurar el QTableWidget
        self.table_widget.setRowCount(len(datos_conductores))
        self.table_widget.setColumnCount(len(self.cursor.description))  # Número de columnas basado en la consulta

        # Configurar los encabezados de columna
        headers = [column[0] for column in self.cursor.description]
        self.table_widget.setHorizontalHeaderLabels(headers)

        # Llenar el QTableWidget con los datos
        for row_idx, row_data in enumerate(datos_conductores):
            for col_idx, cell_data in enumerate(row_data):
                item = QTableWidgetItem(str(cell_data))
                # Hacer que el QTableWidgetItem no sea editable
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                self.table_widget.setItem(row_idx, col_idx, item)

        # Ajustar el tamaño de las columnas
        self.table_widget.resizeColumnsToContents()

    ### Subir Foto ###
    def subir_foto_conductor(self):
        # Abre un diálogo para seleccionar una imagen
        file_dialog = QFileDialog()
        file_path, _ = file_dialog.getOpenFileName(self, "Seleccionar Imagen", "", "Images (*.png *.jpg *.jpeg)")

        if file_path:
            # Mostrar la imagen seleccionada en el QLabel
            pixmap = QPixmap(file_path)
            pixmap = pixmap.scaled(self.label_foto_conductor.size(), Qt.AspectRatioMode.KeepAspectRatio)
            self.label_foto_conductor.setPixmap(pixmap)

    ### Funciones CRUD ###
    def insertar_conductor(self):
        nombre = self.entrada_nombre_conductor.text()
        dni = self.entrada_dni_conductor.text()
        licencia = self.entrada_licencia_conductor.text()
        tipo_licencia = self.entrada_tipo_licencia_conductor.text()
        telefono = self.entrada_telefono_conductor.text()
        direccion = self.entrada_direccion_conductor.text()
        fecha_registro = self.entrada_fecha_registro_conductor.date().toPyDate()

        # Convertir la fecha a una cadena en formato 'YYYY-MM-DD'
        fecha_registro_str = fecha_registro.strftime('%Y-%m-%d')

        # Generar un ID automáticamente
        id_conductor = Conductores.generar_id_conductor()

        # Crear una instancia de Conductores con todos los datos
        nuevo_conductor = Conductores(
            id_conductor,  # ID generado automáticamente
            nombre,
            dni,
            licencia,
            tipo_licencia,
            telefono,
            direccion,
            fecha_registro_str
        )

        # Llamar al método insertar de la clase Conductores
        nuevo_conductor.insertar()

        # Mensaje de confirmación
        QMessageBox.information(self, "Insertar", "Conductor insertado correctamente")

        # Limpiar los campos
        self.limpiar_campos()

        # Opcional: Actualizar la tabla de datos
        self.mostrar_datos_conductores()

    def limpiar_conductor(self):
        self.limpiar_campos()
        # Implementar la lógica para editar un conductor
    def actualizar_conductor(self):
        selected_row = self.table_widget.currentRow()

        if selected_row < 0:
            QMessageBox.warning(self, "Actualizar", "Por favor, selecciona un conductor de la tabla.")
            return

        id_conductor = self.table_widget.item(selected_row, 0).text()  # Suponiendo que el ID está en la primera columna

        try:
            id_conductor = int(id_conductor)  # Convertir el ID a entero

            # Obtener los nuevos datos del formulario
            nombre = self.entrada_nombre_conductor.text()
            dni = self.entrada_dni_conductor.text()
            licencia = self.entrada_licencia_conductor.text()
            tipo_licencia = self.entrada_tipo_licencia_conductor.text()
            telefono = self.entrada_telefono_conductor.text()
            direccion = self.entrada_direccion_conductor.text()
            fecha_registro = self.entrada_fecha_registro_conductor.date().toPyDate()

            # Convertir la fecha a una cadena en formato 'YYYY-MM-DD'
            fecha_registro_str = fecha_registro.strftime('%Y-%m-%d')

            # Crear una instancia de Conductores con los nuevos datos
            conductor_actualizado = Conductores(
                id_conductor,
                nombre,
                dni,
                licencia,
                tipo_licencia,
                telefono,
                direccion,
                fecha_registro_str
            )

            # Llamar al método actualizar de la clase Conductores
            conductor_actualizado.actualizar()

            # Mensaje de confirmación
            QMessageBox.information(self, "Actualizar", f"Conductor con ID {id_conductor} actualizado correctamente.")

            # Limpiar los campos
            self.limpiar_campos()

            # Opcional: Actualizar la tabla de datos
            self.mostrar_datos_conductores()

        except ValueError:
            QMessageBox.warning(self, "Actualizar", "ID del conductor debe ser un número entero.")
        except Exception as e:
            QMessageBox.warning(self, "Actualizar", f"Error al actualizar conductor: {e}")

    def limpiar_campos(self):
        self.entrada_nombre_conductor.clear()
        self.entrada_dni_conductor.clear()
        self.entrada_licencia_conductor.clear()
        self.entrada_tipo_licencia_conductor.clear()
        self.entrada_telefono_conductor.clear()
        self.entrada_direccion_conductor.clear()
        self.entrada_fecha_registro_conductor.setDate(QDate.currentDate())
        self.label_foto_conductor.clear()
    def eliminar_conductor(self):
        selected_row = self.table_widget.currentRow()

        if selected_row < 0:
            QMessageBox.warning(self, "Eliminar", "Por favor, selecciona un conductor de la tabla.")
            return

        id_conductor = self.table_widget.item(selected_row, 0).text()  # Suponiendo que el ID está en la primera columna

        try:
            id_conductor = int(id_conductor)  # Convertir el ID a entero

            # Llamar al método eliminar de la clase Conductores
            Conductores.eliminar(id_conductor)

            # Mensaje de confirmación
            QMessageBox.information(self, "Eliminar", f"Conductor con ID {id_conductor} eliminado correctamente.")

            # Limpiar los campos
            self.limpiar_campos()

            # Opcional: Actualizar la tabla de datos
            self.mostrar_datos_conductores()

        except ValueError:
            QMessageBox.warning(self, "Eliminar", "ID del conductor debe ser un número entero.")
        except Exception as e:
            QMessageBox.warning(self, "Eliminar", f"Error al eliminar conductor: {e}")

    def on_table_cell_clicked(self, row, column):
        # Manejar la selección de una fila
        self.selected_row = row

        # Obtener datos de la fila seleccionada
        nombre = self.table_widget.item(row, 1).text()  # Ajustar el índice según la columna de nombre
        dni = self.table_widget.item(row, 2).text()     # Ajustar el índice según la columna de DNI
        licencia = self.table_widget.item(row, 3).text() # Ajustar el índice según la columna de licencia
        tipo_licencia = self.table_widget.item(row, 4).text() # Ajustar el índice según la columna de tipo de licencia
        telefono = self.table_widget.item(row, 5).text() # Ajustar el índice según la columna de teléfono
        direccion = self.table_widget.item(row, 6).text() # Ajustar el índice según la columna de dirección
        fecha_registro_str = self.table_widget.item(row, 7).text() # Ajustar el índice según la columna de fecha de registro

        # Convertir la fecha a formato QDate
        fecha_registro = QDate.fromString(fecha_registro_str, "yyyy-MM-dd")

        # Establecer los valores en los campos de entrada
        self.entrada_nombre_conductor.setText(nombre)
        self.entrada_dni_conductor.setText(dni)
        self.entrada_licencia_conductor.setText(licencia)
        self.entrada_tipo_licencia_conductor.setText(tipo_licencia)
        self.entrada_telefono_conductor.setText(telefono)
        self.entrada_direccion_conductor.setText(direccion)
        self.entrada_fecha_registro_conductor.setDate(fecha_registro)
     
    def tab_vehiculos(self):

        tab = QWidget()

        # Main layout that splits left and right sections
        main_layout = QHBoxLayout(tab)

        # Left section: Container for input fields, labels, and CRUD buttons
        left_section = QVBoxLayout()

        # Create QLineEdit instances
        
        self.entrada_placa = QLineEdit()
        self.entrada_marca = QLineEdit()
        self.entrada_modelo = QLineEdit()
        self.entrada_anio = QLineEdit()
        self.entrada_tipo = QLineEdit()
        self.entrada_estado = QLineEdit()
        self.entrada_fecha_registro_vehiculo = QDateEdit()
        self.entrada_fecha_registro_vehiculo.setDate(QDate.currentDate())  # Establece la fecha actual
        self.entrada_fecha_registro_vehiculo.setCalendarPopup(False)  # Deshabilita el popup del calendario
        self.entrada_fecha_registro_vehiculo.setReadOnly(True)  # Deshabilita la edición manual
        
        # Opcional: Ocultar las flechas de navegación
        self.entrada_fecha_registro_vehiculo.setDisplayFormat("dd-MM-yyyy") 

        # Function to create label and input field layout
        def create_field_layout(label_text, input_widget):
            layout = QHBoxLayout()
            label = QLabel(label_text)
            label.setFixedWidth(200)  # Adjust as needed
            input_widget.setFixedWidth(300)  # Adjust as needed
            layout.addWidget(label)
            layout.addWidget(input_widget)
            return layout

        # Create and add each field layout
       
        left_section.addLayout(create_field_layout("Placa:", self.entrada_placa))
        left_section.addLayout(create_field_layout("Marca:", self.entrada_marca))
        left_section.addLayout(create_field_layout("Modelo:", self.entrada_modelo))
        left_section.addLayout(create_field_layout("Año:", self.entrada_anio))
        left_section.addLayout(create_field_layout("Tipo:", self.entrada_tipo))
        left_section.addLayout(create_field_layout("Estado:", self.entrada_estado))
        left_section.addLayout(create_field_layout("Fecha de Registro (YYYY-MM-DD):", self.entrada_fecha_registro_vehiculo))

        # Create CRUD buttons
        def create_crud_button(text, slot):
            button = QPushButton(text)
            button.setFixedSize(80, 30)
            button.clicked.connect(slot)
            return button

        boton_insertar = create_crud_button("Insertar", self.insertar_vehiculo)
        boton_limpiar = create_crud_button("Limpiar", self.limpiar_vehiculo)
        boton_actualizar = create_crud_button("Actualizar", self.actualizar_vehiculo)
        boton_eliminar = create_crud_button("Eliminar", self.eliminar_vehiculo)

        # Create a horizontal layout for CRUD buttons
        button_layout = QHBoxLayout()
        button_layout.addWidget(boton_insertar)
        button_layout.addWidget(boton_limpiar)
        button_layout.addWidget(boton_actualizar)
        button_layout.addWidget(boton_eliminar)

        # Add CRUD buttons to left_section
        left_section.addLayout(button_layout)

        # Right section: Container for photo and button
        right_section = QVBoxLayout()
        self.label_foto_vehiculo = QLabel()
        self.label_foto_vehiculo.setFixedSize(250, 250)
        self.label_foto_vehiculo.setStyleSheet("border: 1px solid black;")
        
        boton_subir_foto = QPushButton("Subir Foto")
        boton_subir_foto.setFixedSize(80, 30)
        boton_subir_foto.clicked.connect(self.subir_foto_vehiculo)

        # Add photo and button to right section
        right_section.addWidget(self.label_foto_vehiculo, alignment=Qt.AlignmentFlag.AlignJustify)
        right_section.addWidget(boton_subir_foto, alignment=Qt.AlignmentFlag.AlignJustify)

        # Add left_section and right_section to main layout
        main_layout.addLayout(left_section)
        main_layout.addLayout(right_section)

        tab.setLayout(main_layout)
        
        return tab
    def subir_foto_vehiculo(self):
        archivo, _ = QFileDialog.getOpenFileName(
            self, "Seleccionar Imagen", "", "Images (*.png *.xpm *.jpg *.jpeg)"
        )
        if archivo:
            pixmap = QPixmap(archivo)
            self.label_foto_vehiculo.setPixmap(
                pixmap.scaled(
                    self.label_foto_vehiculo.size(),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )
            self.foto_vehiculo_path = archivo  # Guardar la ruta de la foto
    def mostrar_datos_vehiculos(self):
        # Consultar la base de datos para obtener los datos de los vehículos
        query = "SELECT * FROM Vehiculos"  # Asegúrate de que 'Vehiculos' es el nombre de tu tabla
        self.cursor.execute(query)
        datos_vehiculos = self.cursor.fetchall()

        # Configurar el QTableWidget
        self.table_widget.setRowCount(len(datos_vehiculos))
        self.table_widget.setColumnCount(len(self.cursor.description))  # Número de columnas basado en la consulta

        # Configurar los encabezados de columna
        headers = [column[0] for column in self.cursor.description]
        self.table_widget.setHorizontalHeaderLabels(headers)

        # Llenar el QTableWidget con los datos
        for row_idx, row_data in enumerate(datos_vehiculos):
            for col_idx, cell_data in enumerate(row_data):
                item = QTableWidgetItem(str(cell_data))
                # Hacer que el QTableWidgetItem no sea editable
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                self.table_widget.setItem(row_idx, col_idx, item)

        # Ajustar el tamaño de las columnas
        self.table_widget.resizeColumnsToContents()

        # Conectar el evento de clic en una celda con la función de manejo
        self.table_widget.cellClicked.connect(self.on_table_cell_clicked_VEHICULO)


    def on_table_cell_clicked_VEHICULO(self, row, column):
        # Manejar la selección de una fila
        self.selected_row = row

        # Obtener datos de la fila seleccionada para el vehículo, omitiendo el ID
        placa = self.table_widget.item(row, 0).text()  # Ajustar el índice según la columna de placa
        marca = self.table_widget.item(row, 1).text()  # Ajustar el índice según la columna de marca
        modelo = self.table_widget.item(row, 2).text()  # Ajustar el índice según la columna de modelo
        anio = self.table_widget.item(row, 3).text()   # Ajustar el índice según la columna de año
        tipo = self.table_widget.item(row, 4).text()   # Ajustar el índice según la columna de tipo
        estado = self.table_widget.item(row, 5).text()  # Ajustar el índice según la columna de estado
        fecha_registro_str = self.table_widget.item(row, 6).text()  # Ajustar el índice según la columna de fecha de registro

        # Convertir la fecha a formato QDate
        fecha_registro = QDate.fromString(fecha_registro_str, "yyyy-MM-dd")

        # Establecer los valores en los campos de entrada correspondientes a los vehículos, omitiendo el ID
        self.entrada_placa.setText(placa)
        self.entrada_marca.setText(marca)
        self.entrada_modelo.setText(modelo)
        self.entrada_anio.setText(anio)
        self.entrada_tipo.setText(tipo)
        self.entrada_estado.setText(estado)
        self.entrada_fecha_registro_vehiculo.setDate(fecha_registro)


    ### Funciones CRUD de Vehículos ###
    def insertar_vehiculo(self):
        # Obtener datos de los campos de entrada
        id_vehiculo = Vehiculo.generar_id_vehiculo()
        placa = self.entrada_placa.text()
        marca = self.entrada_marca.text()
        modelo = self.entrada_modelo.text()
        anio = self.entrada_anio.text()
        tipo = self.entrada_tipo.text()
        estado = self.entrada_estado.text()
        fecha_registro = self.entrada_fecha_registro_vehiculo.date().toPyDate()

        # Convertir la fecha a una cadena en formato 'YYYY-MM-DD'
        fecha_registro_str = fecha_registro.strftime('%Y-%m-%d')

        # Validar que todos los campos estén llenos
        if not all([id_vehiculo, placa, marca, modelo, anio, tipo, estado, fecha_registro_str]):
            QMessageBox.warning(self, "Insertar", "Por favor, completa todos los campos.")
            return

        # Convertir 'anio' a entero, ya que es un campo numérico
        try:
            anio = int(anio)
        except ValueError:
            QMessageBox.warning(self, "Insertar", "El campo 'Año' debe ser un número entero.")
            return

        # Crear el objeto Vehiculo
        nuevo_vehiculo = Vehiculo(
            id_vehiculo,
            placa,
            marca,
            modelo,
            anio,
            tipo,
            fecha_registro_str,  # Asegurarse de pasar la fecha en formato de cadena
            estado
        )

        # Llamar al método insertar de la clase Vehiculo
        nuevo_vehiculo.insertar()

        # Mensaje de confirmación
        QMessageBox.information(self, "Insertar", "Vehículo insertado correctamente.")

        # Limpiar los campos
        self.limpiar_vehiculo()

        # Opcional: Actualizar la tabla de datos
        self.mostrar_datos_vehiculos()


        


    def limpiar_vehiculo(self):
       
        self.entrada_placa.clear()
        self.entrada_marca.clear()
        self.entrada_modelo.clear()
        self.entrada_anio.clear()
        self.entrada_tipo.clear()
        self.entrada_estado.clear()

    def actualizar_vehiculo(self):
        selected_row = self.table_widget.currentRow()

        if selected_row < 0:
            QMessageBox.warning(self, "Actualizar", "Por favor, selecciona un vehículo de la tabla.")
            return

        id_vehiculo = self.table_widget.item(selected_row, 0).text()  # Suponiendo que el ID está en la primera columna

        try:
            id_vehiculo = int(id_vehiculo)  # Convertir el ID a entero

            # Obtener los nuevos datos del formulario
            placa = self.entrada_placa.text()
            marca = self.entrada_marca.text()
            modelo = self.entrada_modelo.text()
            anio = self.entrada_anio.text()
            tipo = self.entrada_tipo.text()
            estado = self.entrada_estado.text()
            fecha_registro = self.entrada_fecha_registro_vehiculo.date().toPyDate()

            # Convertir la fecha a una cadena en formato 'YYYY-MM-DD'
            fecha_registro_str = fecha_registro.strftime('%Y-%m-%d')

            # Validar que todos los campos estén llenos
            if not all([placa, marca, modelo, anio, tipo, estado, fecha_registro_str]):
                QMessageBox.warning(self, "Actualizar", "Por favor, completa todos los campos.")
                return

            # Convertir 'anio' a entero, ya que es un campo numérico
            try:
                anio = int(anio)
            except ValueError:
                QMessageBox.warning(self, "Actualizar", "El campo 'Año' debe ser un número entero.")
                return

            # Crear una instancia de Vehiculo con los nuevos datos
            vehiculo_actualizado = Vehiculo(
                id_vehiculo,
                placa,
                marca,
                modelo,
                anio,
                tipo,
                fecha_registro_str,
                estado
            )

            # Llamar al método actualizar de la clase Vehiculo
            vehiculo_actualizado.actualizar()  # Asegúrate de que este método esté implementado en la clase Vehiculo

            # Mensaje de confirmación
            QMessageBox.information(self, "Actualizar", f"Vehículo con ID {id_vehiculo} actualizado correctamente.")

            # Limpiar los campos
            self.limpiar_vehiculo()

            # Opcional: Actualizar la tabla de datos
            self.mostrar_datos_vehiculos()

        except ValueError:
            QMessageBox.warning(self, "Actualizar", "ID del vehículo debe ser un número entero.")
        except Exception as e:
            QMessageBox.warning(self, "Actualizar", f"Error al actualizar vehículo: {e}")


    def eliminar_vehiculo(self):
        selected_row = self.table_widget.currentRow()

        if selected_row < 0:
            QMessageBox.warning(self, "Eliminar", "Por favor, selecciona un vehículo de la tabla.")
            return

        id_vehiculo = self.table_widget.item(selected_row, 0).text()  # Suponiendo que el ID está en la primera columna

        try:
            id_vehiculo = int(id_vehiculo)  # Convertir el ID a entero

            # Llamar al método estático eliminar de la clase Vehiculo
            Vehiculo.eliminar(id_vehiculo)

            # Mensaje de confirmación
            QMessageBox.information(self, "Eliminar", f"Vehículo con ID {id_vehiculo} eliminado correctamente.")

            # Limpiar los campos
            self.limpiar_vehiculo()

            # Actualizar la tabla de datos
            self.mostrar_datos_vehiculos()

        except ValueError:
            QMessageBox.warning(self, "Eliminar", "ID del vehículo debe ser un número entero.")
        except Exception as e:
            QMessageBox.warning(self, "Eliminar", f"Error al eliminar vehículo: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = GestionFlotasApp()
    ventana.show()
    sys.exit(app.exec())


