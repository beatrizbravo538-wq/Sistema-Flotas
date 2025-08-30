import pyodbc
import io
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QMessageBox

class Vehiculo:
    def __init__(self, id_vehiculo=None, placa=None, marca=None, modelo=None, año=None, tipo=None, estado=None, fecha_registro_vehiculo=None, foto_vehiculo=None):
        self.id_vehiculo = id_vehiculo
        self.placa = placa
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.tipo = tipo
        self.estado = estado
        self.fecha_registro_vehiculo = fecha_registro_vehiculo
        self.foto_vehiculo = foto_vehiculo

    @staticmethod
    def conectar_bd():
        try:
            connection = pyodbc.connect('DRIVER={SQL Server};SERVER=localhost;DATABASE=Autos;UID=sa;PWD=123456789')
            return connection
        except Exception as ex:
            print("Error al conectar a la base de datos:", ex)
            return None

    def insertar(self):
        if self.id_vehiculo is None:
            self.id_vehiculo = Vehiculo.generar_id_vehiculo()
            
        connection = self.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                sql = """
                INSERT INTO Vehiculos (id_vehiculo, placa, marca, modelo, año, tipo, estado, fecha_registro)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """
                params = (self.id_vehiculo, self.placa, self.marca, self.modelo, self.año, self.tipo, self.estado, self.fecha_registro_vehiculo)
                cursor.execute(sql, params)
                connection.commit()
                print("Vehículo insertado correctamente.")
            except Exception as ex:
                print("Error al insertar vehículo:", ex)
            finally:
                connection.close()

    @staticmethod
    def generar_id_vehiculo():
        connection = Vehiculo.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('SELECT MAX(id_vehiculo) FROM Vehiculos')
                max_id = cursor.fetchone()[0]
                return 1 if max_id is None else max_id + 1
            except Exception as ex:
                print("Error al generar ID del vehículo:", ex)
                return None
            finally:
                connection.close()

    def actualizar(self):
        connection = self.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('''
                    UPDATE Vehiculos
                    SET placa = ?, marca = ?, modelo = ?, año = ?, tipo = ?, estado = ?, fecha_registro = ?
                    WHERE id_vehiculo = ?
                ''', (self.placa, self.marca, self.modelo, self.año, self.tipo, self.estado, self.fecha_registro_vehiculo, self.id_vehiculo))
                connection.commit()
                print("Vehículo actualizado correctamente.")
            except Exception as ex:
                print("Error al actualizar vehículo:", ex)
            finally:
                connection.close()

    def eliminar_vehiculo(self, table_widget):
        selected_row = table_widget.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Eliminar", "Por favor, selecciona un vehículo de la tabla.")
            return

        id_vehiculo = int(table_widget.item(selected_row, 0).text())
        Vehiculo.eliminar(id_vehiculo)  # Cambiado para llamar el método estático de la clase Vehiculo
        #QMessageBox.information(self, "Eliminar", "Vehículo eliminado correctamente.")
        # self.limpiar_vehiculo()
        # self.mostrar_datos()

    @staticmethod
    def eliminar(id_vehiculo):
        connection = Vehiculo.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                sql = 'DELETE FROM Vehiculos WHERE id_vehiculo = ?'
                params = (id_vehiculo,)
                print(f"SQL: {sql}")
                print(f"Params: {params}")
                cursor.execute(sql, params)
                connection.commit()
                if cursor.rowcount > 0:
                    print(f"Vehiculo con ID {id_vehiculo} eliminado correctamente.")
                else:
                    print(f"No se encontró vehiculo con ID {id_vehiculo}.")
            except pyodbc.Error as ex:
                print("Error al eliminar vehiculo:", ex)
            finally:
                connection.close()

    @staticmethod
    def buscar_por_placa(placa):
        connection = Vehiculo.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('''
                    SELECT id_vehiculo, placa, marca, modelo, año, tipo, estado, fecha_registro
                    FROM Vehiculos
                    WHERE placa = ?
                ''', (placa,))
                vehiculo = cursor.fetchone()
                if vehiculo:
                    return Vehiculo(
                        id_vehiculo=vehiculo[0],
                        placa=vehiculo[1],
                        marca=vehiculo[2],
                        modelo=vehiculo[3],
                        año=vehiculo[4],
                        tipo=vehiculo[5],
                        estado=vehiculo[6],
                        fecha_registro_vehiculo=vehiculo[7],
                    )
                else:
                    print("Vehículo no encontrado.")
                    return None
            except Exception as ex:
                print("Error al obtener vehículo por placa:", ex)
            finally:
                connection.close()

    @staticmethod
    def obtener_foto_vehiculo(id_vehiculo):
        connection = Vehiculo.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('SELECT foto_vehiculo FROM Vehiculos WHERE id_vehiculo = ?', (id_vehiculo,))
                foto_binaria = cursor.fetchone()[0]
                if foto_binaria:
                    return QPixmap().fromImage(io.BytesIO(foto_binaria))
                else:
                    print("Foto no encontrada.")
                    return None
            except Exception as ex:
                print("Error al obtener foto del vehículo:", ex)
            finally:
                connection.close()


    @staticmethod
    def get_vehiculo_id_by_placa(placa):
        connection = Vehiculo.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('SELECT id_vehiculo FROM Vehiculos WHERE placa = ?', (placa,))
                vehiculo_id = cursor.fetchone()
                if vehiculo_id:
                    return vehiculo_id[0]
                else:
                    print(f"No se encontró el vehículo con la placa {placa}.")
                    return None
            except pyodbc.Error as ex:
                print(f"Error al obtener id_vehiculo por placa {placa}:", ex)
                return None
            finally:
                connection.close()
