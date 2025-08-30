import pyodbc

class Mantenimientos:
    def __init__(self, id_mantenimiento, id_vehiculo, fecha_mantenimiento, tipo_mantenimiento, detalle, costo):
        self.id_mantenimiento = id_mantenimiento
        self.id_vehiculo = id_vehiculo
        self.fecha_mantenimiento = fecha_mantenimiento
        self.tipo_mantenimiento = tipo_mantenimiento
        self.detalle = detalle
        self.costo = costo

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
                    INSERT INTO Mantenimientos (id_mantenimiento, id_vehiculo, fecha_mantenimiento, tipo_mantenimiento, detalle, costo)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (self.id_mantenimiento, self.id_vehiculo, self.fecha_mantenimiento, self.tipo_mantenimiento, self.detalle, self.costo))
                connection.commit()
                print("Mantenimiento insertado correctamente.")
            except Exception as ex:
                print("Error al insertar mantenimiento:", ex)
            finally:
                connection.close()

    @staticmethod
    def obtener_por_id(id_mantenimiento):
        connection = Mantenimientos.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('SELECT * FROM Mantenimientos WHERE id_mantenimiento = ?', (id_mantenimiento,))
                mantenimiento = cursor.fetchone()
                if mantenimiento:
                    return Mantenimientos(*mantenimiento)
                else:
                    print("Mantenimiento no encontrado.")
                    return None
            except Exception as ex:
                print("Error al obtener mantenimiento:", ex)
            finally:
                connection.close()

    def actualizar(self):
        connection = self.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('''
                    UPDATE Mantenimientos
                    SET id_vehiculo = ?, fecha_mantenimiento = ?, tipo_mantenimiento = ?, detalle = ?, costo = ?
                    WHERE id_mantenimiento = ?
                ''', (self.id_vehiculo, self.fecha_mantenimiento, self.tipo_mantenimiento, self.detalle, self.costo, self.id_mantenimiento))
                connection.commit()
                print("Mantenimiento actualizado correctamente.")
            except Exception as ex:
                print("Error al actualizar mantenimiento:", ex)
            finally:
                connection.close()

    @staticmethod
    def eliminar(id_mantenimiento):
        connection = Mantenimientos.conectar_bd()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute('DELETE FROM Mantenimientos WHERE id_mantenimiento = ?', (id_mantenimiento,))
                connection.commit()
                print("Mantenimiento eliminado correctamente.")
            except Exception as ex:
                print("Error al eliminar mantenimiento:", ex)
            finally:
                connection.close()