# Informes Class
import pyodbc

class Informes:
    def __init__(self, id_informe, id_vehiculo, periodo, kilometraje, combustible_consumido, rendimiento, costo_operacional):
        self.id_informe = id_informe
        self.id_vehiculo = id_vehiculo
        self.periodo = periodo
        self.kilometraje = kilometraje
        self.combustible_consumido = combustible_consumido
        self.rendimiento = rendimiento
        self.costo_operacional = costo_operacional

    @staticmethod
    def conectar_bd():
        try:
            connection = pyodbc.connect('DRIVER={SQL Server};SERVER=localhost;DATABASE=Autos;UID=sa;PWD=123456789')
            return connection
        except Exception as ex:
            print("Error al conectar a la base de datos:", ex)
            return None

    def insertar(self):
        connection = self.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('''
                    INSERT INTO Informes (id_informe, id_vehiculo, periodo, kilometraje, combustible_consumido, rendimiento, costo_operacional)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', (self.id_informe, self.id_vehiculo, self.periodo, self.kilometraje, self.combustible_consumido, self.rendimiento, self.costo_operacional))
                connection.commit()
                print("Informe insertado correctamente.")
            except Exception as ex:
                print("Error al insertar informe:", ex)
            finally:
                connection.close()

    @staticmethod
    def obtener_por_id(id_informe):
        connection = Informes.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('SELECT * FROM Informes WHERE id_informe = ?', (id_informe,))
                informe = cursor.fetchone()
                if informe:
                    return Informes(*informe)
                else:
                    print("Informe no encontrado.")
                    return None
            except Exception as ex:
                print("Error al obtener informe:", ex)
            finally:
                connection.close()

    def actualizar(self):
        connection = self.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('''
                    UPDATE Informes
                    SET id_vehiculo = ?, periodo = ?, kilometraje = ?, combustible_consumido = ?, rendimiento = ?, costo_operacional = ?
                    WHERE id_informe = ?
                ''', (self.id_vehiculo, self.periodo, self.kilometraje, self.combustible_consumido, self.rendimiento, self.costo_operacional, self.id_informe))
                connection.commit()
                print("Informe actualizado correctamente.")
            except Exception as ex:
                print("Error al actualizar informe:", ex)
            finally:
                connection.close()

    @staticmethod
    def eliminar(id_informe):
        connection = Informes.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('DELETE FROM Informes WHERE id_informe = ?', (id_informe,))
                connection.commit()
                print("Informe eliminado correctamente.")
            except Exception as ex:
                print("Error al eliminar informe:", ex)
            finally:
                connection.close()