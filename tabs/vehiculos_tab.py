from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QDateEdit, 
    QPushButton, QFileDialog, QTableWidgetItem, QMessageBox, QTableWidget
)
from PyQt6.QtCore import QDate, Qt, QByteArray
from PyQt6.QtGui import QPixmap
from BEAN.Vehiculo import Vehiculo

class VehiculosTab(QWidget):
    def __init__(self, cursor, table_widget):
        super().__init__()
        self.cursor = cursor
        self.table_widget = table_widget  # Guardar table_widget como una variable de instancia
        self.foto_path = None  # Variable para almacenar la ruta de la foto
        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout(self)

        # Diseño de la Sección Izquierda
        left_section = QVBoxLayout()
        self.entrada_placa = QLineEdit()
        self.entrada_marca = QLineEdit()
        self.entrada_modelo = QLineEdit()
        self.entrada_anio = QLineEdit()
        self.entrada_tipo = QLineEdit()
        self.entrada_estado = QLineEdit()

        self.entrada_fecha_registro_vehiculo = QDateEdit()
        self.entrada_fecha_registro_vehiculo.setDate(QDate.currentDate())
        self.entrada_fecha_registro_vehiculo.setReadOnly(True)
        self.entrada_fecha_registro_vehiculo.setDisplayFormat("dd-MM-yyyy")

        def create_field_layout(label_text, input_widget):
            layout = QHBoxLayout()
            label = QLabel(label_text)
            label.setFixedWidth(200)
            input_widget.setFixedWidth(300)
            layout.addWidget(label)
            layout.addWidget(input_widget)
            return layout

        left_section.addLayout(create_field_layout("Placa:", self.entrada_placa))
        left_section.addLayout(create_field_layout("Marca:", self.entrada_marca))
        left_section.addLayout(create_field_layout("Modelo:", self.entrada_modelo))
        left_section.addLayout(create_field_layout("Año:", self.entrada_anio))
        left_section.addLayout(create_field_layout("Tipo:", self.entrada_tipo))
        left_section.addLayout(create_field_layout("Estado:", self.entrada_estado))
        left_section.addLayout(create_field_layout("Fecha de Registro:", self.entrada_fecha_registro_vehiculo))

        def create_crud_button(text, slot):
            button = QPushButton(text)
            button.setFixedSize(80, 30)
            button.clicked.connect(slot)
            return button

        boton_insertar = create_crud_button("Insertar", self.insertar_vehiculo)
        boton_limpiar = create_crud_button("Limpiar", self.limpiar_vehiculo)
        boton_actualizar = create_crud_button("Actualizar", self.actualizar_vehiculo)
        boton_eliminar = create_crud_button("Eliminar", self.eliminar_vehiculo)

        button_layout = QHBoxLayout()
        button_layout.addWidget(boton_insertar)
        button_layout.addWidget(boton_limpiar)
        button_layout.addWidget(boton_actualizar)
        button_layout.addWidget(boton_eliminar)

        left_section.addLayout(button_layout)

        # Diseño de la Sección Derecha
        right_section = QVBoxLayout()
        self.label_foto_vehiculo = QLabel()
        self.label_foto_vehiculo.setFixedSize(250, 250)
        self.label_foto_vehiculo.setStyleSheet("border: 1px solid black;")

        boton_subir_foto = QPushButton("Subir Foto")
        boton_subir_foto.setFixedSize(80, 30)
        boton_subir_foto.clicked.connect(self.subir_foto_vehiculo)

        right_section.addWidget(self.label_foto_vehiculo, alignment=Qt.AlignmentFlag.AlignJustify)
        right_section.addWidget(boton_subir_foto, alignment=Qt.AlignmentFlag.AlignJustify)

        # Añadir ambas secciones al diseño principal
        section_layout = QHBoxLayout()
        section_layout.addLayout(left_section)
        section_layout.addLayout(right_section)
        main_layout.addLayout(section_layout)

        # Widget de la Tabla
        self.table_widget = QTableWidget()
        self.table_widget.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        main_layout.addWidget(self.table_widget)
        self.table_widget.cellClicked.connect(self.on_table_cell_clicked)

    def mostrar_datos(self):
        query = "SELECT * FROM vehiculos"
        self.cursor.execute(query)
        datos_vehiculos = self.cursor.fetchall()

        self.table_widget.setRowCount(len(datos_vehiculos))
        self.table_widget.setColumnCount(len(self.cursor.description))

        headers = [column[0] for column in self.cursor.description]
        self.table_widget.setHorizontalHeaderLabels(headers)

        for row_idx, row_data in enumerate(datos_vehiculos):
            for col_idx, cell_data in enumerate(row_data):
                item = QTableWidgetItem(str(cell_data))
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                self.table_widget.setItem(row_idx, col_idx, item)

        self.table_widget.resizeColumnsToContents()

    def insertar_vehiculo(self):
        id_vehiculo = Vehiculo.generar_id_vehiculo()
        placa = self.entrada_placa.text()
        marca = self.entrada_marca.text()
        modelo = self.entrada_modelo.text()
        anio = self.entrada_anio.text()
        tipo = self.entrada_tipo.text()
        estado = self.entrada_estado.text()
        fecha_registro = self.entrada_fecha_registro_vehiculo.date().toPyDate()

        fecha_registro_str = fecha_registro.strftime('%Y-%m-%d')

        if not all([id_vehiculo, placa, marca, modelo, anio, tipo, estado, fecha_registro_str]):
            QMessageBox.warning(self, "Insertar", "Por favor, completa todos los campos.")
            return

        try:
            anio = int(anio)
        except ValueError:
            QMessageBox.warning(self, "Insertar", "El campo 'Año' debe ser un número entero.")
            return

        foto_vehiculo_binario = None
        if self.foto_path:
            try:
                with open(self.foto_path, 'rb') as f:
                    foto_vehiculo_binario = f.read()
            except IOError:
                QMessageBox.warning(self, "Insertar", "No se pudo leer el archivo de foto.")
                return

        nuevo_vehiculo = Vehiculo(
            id_vehiculo,
            placa,
            marca,
            modelo,
            anio,
            tipo,
            estado,
            fecha_registro_str,
            foto_vehiculo_binario,
        )

        nuevo_vehiculo.insertar()
        QMessageBox.information(self, "Insertar", "Vehículo insertado correctamente.")
        self.limpiar_vehiculo()
        self.mostrar_datos()

    def limpiar_vehiculo(self):
        self.entrada_placa.clear()
        self.entrada_marca.clear()
        self.entrada_modelo.clear()
        self.entrada_anio.clear()
        self.entrada_tipo.clear()
        self.entrada_estado.clear()
        self.label_foto_vehiculo.clear()
        self.foto_path = None

    def actualizar_vehiculo(self):
        selected_row = self.table_widget.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Actualizar", "Por favor, selecciona un vehículo de la tabla.")
            return

        id_vehiculo = self.table_widget.item(selected_row, 0).text()
        try:
            id_vehiculo = int(id_vehiculo)
            placa = self.entrada_placa.text()
            marca = self.entrada_marca.text()
            modelo = self.entrada_modelo.text()
            anio = self.entrada_anio.text()
            tipo = self.entrada_tipo.text()
            estado = self.entrada_estado.text()
            fecha_registro = self.entrada_fecha_registro_vehiculo.date().toPyDate()

            fecha_registro_str = fecha_registro.strftime('%Y-%m-%d')

            if not all([placa, marca, modelo, anio, tipo, estado, fecha_registro_str]):
                QMessageBox.warning(self, "Actualizar", "Por favor, completa todos los campos.")
                return

            try:
                anio = int(anio)
            except ValueError:
                QMessageBox.warning(self, "Actualizar", "El campo 'Año' debe ser un número entero.")
                return

            foto_vehiculo_binario = None
            if self.foto_path:
                try:
                    with open(self.foto_path, 'rb') as f:
                        foto_vehiculo_binario = f.read()
                except IOError:
                    QMessageBox.warning(self, "Actualizar", "No se pudo leer el archivo de foto.")
                    return

            vehiculo_actualizado = Vehiculo(
                id_vehiculo,
                placa,
                marca,
                modelo,
                anio,
                tipo,
                estado,
                fecha_registro_str,
                foto_vehiculo_binario,
            )

            vehiculo_actualizado.actualizar()
            QMessageBox.information(self, "Actualizar", "Vehículo actualizado correctamente.")
            self.limpiar_vehiculo()
            self.mostrar_datos()

        except ValueError:
            QMessageBox.warning(self, "Error", "Por favor, selecciona un vehículo válido.")

    def eliminar_vehiculo(self):
        selected_row = self.table_widget.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Eliminar", "Por favor, selecciona un vehículo de la tabla.")
            return

        id_vehiculo = self.table_widget.item(selected_row, 0).text()

        try:
            id_vehiculo = int(id_vehiculo)
            vehiculo_a_eliminar = Vehiculo(id_vehiculo)
            vehiculo_a_eliminar.eliminar_vehiculo(self.table_widget)
            QMessageBox.information(self, "Eliminar", "Vehículo eliminado correctamente.")
            self.mostrar_datos()
        except ValueError:
            QMessageBox.warning(self, "Error", "Por favor, selecciona un vehículo válido.")

    def subir_foto_vehiculo(self):
        file_dialog = QFileDialog(self)
        self.foto_path, _ = file_dialog.getOpenFileName(
            self, 'Abrir archivo', '', 'Archivos de imagen (*.png *.jpg *.jpeg *.bmp)')

        if self.foto_path:
            pixmap = QPixmap(self.foto_path).scaled(
                self.label_foto_vehiculo.size(), aspectRatioMode=Qt.AspectRatioMode.KeepAspectRatio)
            self.label_foto_vehiculo.setPixmap(pixmap)

    def on_table_cell_clicked(self, row, column):
        # Recupera los valores de la fila seleccionada
        selected_row_data = [self.table_widget.item(row, col).text() for col in range(self.table_widget.columnCount())]

        if len(selected_row_data) < 8:  # Asegúrate de que haya suficientes datos en la fila seleccionada
            QMessageBox.warning(self, "Error", "No hay suficientes datos en la fila seleccionada.")
            return

        # Asigna los datos a los campos respectivos
        self.entrada_placa.setText(selected_row_data[1])  # Ajusta el índice según el orden de las columnas
        self.entrada_marca.setText(selected_row_data[2])
        self.entrada_modelo.setText(selected_row_data[3])
        self.entrada_anio.setText(selected_row_data[4])
        self.entrada_tipo.setText(selected_row_data[5])
        self.entrada_estado.setText(selected_row_data[6])

        # Establece la fecha de registro desde la fila seleccionada
        fecha_registro = QDate.fromString(selected_row_data[7], "yyyy-MM-dd")  # Ajusta el formato de la fecha según sea necesario
        self.entrada_fecha_registro_vehiculo.setDate(fecha_registro)
