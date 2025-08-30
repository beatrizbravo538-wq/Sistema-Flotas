from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QDateEdit, QPushButton, QFileDialog, QTableWidget, QTableWidgetItem, QMessageBox
from PyQt6.QtCore import QDate, Qt
from PyQt6.QtGui import QPixmap
from BEAN.Conductores import Conductores

class ConductoresTab(QWidget):
    def __init__(self, cursor, table_widget):
        super().__init__()
        self.cursor = cursor
        self.table_widget = table_widget  # Store table_widget as an instance variable
        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout(self)  # Use QVBoxLayout for vertical stacking

        # Left Section Layout
        left_section = QVBoxLayout()

        self.entrada_nombre_conductor = QLineEdit()
        self.entrada_dni_conductor = QLineEdit()
        self.entrada_licencia_conductor = QLineEdit()
        self.entrada_tipo_licencia_conductor = QLineEdit()
        self.entrada_telefono_conductor = QLineEdit()
        self.entrada_direccion_conductor = QLineEdit()

        self.entrada_fecha_registro_conductor = QDateEdit()
        self.entrada_fecha_registro_conductor.setDate(QDate.currentDate())
        self.entrada_fecha_registro_conductor.setReadOnly(True)
        self.entrada_fecha_registro_conductor.setDisplayFormat("dd-MM-yyyy")

        def create_field_layout(label_text, input_widget):
            layout = QHBoxLayout()
            label = QLabel(label_text)
            label.setFixedWidth(200)
            input_widget.setFixedWidth(300)
            layout.addWidget(label)
            layout.addWidget(input_widget)
            return layout

        left_section.addLayout(create_field_layout("Nombre:", self.entrada_nombre_conductor))
        left_section.addLayout(create_field_layout("DNI:", self.entrada_dni_conductor))
        left_section.addLayout(create_field_layout("edad:", self.entrada_licencia_conductor))
        left_section.addLayout(create_field_layout("tipo cliente:", self.entrada_tipo_licencia_conductor))
        left_section.addLayout(create_field_layout("Teléfono:", self.entrada_telefono_conductor))
        left_section.addLayout(create_field_layout("Dirección:", self.entrada_direccion_conductor))
        left_section.addLayout(create_field_layout("Fecha de Registro:", self.entrada_fecha_registro_conductor))

        def create_crud_button(text, slot):
            button = QPushButton(text)
            button.setFixedSize(80, 30)
            button.clicked.connect(slot)
            return button

        boton_insertar = create_crud_button("Insertar", self.insertar_conductor)
        boton_limpiar = create_crud_button("Limpiar", self.limpiar_conductor)
        boton_actualizar = create_crud_button("Actualizar", self.actualizar_conductor)
        boton_eliminar = create_crud_button("Eliminar", self.eliminar_conductor)

        button_layout = QHBoxLayout()
        button_layout.addWidget(boton_insertar)
        button_layout.addWidget(boton_limpiar)
        button_layout.addWidget(boton_actualizar)
        button_layout.addWidget(boton_eliminar)

        left_section.addLayout(button_layout)

        # Right Section Layout
        right_section = QVBoxLayout()
        self.label_foto_conductor = QLabel()
        self.label_foto_conductor.setFixedSize(250, 250)
        self.label_foto_conductor.setStyleSheet("border: 1px solid black;")
        
        boton_subir_foto = QPushButton("Subir Foto")
        boton_subir_foto.setFixedSize(80, 30)
        boton_subir_foto.clicked.connect(self.subir_foto_conductor)

        right_section.addWidget(self.label_foto_conductor, alignment=Qt.AlignmentFlag.AlignJustify)
        right_section.addWidget(boton_subir_foto, alignment=Qt.AlignmentFlag.AlignJustify)

        # Add both sections to the main layout
        section_layout = QHBoxLayout()
        section_layout.addLayout(left_section)
        section_layout.addLayout(right_section)
        main_layout.addLayout(section_layout)

        # Add the table widget below the sections
        # self.table_widget = QTableWidget()  # Initialize the table widget
        main_layout.addWidget(self.table_widget)

        # Optional: Configure table_widget if needed
        #self.table_widget.setColumnCount(6)  # Adjust based on your schema
        #self.table_widget.setHorizontalHeaderLabels(["Nombre", "DNI", "Licencia", "Tipo de Licencia", "Teléfono", "Dirección"])

        # Connect the cell click signal to the handler
        self.table_widget.cellClicked.connect(self.on_table_cell_clicked)

    def mostrar_datos(self):
        query = "SELECT * FROM conductores"
        self.cursor.execute(query)
        datos_conductores = self.cursor.fetchall()

        self.table_widget.setRowCount(len(datos_conductores))
        self.table_widget.setColumnCount(len(self.cursor.description))

        headers = [column[0] for column in self.cursor.description]
        self.table_widget.setHorizontalHeaderLabels(headers)

        for row_idx, row_data in enumerate(datos_conductores):
            for col_idx, cell_data in enumerate(row_data):
                item = QTableWidgetItem(str(cell_data))
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                self.table_widget.setItem(row_idx, col_idx, item)

        self.table_widget.resizeColumnsToContents()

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
        QMessageBox.information(self, "Insertar", "cliente insertado correctamente")

        # Limpiar los campos
        self.limpiar_campos()

        # Opcional: Actualizar la tabla de datos
        self.mostrar_datos()

    def limpiar_conductor(self):
        self.limpiar_campos()
        # Implementar la lógica para editar un conductor
    def actualizar_conductor(self):
        selected_row = self.table_widget.currentRow()

        if selected_row < 0:
            QMessageBox.warning(self, "Actualizar", "Por favor, selecciona un cliente de la tabla.")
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
            self.mostrar_datos()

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
            self.mostrar_datos()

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

    def subir_foto_conductor(self):
        file_dialog = QFileDialog()
        file_path, _ = file_dialog.getOpenFileName(self, "Seleccionar Imagen", "", "Images (*.png *.jpg *.jpeg)")
        if file_path:
            pixmap = QPixmap(file_path)
            pixmap = pixmap.scaled(self.label_foto_conductor.size(), Qt.AspectRatioMode.KeepAspectRatio)
            self.label_foto_conductor.setPixmap(pixmap)
